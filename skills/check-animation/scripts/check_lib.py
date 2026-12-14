"""Shared check definitions (same measures as the measure.py output folders)."""
import numpy as np
import pandas as pd


def wmedian(x, w):
    x, w = np.asarray(x, float), np.asarray(w, float)
    k = np.isfinite(x) & np.isfinite(w) & (w > 0)
    if not k.any():
        return np.nan
    x, w = x[k], w[k]
    o = np.argsort(x)
    c = np.cumsum(w[o])
    return float(x[o][np.searchsorted(c, 0.5 * c[-1])])


def wmean(x, w):
    x, w = np.asarray(x, float), np.asarray(w, float)
    k = np.isfinite(x) & np.isfinite(w) & (w > 0)
    return float((x[k] * w[k]).sum() / w[k].sum()) if k.any() else np.nan


def share(num, den):
    return float(num.sum() / den.sum()) if den.sum() > 0 else np.nan


def col(S, c):
    return S[c] if c in S else pd.Series(np.nan, index=S.index)


# name, unit, how to compute from a per-shot table S (+ video row V), word if lower, word if higher, digits
CHECKS = [
    ('Shot length (median)', 's', lambda S, V: float(S.dur_s.median()),
     'shots are shorter: the picture changes faster than theirs', 'shots are longer: each picture is held longer than theirs', 1),
    ('Shots per minute', '/min', lambda S, V: 60 * len(S) / S.dur_s.sum(),
     'fewer shots per minute', 'more shots per minute', 1),
    ('Dissolves among transitions', '%', lambda S, V: 100 * share((S.transition_in == 'dissolve').astype(float), S.transition_in.notna().astype(float)),
     'fewer dissolves: you cut where they dissolve', 'more dissolves than they use', 0),
    ('Dissolve length (median)', 's', lambda S, V: float(S.loc[S.transition_in == 'dissolve', 'transition_in_mix_s'].median()),
     'dissolves are shorter', 'dissolves are longer', 2),
    ('Camera moving (share of time)', '%', lambda S, V: 100 * share(col(S, 'gm_edge_speed__share_gt1').fillna(0) * S.gm_n_ok, S.gm_n_ok),
     'the camera stands still more: their camera almost never stops', 'the camera moves more of the time', 0),
    ('Camera speed (median per shot)', '% width/s', lambda S, V: wmedian(S.gm_edge_speed__median, S.dur_s),
     'the camera moves more slowly', 'the camera moves faster', 1),
    ('Zoom / push-in rate (median per shot)', '%/s', lambda S, V: wmedian(S.gm_zoom_rate_abs__median, S.dur_s),
     'less push-in or pull-out: framing changes less', 'more zooming than theirs', 2),
    ('Brightness (mean luma)', "Y' 0-255", lambda S, V: wmedian(S.luma_mean__median, S.dur_s),
     'the picture is darker', 'the picture is brighter', 0),
    ('Shadows (5th percentile luma)', "Y'", lambda S, V: wmedian(S.luma_p05__median, S.dur_s),
     'shadows are deeper (crushed)', 'shadows are lifted: blacks look grey', 0),
    ('Highlights (95th percentile luma)', "Y'", lambda S, V: wmedian(S.luma_p95__median, S.dur_s),
     'highlights are dimmer: nothing reaches near-white', 'highlights are brighter', 0),
    ('Contrast (p95 - p05)', "Y'", lambda S, V: wmedian(S.contrast_p95_p05__median, S.dur_s),
     'the picture is flatter: less contrast', 'the picture is more contrasty', 0),
    ('Saturation', 'HSV S', lambda S, V: wmedian(S.sat_mean__median, S.dur_s),
     'colours are more washed out', 'colours are more saturated', 2),
    ('Colourfulness', 'M', lambda S, V: wmedian(S.colourfulness_hs__median, S.dur_s),
     'the picture is less colourful', 'the picture is more colourful', 0),
    ('Green / magenta tint (G - (R+B)/2)', "R'G'B'", lambda S, V: wmedian(S.g_mean__median - (S.r_mean__median + S.b_mean__median) / 2, S.dur_s),
     'the picture leans magenta', 'the picture leans green', 1),
    ('Warm / cool balance (R - B)', "R'G'B'", lambda S, V: wmedian(S.r_mean__median - S.b_mean__median, S.dur_s),
     'the picture is cooler (bluer)', 'the picture is warmer (more orange)', 1),
    ('Reds, oranges and yellows (hue 330-60 deg)', '%', lambda S, V: 100 * wmean(S.hue_w_330__median + S.hue_w_000__median + S.hue_w_030__median, S.dur_s),
     'fewer warm hues', 'more warm hues', 0),
    ('Yellow-greens and greens (hue 60-180 deg)', '%', lambda S, V: 100 * wmean(S.hue_w_060__median + S.hue_w_090__median + S.hue_w_120__median + S.hue_w_150__median, S.dur_s),
     'fewer green hues', 'more green hues: the palette is too green', 0),
    ('Cyans and blues (hue 180-270 deg)', '%', lambda S, V: 100 * wmean(S.hue_w_180__median + S.hue_w_210__median + S.hue_w_240__median, S.dur_s),
     'fewer blue hues', 'more blue hues', 0),
    ('Fine detail (edge density)', '%', lambda S, V: 100 * wmedian(S.edge_density_rest__median, S.dur_s),
     'less fine detail: surfaces look emptier', 'more fine detail and edges than theirs', 1),
    ('Sharpness (Laplacian variance)', '', lambda S, V: wmedian(S.sharp_lapvar_rest__median, S.dur_s),
     'the picture is softer', 'the picture is sharper or noisier', 0),
    ('Light change inside a shot (luma IQR)', "Y'", lambda S, V: wmedian(S.luma_mean__iqr, S.dur_s),
     'the brightness inside a shot is steadier', 'the brightness changes more inside a shot (the light itself, or the camera sweeping between light and dark parts)', 1),
    ('New pictures per second', '/s', lambda S, V: share(S.upd_n_new, S.dur_s.where(S.upd_n_pairs > 0, 0)),
     'fewer new pictures per second: more frames are held', 'more new pictures per second: theirs hold more frames', 1),
    ('Loudness (integrated)', 'LUFS', lambda S, V: V.get('lufs_integrated', np.nan),
     'the sound is quieter', 'the sound is louder', 1),
    ('Loudness range', 'LU', lambda S, V: V.get('lra_lu', np.nan),
     'the sound is more even (compressed)', 'the sound swings more in level', 1),
]

# per check: the area it belongs to, and the per-shot column that shows where a difference sits
META = {
    'Shot length (median)': ('editing', 'dur_s'), 'Shots per minute': ('editing', None),
    'Dissolves among transitions': ('editing', None), 'Dissolve length (median)': ('editing', None),
    'Camera moving (share of time)': ('camera', 'gm_edge_speed__share_gt1'),
    'Camera speed (median per shot)': ('camera', 'gm_edge_speed__median'),
    'Zoom / push-in rate (median per shot)': ('camera', 'gm_zoom_rate_abs__median'),
    'Brightness (mean luma)': ('light', 'luma_mean__median'), 'Shadows (5th percentile luma)': ('light', 'luma_p05__median'),
    'Highlights (95th percentile luma)': ('light', 'luma_p95__median'), 'Contrast (p95 - p05)': ('light', 'contrast_p95_p05__median'),
    'Light change inside a shot (luma IQR)': ('light', 'luma_mean__iqr'),
    'Saturation': ('colour', 'sat_mean__median'), 'Colourfulness': ('colour', 'colourfulness_hs__median'),
    'Green / magenta tint (G - (R+B)/2)': ('colour', 'tint_gm'), 'Warm / cool balance (R - B)': ('colour', 'tint_rb'),
    'Reds, oranges and yellows (hue 330-60 deg)': ('colour', 'hue_warm'),
    'Yellow-greens and greens (hue 60-180 deg)': ('colour', 'hue_green'),
    'Cyans and blues (hue 180-270 deg)': ('colour', 'hue_blue'),
    'Fine detail (edge density)': ('detail', 'edge_density_rest__median'),
    'Sharpness (Laplacian variance)': ('detail', 'sharp_lapvar_rest__median'),
    'New pictures per second': ('animation rate', 'upd_new_content_rate_per_s'),
    'Loudness (integrated)': ('sound', None), 'Loudness range': ('sound', None),
}
PCT = {'gm_edge_speed__share_gt1': 100, 'edge_density_rest__median': 100}
AREAS = ['editing', 'camera', 'light', 'colour', 'detail', 'animation rate', 'sound']
AREA_WORDS = {'editing': 'editing (shot length and joins)', 'camera': 'camera movement', 'light': 'light',
              'colour': 'colour', 'detail': 'detail', 'animation rate': 'animation rate', 'sound': 'loudness'}


