# Animation details of the reference (what is modelled, how detailed, how real)

Read from full-resolution frames (1080x1920) at 1.0, 3.2, 3.8, 11, 18, 25, 30.5, 33, 34, 40, 58.5, 64.7 s and from contact sheets of the rest.
Rule of the whole film: **every surface carries real, small, separate detail** (individual pebbles, wood grain, bolts, lettering), while the figures stay
deliberately flat. Detail is what makes the world feel real next to the flat cartoon cast; a world made of plain colour areas breaks the look.
Reference detail numbers (scripts/detail_probe.py): 42 % of the picture is busy texture, ~345 distinct colours, 1.8 % glint pixels, 2.7 % ink-black, ~215 small objects per frame.

## 1. Trains
- **Steam locomotive** (0-3 s, 58-62 s): black boiler with a brass-ringed smokebox door, a round **number plate "7"** in gold, a large glowing **headlamp** (white-yellow, bloom around it), a funnel-shaped smokestack, a red-and-green cowcatcher grille with vertical bars, handrails, green/yellow trim lines along the boiler, wheels and rods visible from the side, coupling, and a bright pilot light. Seen head-on in a one-point perspective: the loco fills the middle of the frame and the rails converge on it.
- **Smoke**: a thick, dark, volumetric column (black in the canyon, warm brown in the sunset), soft-edged with internal shading, tilting with the speed; at the end it is lit gold from below. Plume shape changes with the beat: straight up (steady), leaning back (speed), whipped sideways when the train derails.
- **Passenger cars**: "VANDERGOLD" painted in gold lettering on a dark blue-green Pullman with gold pinstripes; lit windows showing a red velvet lounge with a lamp, a small table and a passenger; wooden carriage sides with vertical boards and arched windows (frames, sills, sweat-beaded passenger inside holding a blue enamel mug with white speckles).
- **Station trains**: several loco and car models parked in the hall (blue, green, orange liveries) - background trains are not placeholders.
- Motion detail: sparks off the wheels when the rail kicks sideways, the loco yaws and rolls as it leaves the track, the whole train follows the S-bend like a snake, then falls off the span; the smoke trails behind it.

## 2. Tracks and ballast
- **Rails** are steel with a visible **rail head, web and foot**, a brownish rust web and a bright specular strip on top (highlights slide along the rail as the camera moves). Rails are slightly bowed/imperfect, not ruler-straight.
- **Fishplates and bolts**: at every joint two bolted splice plates with hex nuts and round bolt heads, tie plates, and the **gap** itself is a real dark slit about a finger wide (macro shots at 11 s, 18 s, 31-34 s). The gap is the film's hero object and is modelled with a measuring caliper/scale showing numbers 0-16.
- **Sleepers (ties)**: individual timber ties with grain, cracks, chamfered edges and slightly different shades; chalk **scribbles/marks** on some ties ("3 F E" style marks).
- **Ballast**: hundreds of **individual pebbles**, each a separate rounded stone in 10-20 shades (terracotta, grey, cream, pink, blue-grey) with its own shadow; dense near the camera, shrinking to texture far away. The ballast bed has a clear shoulder and slope, then sand with scattered pebbles.
- **Heat colour code**: rails go neutral steel -> warm yellow glow -> yellow-magenta gradient (hot) with glints/sparkles travelling along the head; a wavy heat-shimmer distortion appears on the far canyon wall above hot rails.
- **Bridge deck tracks**: rails on wooden deck planks with long perspective, brass/gold-coloured rails at sunset with a glowing edge light.
- Distance cues: telegraph poles every ~20 m with **cross-arms, blue-green glass insulators and sagging wires**, small cacti and desert shrubs along the track edge, a blue marker flag on a pole at the measuring spot.

## 3. Terrain and structures
- **Canyon**: huge faceted rock walls with a **layered strata** (deep red, orange, pale orange bands), smooth-shaded low-poly facets, cracks, overhangs, small trees and bushes clinging to ledges; a vertical blue abyss (gradient from light to deep blue with thin streak textures) with the far rim as a hazy purple-blue mesa. Strata stretch into long speed streaks when the camera whips.
- **Steel arch bridge** (50-63 s): lattice trusses, arched underside, vertical hangers, deck with lampposts, bunting; golden-hour rim light; scaffold towers (blue-grey lattice) down into the canyon with ladders and cross-braces.
- **Crane**: yellow lattice tower with cables, hook, counterweight; workers sit on planks and beams with legs hanging over the drop; a plank with two bolts over the void.
- **Union Station hall**: long glass vault with iron ribs, red-brick facade with rows of arched windows, a **clock with roman numerals** and a dome, bunting garlands in red-white-blue, crates stacked in a pyramid with printed stencil lettering, plank floor with visible grain and long truss shadows, a blue-white **checkerboard tile** floor, red carpet and a gold-bar pyramid (stepped voxel look) with money bags printed with "$".
- **Desert** plain: orange sand with footprints and tracks, distant rail yard with many tiny trains, mesas on the horizon.
- **Sky**: saturated blue with soft cumulus; at the climax a pink-purple-gold sunset gradient with a haze layer.

## 4. Props that carry the story (all readable, none overlay)
Banner "FIRST LINE IN / GETS IT ALL!" (two-colour serif, perspective-correct, slightly blurred on the whip), "UNION" in carved letters, newspaper **The Red Mesa Herald - THE CLICKETY CLACK LINE!** (masthead, dateline, volume number, body-text lines, an engraving of a locomotive, curved paper with a soft shadow), calendar "1880 - MAY" tear-off in a green wooden box with a thermometer, caliper with a numbered scale, ALL ABOARD! sign on a stick, blue marker flags, money bags and chests, striped umbrella and deck chair, tea cup, lamp posts with gold finials, a hat that flies off in the blast.

## 5. Characters (flat, but built with care)
- Construction: big white round head with a **thick dark ink outline** (tapering, slightly hand-drawn), tiny face marks, a **brown hair patch with scalloped edge**, a bean torso in printed clothing, thin black stick limbs with small dark joints, round hands, and no feet detail. Torso and clothes carry texture: quilted/brocade yellow vest with buttons and a **watch chain**, teal vest with **suspenders** and a **red polka-dot neckerchief**, black coat with gold braid and a sash for the tycoon.
- Hats are the identity: blue-white **pinstripe engineer cap** with a button and peak; black **top hat** with a gold band; **bowler hats** in glossy dark grey with a 2D specular streak; brown work caps; each hat has a highlight shape drawn on top, so flat cards still look glossy.
- Expressions are held and clear: half-lidded smirk, squinting teeth-gritted effort, ring eyes with a sweat drop, wide shock with a small "o" mouth, closed-eye contentment, **purple rage** (whole head turns purple, brows down, grid of teeth, three white steam puffs from the hat). Moustaches and side hair are small separate marks.
- Lighting of the cast: cast shadows fall on tracks and decks; a soft shade tint on the side away from the sun; figures sit at the right scale in the world (the engineer is about the height of a rail tie length).
- Secondary cast are copies with other hats/colours (workers on the beam, passengers in windows, a newspaper reader).

## 6. Effects
Heat shimmer distortion, rail sparkle glints (4-point), **sparks** that fly and fall with gravity, **steam puffs** (white, soft, with a dark outline-free edge), smoke volumes, a **fireball with a mushroom cloud** (orange core, brown rim, embers), flying hat spinning, motion-blur whip pans, speed-line streak textures on fast walls, bloom on the headlamp and sun, lens-flare light on the glass roof.

## 7. Lighting, lens and grade
- One key light (sun) with soft but long shadows (rail shadows, truss shadows across the floor); warm lit sides, cool blue shade; bounce light from the orange sand into shadows; at the climax low golden sun.
- Wide-angle lens (strong perspective, rails converge hard), ground-level camera, shallow depth of field only on whips and in the closest macro shots; most shots are sharp end to end.
- Grade: saturated, slightly magenta in the shade, warm sand and rock, deep blue sky, deep shadows not crushed (p05 about 38), highlights near 212.

## 8. Detail density (how to judge "is it detailed enough")
Count, in a still of a medium shot: separate small objects (target 150-300), surfaces with texture (target 40 % of the frame), distinct colours (target 300+), glints (target about 1-2 % of pixels). One lettering prop or readable object in most shots. If a shot is a plain colour field with a figure on it, it is below this reference. See scripts/detail_probe.py for the numbers.
