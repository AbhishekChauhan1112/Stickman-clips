#!/usr/bin/env python3
"""Turn a measure.py output folder into a reference profile (json) that compare_ref.py can use.

  python3 build_profile.py gauge-my_reference "short name" > ../references/profiles/short-name.json

A profile holds: every check value of check_lib.CHECKS, the share of running time per shot-length class, the
pacing arc (mean luma, saturation and camera speed in 10 equal slices of the running time), opening/ending facts,
the caption band and the held-frame share. Adding more profiles widens the band compare_ref.py accepts."""
import json, sys, warnings
warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_lib as CL  # noqa: E402


def load(run):
    run = Path(run)
    S = pd.read_csv(run / 'shots.csv')
    T = pd.read_csv(run / 'transitions.csv') if (run / 'transitions.csv').stat().st_size > 1 else pd.DataFrame(columns=['type', 'mix_dur_s'])
    summ = json.loads((run / 'summary.json').read_text())
    S['transition_in'] = [None] + [None if t == 'unseen' else t for t in T.type][:len(S) - 1]
    S['transition_in_mix_s'] = [np.nan] + list(T.mix_dur_s)[:len(S) - 1]
    S['tint_gm'] = S.g_mean__median - (S.r_mean__median + S.b_mean__median) / 2
    S['tint_rb'] = S.r_mean__median - S.b_mean__median
    S['hue_warm'] = 100 * (S.hue_w_330__median + S.hue_w_000__median + S.hue_w_030__median)
    S['hue_green'] = 100 * (S.hue_w_060__median + S.hue_w_090__median + S.hue_w_120__median + S.hue_w_150__median)
    S['hue_blue'] = 100 * (S.hue_w_180__median + S.hue_w_210__median + S.hue_w_240__median)
    return S, summ, pd.read_csv(run / 'frames.csv')


def extras(S, summ, F):
    d = S.dur_s.to_numpy()
    cls = {'under_1s': (0, 1), '1_to_2_5s': (1, 2.5), '2_5_to_5s': (2.5, 5), 'over_5s': (5, 1e9)}
    share = {k: float(d[(d >= a) & (d < b)].sum() / d.sum()) for k, (a, b) in cls.items()}
    count = {k: int(((d >= a) & (d < b)).sum()) for k, (a, b) in cls.items()}
    n = len(F)
    edges = np.linspace(0, n, 11).astype(int)
    speed = np.hypot(F.gm_vx_pct_w_per_s.fillna(0), F.gm_vy_pct_h_per_s.fillna(0))
    arc = {'luma': [float(F.luma_mean.iloc[a:b].mean()) for a, b in zip(edges[:-1], edges[1:])],
           'saturation': [float(F.sat_mean.iloc[a:b].mean()) for a, b in zip(edges[:-1], edges[1:])],
           'camera_speed': [float(speed.iloc[a:b].median()) for a, b in zip(edges[:-1], edges[1:])]}
    return {'shot_time_share_by_length': share, 'shot_count_by_length': count, 'arc10': arc,
            'caption_band_pct': summ.get('caption_band_pct'), 'held_share_no_change': summ.get('held_share_no_change'),
            'open_edge_speed': summ.get('open_edge_speed_median'), 'end_edge_speed': summ.get('end_edge_speed_median'),
            'fades': summ.get('fades'), 'duration_s': summ.get('dur_s'), 'n_shots': int(len(S))}


def main():
    run, name = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'reference')
    S, summ, F = load(run)
    checks = {c[0]: float(c[2](S, summ)) for c in CL.CHECKS}
    out = {'name': name, 'checks': checks, **extras(S, summ, F)}
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
