---
name: check-animation
description: Judge how close a vertical animated video (cartoon-3D / explainer short, 9:16) is to the user's own reference video (the "railroad gaps" short) and say what differs: storytelling beats, camera movement, cut rhythm, colour and light, detail, captions. Measures the video with real numbers (shot length, dissolves, camera speed, brightness, hue shares, loudness), compares them with the reference profile, then judges story, camera language and details from stills and frame strips. Use whenever the user asks to check, grade, score, review, compare or "analyze" an animation or short against the reference, asks "how close is it", "what is different", "why does it feel flat / static / slow / too green", mentions /check-animation or "check animation skill", or wants a new reference video added to the profile, even if they never name the skill.
---

# Check animation

> **Repo note:** the reference frames (`assets/ref_frames/`, `assets/ref_sheets/`, `assets/detail_frames/`) are not included in this repository. The measured numbers (`references/profiles/*.json`) and the written analyses are. Where this file says to put your stills beside reference frames, use your own reference videos' frames (extract them with ffmpeg).

Compares a vertical animated short with the user's **nine reference videos** (the 65 s railroad story plus eight more: space toilet, prison break, gold mine, fortress rockets, roller coaster, pirates, pink prison, samurai; all 3D-rendered worlds with a flat bean-headed cartoon cast and white lowercase captions). `references/cross_reference_analysis.md` says what all nine share (the style) and what changes with the subject (so it is not a difference). The reference was analysed frame by frame: `references/reference_analysis.md` holds its beat-by-beat story, camera language, cut rhythm, look and sound measurements; `references/profiles/*.json` hold its numbers; `references/animation_details.md` describes how every kind of object is built in it (trains, tracks and ballast, terrain, buildings, readable props, characters, effects, light, lens) and how real it looks; `assets/ref_frames/` holds 20 thumbnails, `assets/ref_sheets/` has a 16-frame contact sheet of each new reference, and `assets/detail_frames/` 12 half-resolution detail frames (train, tracks, canyon, hall, props, characters, explosion) to put beside the user's stills.

Three levels, because numbers see light, colour, motion and timing but not storytelling, drawing or props:
1. **Measured checks** (24 numbers, each against the reference's accepted band).
2. **Rhythm and arc** (shot-length shares, brightness / saturation / camera-speed over the running time).
3. **Judged items** (story, camera language, animation details, captions) from the stills and frame strips. This is where most of the real differences live, so never call a video close on the numbers alone.

`SKILL_DIR` below is this folder. Write outputs next to the user's video, never into `SKILL_DIR`.

## 0. One-time setup
The scripts need python3 with `numpy pandas scipy pillow` and `ffmpeg` on the PATH. If pandas is missing, make a venv outside the user's projects (`python3 -m venv /tmp/ca-venv && /tmp/ca-venv/bin/pip install numpy pandas scipy pillow`) instead of touching their environments. Whisper (`pip install openai-whisper`, hundreds of MB) is optional: only offer it if the user wants the script/transcript read; without it say that the voice-over was not checked.

## 1. Measure
```bash
python3 SKILL_DIR/scripts/measure.py VIDEO --out gauge-NAME [--shots cuts.txt]
```
- Vertical 9:16 only. About 1-3 minutes per 30 s of video: run it in the background for long videos.
- If the maker knows the **visible** joins, pass them (`--shots 0,3.2,7.9` or a file). Count a camera move that travels through several framings as one shot. Without a list the detector drafts shots and may split a fast whip or merge two dissolved shots: say which you used.
- Output: `frames.csv`, `shots.csv`, `transitions.csv`, `summary.json`, `stills/` (middle frame of each shot), `strips/` (every 3rd frame of each shot).

## 2. Compare
```bash
python3 SKILL_DIR/scripts/detail_probe.py VIDEO --out gauge-NAME/detail.json   # detail density: busy surfaces, palette, glints, ink, depth, small objects
python3 SKILL_DIR/scripts/compare_ref.py gauge-NAME
```
Writes `report.md` / `report.json`: differences ranked by how many band widths they are off, what is inside the band, the cut rhythm (share of time in shots <1 s, 1-2.5 s, 2.5-5 s, >5 s), and the correlation of the pacing arc with the reference. Each check's accepted band is the min..max of all nine reference profiles plus a small tolerance (`TOL` in `compare_ref.py`, scaled to 30 % when there are 5+ profiles). Colour checks (brightness, hue shares, tint) vary a lot with the story (night space vs warm mine): a video outside them is only a difference if the picture stops reading or the colour does not fit its story. The traits that hold in all nine (camera moving 95-100 %, 20-30 shots/min, short dissolves, -14 LUFS, sharpness 1100-2500) are the real targets.

## 3. Judge what numbers cannot
Open `references/judge_checklist.md` and go through it line by line (A story, B camera, C look and captions, E animation details; D sound is for the maker's ears). For E read `references/animation_details.md` first: it says what a realistic train, track, canyon, hall, prop and character look like in the reference, so you can say exactly which object in the user's video is simpler. Look at `gauge-NAME/stills/`, the `strips/` of the shots you doubt, and put the same kind of beat from `assets/ref_frames/` beside it at full size (an opening, a face close-up, a place change, a climax). Write `gauge-NAME/judged.md`, one line per item (for E name the object: `E2 | partly | rails are plain boxes with no bolts or gap detail, ballast is one flat texture (shots 4, 9)`): `B4 | no | no whip pans: places change by plain cut (shots 6, 9, 14)`. Count an item only if you can see it. Ask the maker for the script when judging A9; do not judge sound (D): turn it into questions.

## 4. Answer
Start with two or three sentences on how close the video is, from the report and your judged items. Then the biggest differences, biggest first, each with: what is wrong in the maker's words ("the camera is static", "too green", "no readable lettering in the scenes"), the evidence (a number against the reference band, or the checklist item and what you saw), and where it shows (shots/times). Keep measured and judged differences apart so the maker knows which are numbers and which are your eye. Say briefly what already matches. Finish with three counts, never one percentage:
- "N of 24 checks inside the reference band"
- "N of M judged items hold"
- the rhythm and arc line (e.g. "cut rhythm like / unlike; camera-speed arc r = 0.4")

If the maker asks how to fix a difference, point at the lever in their project (grade, camera keys, shot list, caption component) and re-run steps 1-2 after the change.

## Adding or replacing a reference
```bash
python3 SKILL_DIR/scripts/measure.py NEW_REFERENCE.mp4 --out gauge-newref
python3 SKILL_DIR/scripts/build_profile.py gauge-newref "short name" > SKILL_DIR/references/profiles/short-name.json
```
`compare_ref.py` reads every profile in `references/profiles/`: with several, the band is min..max of them plus the tolerance. Then write that video's beat-by-beat analysis into `references/` (copy the layout of `reference_analysis.md`: story beats with times, camera language, rhythm, look, sound) and extend `judge_checklist.md` where the new video teaches something the old one did not.

## Why these checks matter (what the reference teaches)
The reference never rests: the camera moves 98 % of the time, joins are dissolves (92 %, quarter-second) with a couple of hard cuts, brightness swings inside shots (it breathes with the story), whip pans with motion blur hide place changes, rails change colour with heat, and every idea is a prop the viewer can see. A video that matches the averages but keeps its camera still, tells ideas without showing them, or has none of the in-world lettering will still feel different: that is why step 3 exists.
