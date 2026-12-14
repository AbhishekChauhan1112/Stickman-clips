#!/usr/bin/env python3
"""Measure how much fine detail a vertical video carries, beyond the shot-level numbers of measure.py.

  python3 detail_probe.py VIDEO [--out gauge-NAME/detail.json]

Sampled at 3 frames/s, 360x640, caption band (67-90 % of the height) left out. Per frame, then the median over the video:
  texture_blocks   share of 8x8 blocks with a luma std above 9 (gravel, planks, rock strata, foliage = busy surface)
  palette          distinct colours (12-bit) holding at least 0.02 % of the pixels (richness of the palette)
  specular         share of pixels above luma 235 (glints on rails, hats, glass, fire)
  outline_ink      share of near-black pixels (luma < 40): the character outline and deepest shadow
  fg_bg_sharp      sharpness of the lower third / the upper third (above 1 = foreground sharper: depth, close props; near 1 = flat focus)
  micro_objects    count of small connected busy regions per frame, a proxy for distinct small objects (pebbles, bolts, bunting, windows)
Reference values live in references/profiles/*.json under "detail"; compare_ref.py prints the comparison when detail.json exists."""
import json, subprocess, sys
import numpy as np


def frames(path, w=360, h=640, fps=3):
    cmd = ['ffmpeg', '-v', 'error', '-i', path, '-vf', f'fps={fps},scale={w}:{h}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)


def lap_var(y):
    l = 4 * y[1:-1, 1:-1] - y[:-2, 1:-1] - y[2:, 1:-1] - y[1:-1, :-2] - y[1:-1, 2:]
    return float(l.var()) + 1e-9


def measure_frame(rgb):
    h, w, _ = rgb.shape
    keep = np.ones(h, bool); keep[int(.67 * h):int(.90 * h)] = False
    f = rgb[keep].astype(np.float32)
    y = 0.299 * f[..., 0] + 0.587 * f[..., 1] + 0.114 * f[..., 2]
    H = (y.shape[0] // 8) * 8
    blk = y[:H, : (w // 8) * 8].reshape(H // 8, 8, w // 8, 8).std(axis=(1, 3))
    q = (rgb[keep] >> 4).astype(np.int32); code = (q[..., 0] << 8) | (q[..., 1] << 4) | q[..., 2]
    cnt = np.bincount(code.ravel(), minlength=4096)
    third = y.shape[0] // 3
    busy = (blk > 9)
    # small busy regions: count 8x8-block runs along rows as a cheap proxy for separate small objects
    edges = np.abs(np.diff(busy.astype(np.int8), axis=1)).sum() / 2
    return dict(texture_blocks=float(busy.mean()), palette=int((cnt > 0.0002 * code.size).sum()), specular=float((y > 235).mean()),
                outline_ink=float((y < 40).mean()), fg_bg_sharp=float(lap_var(y[-third:]) / lap_var(y[:third])), micro_objects=float(edges))


def main():
    a = sys.argv[1:]
    path = a[0]
    out = a[a.index('--out') + 1] if '--out' in a else None
    rows = [measure_frame(f) for f in frames(path)]
    res = {k: float(np.median([r[k] for r in rows])) for k in rows[0]}
    res['frames_sampled'] = len(rows)
    print(json.dumps(res, indent=1))
    if out:
        json.dump(res, open(out, 'w'), indent=1)


if __name__ == '__main__':
    main()
