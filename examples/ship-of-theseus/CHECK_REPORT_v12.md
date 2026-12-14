# check-animation report: Ship of Theseus (v12) against the nine references

21 of 24 measured checks are inside the reference band. 19 shots (given), 58.5 s.

## Differences, biggest first

| # | Area | What | Yours | Reference (accepted band) | Off by |
|---|---|---|---|---|---|
| 1 | colour | **Colourfulness**: the picture is more colourful | 97 M | 59 (34–91) | 0.1× the band |
| 2 | detail | **Sharpness (Laplacian variance)**: the picture is softer | 878  | 1233 (1017–2604) | 0.1× the band |
| 3 | editing | **Shot length (median)**: shots are longer: each picture is held longer than theirs | 2.8 s | 2.0 (1.1–2.7) | 0.1× the band |

## Inside the band

| Area | What | Yours | Reference |
|---|---|---|---|
| editing | Shots per minute | 19.5 /min | 24.2 |
| editing | Dissolves among transitions | 61 % | 88 |
| editing | Dissolve length (median) | 0.25 s | 0.29 |
| camera | Camera moving (share of time) | 98 % | 98 |
| camera | Camera speed (median per shot) | 22.6 % width/s | 22.8 |
| camera | Zoom / push-in rate (median per shot) | 9.34 %/s | 8.50 |
| light | Brightness (mean luma) | 126 Y' 0-255 | 103 |
| light | Shadows (5th percentile luma) | 36 Y' | 30 |
| light | Highlights (95th percentile luma) | 208 Y' | 209 |
| light | Contrast (p95 - p05) | 171 Y' | 173 |
| colour | Saturation | 0.56 HSV S | 0.47 |
| colour | Green / magenta tint (G - (R+B)/2) | -14.3 R'G'B' | -3.1 |
| colour | Warm / cool balance (R - B) | 40.1 R'G'B' | 2.0 |
| colour | Reds, oranges and yellows (hue 330-60 deg) | 55 % | 46 |
| colour | Yellow-greens and greens (hue 60-180 deg) | 0 % | 2 |
| colour | Cyans and blues (hue 180-270 deg) | 40 % | 46 |
| detail | Fine detail (edge density) | 15.2 % | 11.3 |
| light | Light change inside a shot (luma IQR) | 10.0 Y' | 6.2 |
| animation rate | New pictures per second | 23.0 /s | 23.9 |
| sound | Loudness (integrated) | -14.1 LUFS | -14.0 |
| sound | Loudness range | 1.7 LU | 2.4 |

## Cut rhythm: share of running time by shot length

| Shot length | Yours | Reference |
|---|---|---|
| under 1s | 5 % | 7 % |
| 1 to 2 5s | 11 % | 22 % |
| 2 5 to 5s | 55 % | 39 % |
| over 5s | 28 % | 32 % |

## Pacing arc (10 equal slices of the running time; correlation with the reference, 1 = same shape)

- brightness arc: -0.27
- saturation arc: -0.12
- camera-speed arc: -0.22

Opening camera speed 21 (reference 14), ending 17 (reference 7); fades through black/white: none (reference: 1 of 9 references fade through black/white); held-frame share 23 % (reference 19 %); caption band [71.8, 79.1] (reference [67.3, 74.0]).

Next: judge story, camera language and details from stills and strips with references/judge_checklist.md.

## Animation detail (detail_probe.py; reference value, accepted band = +-tolerance share)

| What | Yours | Reference | Verdict |
|---|---|---|---|
| busy surfaces (share of textured 8x8 blocks) | 0.4448 | 0.4055 (0.2461-0.5586) | like the references |
| palette richness (distinct colours) | 252.5 | 250 (148.2-370.8) | like the references |
| glints / specular highlights (share of near-white pixels) | 0.003915 | 0.02365 (0.009757-0.05672) | less than the references |
| ink / near-black share | 0.0558 | 0.1049 (0.01165-0.5415) | like the references |
| lower-third vs upper-third sharpness (depth, close props) | 3.185 | 2.768 (0.9002-30.85) | like the references |
| small separate objects per frame | 241.5 | 233.2 (153-324.7) | like the references |
