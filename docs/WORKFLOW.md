# Workflow: from idea to a checked short

1. **Facts and script.** Pick one true story with a physical cause and effect, plus an everyday analogy. Write the script in short punchy sentences (about 3.7 words per second, 55-70 s). Get it approved before building anything. See `skills/cartoon-3d-short/SKILL.md`, "Pipeline".
2. **Voice.** Record or generate `voice.wav` and make word timings (`words.json`). A fast draft voice (a local TTS) is enough while building; switch to the final voice only after the picture is approved.
3. **Build.** Copy `skills/cartoon-3d-short/templates/bridge/` to `src/videos/<name>/`, register a composition, and write the shot plan (`story.ts`: shots, camera keys, lens blur, impact kicks) timed to the words. Build the world (`world.ts`, `paint.ts`, `build.ts`) and the cast (`toon.ts`, `cast.ts`).
4. **Look checks.** Render stills (`templates/scripts/bridge-stills.mjs`) at the frames that matter and look at them before rendering the whole video.
5. **Sound.** Synthesize effects and music on the final timeline (`templates/audio/`), duck the music under the voice, and master to about -14 LUFS.
6. **Render.** Render in 60-frame chunks (a long single render can crash the headless browser), concatenate with ffmpeg and mux the audio.
7. **Check.** Run `/check-animation` on the render. Pass the true visible cut times with `--shots` so the shot count is exact.
8. **Fix and repeat.** Each difference has a lever: camera keys and drift (`story.ts`), lens blur table and a sharpen pass (grade), the hold-frame cadence (`Bridge.tsx`), the grade and tint (`grade.ts`), set dressing and effects (`world.ts`, `cast.ts`).

## Changing the voice after the picture is built

If the script or the voice changes, do not stretch the rendered video. Instead:

1. Keep the picture's original timeline and map it to the new voice with anchors (match old and new words, add an anchor about every 1.5 s, keep stretch within about 0.45x-2.3x).
2. Pass every sound-effect and music time through the same map.
3. In the composition, convert each output frame to a (fractional) source frame through the map, so every frame is rendered fresh.
4. Re-render (captions are burned in), then mux the sound.

## Pitfalls seen while making the sample

- Cutout cards (flat characters) and 3D props must not intersect: keep paths clear, and attach held items to the character's own drawing instead of floating them as separate cards.
- A flat card's arm cannot hit a 3D object. For a real hammer strike, draw the bench, plank and nail in the same card as the character and compute where the strike lands.
- Near-camera props fill the frame fast; check every camera against the props near its path.
- The checker's shot detector can count a fast glide as extra shots; give it the real cut list.
