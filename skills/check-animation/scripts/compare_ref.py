#!/usr/bin/env python3
"""Compare a measured video with the reference profile(s) of this skill.

  python3 compare_ref.py gauge-my_video            # writes report.md + report.json into gauge-my_video

One reference video gives one value per check, so each check accepts a BAND around it (TOL below: how far a
value may sit from the reference and still count as "like the reference"). Several profiles widen the band to
their min..max plus the tolerance. Beyond the band a check is a difference, ranked by how many band widths it is off."""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_lib as CL  # noqa: E402
import build_profile as BP  # noqa: E402

# absolute half-width of the accepted band per check (the reference's own natural spread, judged from its shots)
TOL = {
    'Shot length (median)': 0.9, 'Shots per minute': 6, 'Dissolves among transitions': 15, 'Dissolve length (median)': 0.08,
    'Camera moving (share of time)': 6, 'Camera speed (median per shot)': 15, 'Zoom / push-in rate (median per shot)': 8,
    'Brightness (mean luma)': 14, 'Shadows (5th percentile luma)': 10, 'Highlights (95th percentile luma)': 14,
    'Contrast (p95 - p05)': 18, 'Saturation': 0.07, 'Colourfulness': 12, 'Green / magenta tint (G - (R+B)/2)': 6,
    'Warm / cool balance (R - B)': 14, 'Reds, oranges and yellows (hue 330-60 deg)': 12, 'Yellow-greens and greens (hue 60-180 deg)': 8,
    'Cyans and blues (hue 180-270 deg)': 12, 'Fine detail (edge density)': 2.5, 'Sharpness (Laplacian variance)': 350,
    'Light change inside a shot (luma IQR)': 3, 'New pictures per second': 2.5, 'Loudness (integrated)': 1.0, 'Loudness range': 1.0,
}


def profiles():
    P = [json.loads(p.read_text()) for p in sorted((HERE.parent / 'references' / 'profiles').glob('*.json'))]
    if not P:
        sys.exit('no reference profile in references/profiles/')
    return P


def corr(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(np.corrcoef(a, b)[0, 1]) if a.std() > 1e-9 and b.std() > 1e-9 else float('nan')


def main():
    run = Path(sys.argv[1])
    P = profiles()
    S, summ, F = BP.load(run)
    X = BP.extras(S, summ, F)
    rows = []
    for name, unit, f, lo, hi, dg in CL.CHECKS:
        refs = np.array([p['checks'][name] for p in P if name in p['checks']], float)
        refs = refs[np.isfinite(refs)]
        you = float(f(S, summ))
        tol = TOL.get(name, 0.2 * abs(float(np.median(refs))) if len(refs) else 1.0)
        if len(P) >= 5:
            tol *= 0.3      # with many references their own min..max already shows the natural spread
        a, b = refs.min() - tol, refs.max() + tol
        if unit == '%':
            a, b = max(a, 0.0), min(b, 100.0)
        r = dict(check=name, unit=unit, yours=you, ref=float(np.median(refs)), band_lo=float(a), band_hi=float(b), digits=dg,
                 area=CL.META[name][0])
        if not np.isfinite(you):
            r.update(verdict='not measured', severity=None)
        elif a <= you <= b:
            r.update(verdict='like the reference', severity=0.0)
        elif you < a:
            r.update(verdict=lo, severity=float((a - you) / (b - a)))
        else:
            r.update(verdict=hi, severity=float((you - b) / (b - a)))
        rows.append(r)
    C = pd.DataFrame(rows)
    # shape of the cut rhythm and of the pacing arc
    def med(key):
        v = [p[key] for p in P if p.get(key) is not None]
        return float(np.median(v)) if v else None
    rp = dict(open_edge_speed=med('open_edge_speed'), end_edge_speed=med('end_edge_speed'), held_share_no_change=med('held_share_no_change'),
              caption_band_pct=P[0]['caption_band_pct'], fades=P[0]['fades'] if len(P) == 1 else '%d of %d references fade through black/white' % (sum(1 for p in P if p['fades']), len(P)))
    rp['shot_time_share_by_length'] = {k: float(np.mean([p['shot_time_share_by_length'][k] for p in P])) for k in P[0]['shot_time_share_by_length']}
    dets = [p['detail'] for p in P if p.get('detail')]
    rp['detail'] = {k: [d[k] for d in dets if k in d] for k in ('texture_blocks', 'palette', 'specular', 'outline_ink', 'fg_bg_sharp', 'micro_objects')} if dets else None
    rhythm = [(k, 100 * X['shot_time_share_by_length'][k], 100 * rp['shot_time_share_by_length'][k]) for k in X['shot_time_share_by_length']]
    arc = {k: float(np.nanmean([corr(X['arc10'][k], p['arc10'][k]) for p in P])) for k in ('luma', 'saturation', 'camera_speed')}
    fmt = lambda x, d: '–' if x is None or not np.isfinite(x) else f'{x:.{d}f}'
    ok = C[C.severity == 0]
    bad = C[C.severity.fillna(0) > 0].sort_values('severity', ascending=False)
    L = [f"# {summ['video']} against the reference ({', '.join(p['name'] for p in P)})", '',
         f"{len(ok)} of {int(C.severity.notna().sum())} measured checks are inside the reference band. "
         f"{summ['n_shots']} shots ({summ['shots_from']}), {summ['dur_s']:.1f} s.", '',
         '## Differences, biggest first', '', '| # | Area | What | Yours | Reference (accepted band) | Off by |', '|---|---|---|---|---|---|']
    for i, r in enumerate(bad.itertuples(), 1):
        L.append(f'| {i} | {r.area} | **{r.check}**: {r.verdict} | {fmt(r.yours, r.digits)} {r.unit} | '
                 f'{fmt(r.ref, r.digits)} ({fmt(r.band_lo, r.digits)}–{fmt(r.band_hi, r.digits)}) | {r.severity:.1f}× the band |')
    if not len(bad):
        L.append('| – | – | none | | | |')
    L += ['', '## Inside the band', '', '| Area | What | Yours | Reference |', '|---|---|---|---|']
    for r in ok.itertuples():
        L.append(f'| {r.area} | {r.check} | {fmt(r.yours, r.digits)} {r.unit} | {fmt(r.ref, r.digits)} |')
    L += ['', '## Cut rhythm: share of running time by shot length', '', '| Shot length | Yours | Reference |', '|---|---|---|']
    for k, a, b in rhythm:
        L.append(f"| {k.replace('_', ' ')} | {a:.0f} % | {b:.0f} % |")
    L += ['', '## Pacing arc (10 equal slices of the running time; correlation with the reference, 1 = same shape)', '',
          f"- brightness arc: {fmt(arc['luma'], 2)}", f"- saturation arc: {fmt(arc['saturation'], 2)}", f"- camera-speed arc: {fmt(arc['camera_speed'], 2)}", '',
          f"Opening camera speed {fmt(X['open_edge_speed'], 0)} (reference {fmt(rp['open_edge_speed'], 0)}), ending {fmt(X['end_edge_speed'], 0)} (reference {fmt(rp['end_edge_speed'], 0)}); "
          f"fades through black/white: {X['fades'] or 'none'} (reference: {rp['fades'] or 'none'}); held-frame share {fmt(100 * (X['held_share_no_change'] or 0), 0)} % (reference {fmt(100 * (rp['held_share_no_change'] or 0), 0)} %); "
          f"caption band {X['caption_band_pct']} (reference {rp['caption_band_pct']}).", '',
          'Next: judge story, camera language and details from stills and strips with references/judge_checklist.md.']
    dj = run / 'detail.json'
    if dj.exists() and rp.get('detail'):
        D, RD = json.loads(dj.read_text()), rp['detail']
        words = {'texture_blocks': ('busy surfaces (share of textured 8x8 blocks)', 0.25), 'palette': ('palette richness (distinct colours)', 0.25),
                 'specular': ('glints / specular highlights (share of near-white pixels)', 0.5), 'outline_ink': ('ink / near-black share', 0.5),
                 'fg_bg_sharp': ('lower-third vs upper-third sharpness (depth, close props)', 0.6), 'micro_objects': ('small separate objects per frame', 0.25)}
        L += ['', '## Animation detail (detail_probe.py; reference value, accepted band = +-tolerance share)', '', '| What | Yours | Reference | Verdict |', '|---|---|---|---|']
        for k, (lab, tol) in words.items():
            a, vals = D.get(k), RD.get(k)
            if a is None or not vals:
                continue
            b = float(np.median(vals)); lo, hi = min(vals) - tol * b * (0.3 if len(vals) >= 5 else 1), max(vals) + tol * b * (0.3 if len(vals) >= 5 else 1)
            ok2 = lo <= a <= hi
            L.append(f"| {lab} | {a:.4g} | {b:.4g} ({lo:.4g}-{hi:.4g}) | {'like the references' if ok2 else ('less than the references' if a < lo else 'more than the references')} |")
    else:
        L += ['', 'Animation detail: run scripts/detail_probe.py VIDEO --out gauge-NAME/detail.json, then compare_ref.py again.']
    (run / 'report.md').write_text('\n'.join(L) + '\n')
    json.dump({'checks': C.replace({np.nan: None}).to_dict('records'), 'rhythm': rhythm, 'arc_corr': arc}, open(run / 'report.json', 'w'), indent=1, default=float)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
