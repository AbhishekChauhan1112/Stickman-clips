# Stickman Clips

Two Claude Code skills for making, and then **measuring**, vertical animated story shorts: flat bean-headed 2D characters inside a painted 3D world, rendered in code (three.js + Remotion) with no AI video generator.

| Skill | What it does |
|---|---|
| [`/cartoon-3d-short`](skills/cartoon-3d-short/SKILL.md) | Makes a 55-70 s vertical cartoon story short: script, voice, shot plan, 3D world, cards-as-characters, ink outlines, lens blur, camera moves, synthesized sound, 2K render. |
| [`/check-animation`](skills/check-animation/SKILL.md) | Judges a finished vertical short against nine reference shorts: 24 measured checks (cut rhythm, camera motion, light, colour, detail, loudness), a pacing/arc comparison, and a judged checklist for story, camera language and detail. It says what differs and where. |

The loop: **make a short, measure it, fix what the numbers say, measure again.**

[![Ship of Theseus sample](examples/ship-of-theseus/contact-sheet.jpg)](examples/ship-of-theseus/ship-of-theseus-sample.mp4)

*Sample made with these skills: a 58.5 s "Ship of Theseus" short ([1080x1920, 37 MB](examples/ship-of-theseus/ship-of-theseus-1080p.mp4) or the [lighter 720x1280 file](examples/ship-of-theseus/ship-of-theseus-sample.mp4), 16 MB; [16 frames](examples/ship-of-theseus/frames/)). Script, shot plan and its check report are in [`examples/ship-of-theseus/`](examples/ship-of-theseus/).*

## Contents

```
skills/
  cartoon-3d-short/        the maker skill (SKILL.md, templates/: world, characters, ink, lens, grade, audio, QA scripts)
  check-animation/         the checker skill (SKILL.md, scripts/, references/: reference profiles + analyses)
examples/
  ship-of-theseus/         script, shot plan, check report, contact sheet, 16 frames, sample videos (1080p and 720p)
docs/
  WORKFLOW.md              the end-to-end routine, including the pitfalls hit while making the sample
requirements.txt           Python packages for the checker
```

## Requirements

- [Claude Code](https://claude.com/claude-code)
- Node.js and [Remotion](https://www.remotion.dev/) with `@remotion/three` (for the maker skill)
- Python 3 with `numpy pandas scipy pillow` (`pip install -r requirements.txt`) and `ffmpeg` on the PATH
- Optional: `openai-whisper` (so the checker can read the narration), a TTS voice (a local one such as Piper, or ElevenLabs)

## Install

Copy the two skill folders into Claude Code's skills directory:

```bash
mkdir -p ~/.claude/skills
cp -r skills/cartoon-3d-short ~/.claude/skills/
cp -r skills/check-animation  ~/.claude/skills/
```

Restart Claude Code. The skills are then available as `/cartoon-3d-short` and `/check-animation`, and Claude also picks them up from phrases like "make a cartoon short about..." or "how close is this video to the references?".

## Use

**Make a short**

```text
/cartoon-3d-short  make a 58 s short about <a true story with a physical cause and effect>
```

Claude follows the skill: facts and script first (you approve the script), then the voice, a shot plan timed to the words, the 3D world and characters, stills to check the look, sound, and a final 2K render (1440x2560). Set `REMOTION_TMP` to a folder on a big drive, because every Remotion bundle copies `public/` into the temp folder.

**Check a short**

```text
/check-animation  /path/to/video.mp4
```

or run the scripts yourself (`SKILL_DIR` is `~/.claude/skills/check-animation`):

```bash
python3 SKILL_DIR/scripts/measure.py  video.mp4 --out gauge-NAME            # about 1-3 min per 30 s; add --shots cuts.txt with the visible cut times (seconds)
python3 SKILL_DIR/scripts/detail_probe.py video.mp4 --out gauge-NAME/detail.json
python3 SKILL_DIR/scripts/compare_ref.py  gauge-NAME                        # writes report.md / report.json
```

The report lists the differences ranked by how far they sit outside the references' range, what is already inside it, the cut rhythm, and the pacing arcs. Then the skill walks the judged checklist (`references/judge_checklist.md`) from stills and frame strips and answers with three counts: checks inside the band, judged items that hold, and the rhythm/arc line. Use `measure.py --transcribe` to include the narration (needs whisper).

To add your own reference video to the profile:

```bash
python3 SKILL_DIR/scripts/measure.py NEW_REFERENCE.mp4 --out gauge-newref
python3 SKILL_DIR/scripts/build_profile.py gauge-newref "short name" > SKILL_DIR/references/profiles/short-name.json
```

## What the checker looks at

- **24 measured checks:** shot length and shots per minute, dissolves, camera moving share / speed / zoom, brightness, shadows, highlights, contrast, saturation, tint, hue shares, sharpness, edge density, light change inside a shot, new pictures per second, loudness and loudness range.
- **Accepted band:** the min..max of the nine reference profiles plus a small tolerance, so colour checks tolerate a dark night story or a warm mine and only flag what stops reading.
- **Rhythm and arc:** share of time in shots under 1 s, 1-2.5 s, 2.5-5 s and over 5 s, and how the brightness / saturation / camera-speed curves follow the references.
- **Judged checklist:** story (hook, stakes, one idea = one object), camera language (whip pans, dollies, rolls, long takes), look (cast, sets, lettering, effects), animation detail and sound questions for you.

## The sample, measured

The sample short went through the loop several times. Selected measurements from the checker:

| Version | Checks in band | Camera moving | Sharpness | Notes |
|---|---|---|---|---|
| v3 | 21 of 24 | 90 % | 389 | first full version |
| v4 | 22 of 24 | 95 % | 990 | camera keys and a sharpen pass fixed |
| v12 | 21 of 24 | 98 % | 878 | rendered on the voice's clock (see below) |

References' own band: camera moving 93-100 %, sharpness 1,017-2,604. Full v12 report: [`examples/ship-of-theseus/CHECK_REPORT_v12.md`](examples/ship-of-theseus/CHECK_REPORT_v12.md).

## Lessons from making the sample

- **Never stretch a finished video to fit a new voice.** Stretching repeats frames; the checker then reads the camera as still. Render the picture directly on the voice's clock instead. (Camera moving went from 88 % to 98 % after this change.)
- **Match the references' frame cadence.** Repeating every 16th-20th frame keeps new pictures per second near the references' 17-28; repeating every 8th froze the camera 12 % of the time.
- **Directional blur sells a whip pan.** A hard cut hidden inside a fast yaw plus horizontal blur (an SVG `feGaussianBlur` with a stdDeviation of `"x 0"`) works on the rendered canvas.
- **Sharpness needs help.** Cut the lens blur in close-ups and add a mild unsharp mask at the end of the colour grade.
- **Keep every moving thing out of other things' paths.** The checker cannot see a cart driving through soldiers; look at the stills.

More in [`docs/WORKFLOW.md`](docs/WORKFLOW.md).

## Licences and credits

- `skills/cartoon-3d-short` is based on the free **Claude Animated Shorts** skill by Mr omi, <https://github.com/mromidev/claude-animated-shorts> (MIT, see [`skills/cartoon-3d-short/LICENSE`](skills/cartoon-3d-short/LICENSE)). Its reference frames and contact sheets (frames from third-party shorts) are left out of this repository; see [`skills/cartoon-3d-short/references/README.md`](skills/cartoon-3d-short/references/README.md).
- `skills/check-animation` measures with the same kinds of metrics as an earlier research on ten Shorts; it ships measured profiles (numbers only) and written analyses of nine reference videos, not their frames.
- The original parts of this repository (the `check-animation` skill, the docs, the example script and report) are MIT-licensed, see [`LICENSE`](LICENSE). The example media (video, frames) are CC BY 4.0, see [`LICENSE-MEDIA.md`](LICENSE-MEDIA.md). A summary of every licence is in [`NOTICE.md`](NOTICE.md).
- Story facts in the sample: Plutarch (*Life of Theseus*), Plato (*Phaedo*), Hobbes (*De Corpore*). Sound is synthesized in code; the sample's voice is generated with ElevenLabs.
