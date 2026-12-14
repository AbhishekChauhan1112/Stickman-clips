# What nine reference shorts have in common (and what changes with the subject)

The user's reference set is **9 vertical shorts (1080x1920, 30 fps, 55-67 s) from one family of 3D-world / flat-bean-cast shorts**: the railroad gaps
short (the original reference) and `ref1`..`ref8`. Contact sheets (16 frames each) of ref1-8 are in `assets/ref_sheets/`. All numbers come from
`scripts/measure.py` and `detail_probe.py`; profiles are in `references/profiles/`. `compare_ref.py` uses min..max of all nine (plus a small tolerance).

| Video | Subject and set | Colour world |
|---|---|---|
| railroad | train, canyon bridge, station hall | red / orange canyon, golden-hour finale |
| ref1 | astronaut crew, "no flushing tonight": mission control, spaceship toilet, space flybys | night blue-black, white stars; very dark (mean luma 63) |
| ref2 | prison break and a vault: cell, vault door, guard rooms, airport x-ray lane | warm orange jumpsuits against blue / grey, gold vault |
| ref3 | gold mine and a rich man with dynamite: timber tunnels, rail cart, top hats | one warm brown-orange mine world (95 % red/orange/yellow hues) |
| ref4 | fortress and rocket / arrow cart (ancient China): stone wall, green hills, armies, explosion | green fields + grey stone; the only greener set (25 % green hues) |
| ref5 | roller-coaster inventor: fair, loops, night / day, car crash, explosion | saturated green / blue day, a night-blue sequence |
| ref6 | pirates and a cook with oil: ship deck, storm sea, ship in waves | warm wood deck, then deep blue stormy ocean |
| ref7 | pink paint prison: cell blocks, pink cells, paint lab, truck | cold grey-blue + hot pink |
| ref8 | samurai camp with bombs: night camp, tent interior, moon | night blue + campfire orange; flattest contrast |

## Traits that hold in every one of the nine (these are the style)
- **The camera never rests**: moving 95-100 % of the running time (median 97-100 %), median speed 13-41 % of frame width per second, push-in (zoom) 5-17 %/s. A still hold is the exception.
- **Cut rhythm**: 20-30 shots per minute (median shot 1.35-2.5 s); only 3-13 % of running time is in shots under 1 s; 28-34 % to 50 % of the time in 2.5-5 s shots, 18-48 % in shots over 5 s.
- **Joins are mostly short dissolves** (0.25-0.44 s; 42-96 % of the joins are dissolves; the rest are hard cuts or whips). One reference (ref1) has a fade through black at 4 s; the others have none. Nobody ends on a fade or an end card.
- **Light changes inside shots** (luma IQR 3-18): the picture breathes (flashes, torches, sun-through-door).
- **Loudness -14 LUFS** exactly (-14.0 to -14.1), loudness range 1.6-3.2 LU: voice-forward, flat.
- **Sharp images**: Laplacian sharpness 1100-2500, edge density 8-20 %.
- **Captions**: white, bold, lowercase-ish, 1-3 words, centred in the lower third (rows 67-74 % of the height), black edge; always on.
- **New pictures per second 17-28** (animation is not "on twos": camera updates every frame, but many shots hold figures for a few frames, held-frame share 6-41 %).
- **Every idea is a visible object with readable in-world text**: signs, calendars, screens ("NO FLUSHING TONIGHT", "OFF COURSE", "LANE 2", "CELL 24", "UPSIDE-DOWNER", "P-618", "FIRST!"), labelled props, time-stamped monitors, a banner, a newspaper.
- **Cast**: bean head, tapering heavy ink outline, thin stick limbs, hats / hair as the only costume marker, expressions held (smirk, panic, grin), one or two characters per shot with extras as copies; a character's colour change shows emotion.
- **Sets are detailed and lit**: hundreds of separate small objects per frame (170-310), palette 170-350 distinct colours, busy surfaces 28-53 % of the picture, glints / speculars 1.3-5.3 %, a clear key light with soft shadows, bloom on lamps / sun / fire.

## What varies with the subject (so do NOT score it as a difference)
- **Brightness and colour**: mean luma 63-131, hue shares (red-orange 13-95 %, blue 3-82 %, green 1-25 %), saturation 0.28-0.63, warm/cool balance -39..+67. Dark night stories (ref1, ref8) are legitimately dark; a warm mine is legitimately orange. Judge colour by whether the colour world fits the story and the picture still reads (shadows 2-50, highlights 167-245), not by matching one tint.
- **Pace within the band**: 20-29 shots/min. Fast montages (ref3, 29 shots/min) and calmer ones (ref8, 20 shots/min, 49 % of time in 2.5-5 s shots) both belong.
- **How the story ends**: an explosion or fireball (railroad, ref4, ref5), a deadpan reaction, a gag object (ref7 knitting), a held shot of the hero. Some hold the last picture still (end speed ~0), some keep the camera moving.
- **Whether a fade-through-black is used**: rare.

## Story and picture habits seen across the set (use when judging a video)
1. **Cold open in the first second on the funny premise, in a place with a face**: the hero (or a prop that is the premise: a toilet, a vault, a pirate hanging from a ship) is on screen with the first spoken words; there is no title card.
2. **A "world rule" shown as a prop** (a red neon sign, a pink swatch, a calendar, a coin in a gap, a bomb that is only a pot) and then **broken** by a comedy beat.
3. **Escalation by scale change**: tiny hero -> huge consequence; macro of a mechanism (a rail joint, a rocket tube, a cooking pot, a fuse) and then a wide of the result (a car flip, an explosion, a storm at sea).
4. **Aerial / wide establishing shots between scenes** (a flyover of a town, a flight over the sea, a drone view of the fair) used as the place change, often with a whip.
5. **A character-to-camera beat**: a smirk or a stare into the lens once per scene.
6. **Cutaways to screens or posters** (monitor, CCTV, newspaper, banner, chalkboard) to carry exposition without narration.
7. **The punchline lands on a visible effect** (glow, smoke, explosion, a flying hat), then a deadpan reaction shot of one or two characters.

## Camera moves seen in the set
Dolly-in along a rail / corridor, push-in on a face, crane or vertical drop, orbit around a prop, whip-pan with motion blur for place changes, a follow-through from a macro into a wide, low-angle (ground level) hero shots with a wide lens, a roll / tilt on impact. Shots rarely sit on a tripod.
