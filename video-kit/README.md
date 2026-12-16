# video-kit: coded video from a scene plan

Owner, December 8th, 2026: "create the library and then use code to make videos from the library",
and "I need a bullshit slideshow to never be made... it's not about blocking bad, it's about
creating good."

This kit is how an Alaska video's picture is made. One Remotion composition, `PlanFilm`, reads a
scene plan (PLAYBOOK section 5), stages each scene once in a set built in depth, puts rigged cast
and acting props in it, keys every gesture and every prop act to a spoken word, and films the scene
with a camera that has real coverage angles and moves. `scripts/deck_reel.py --film` then lays the
Gemini voice and the rotation's music under it and runs the sound and motion checks.

There is no code path in the kit that moves a whole painted picture as a shot's only action, and no
timer. A shot with nothing acting inside its own frames throws before a frame is drawn.

## Commands a run uses

```
# once per engine clone (the read only clone of alaska-ai-weekly's video-engine, npm ci done)
python3 scripts/video_kit.py install --engine <clone>/video-engine [--custom <dir of shot .tsx>]

# voice timing, mouth shapes and the merged film.json (takes come from reel_voice's cache)
python3 scripts/video_kit.py prep --plan out/<ed>/scene_plan.json --kit out/<ed>/kit.json \
    --copy out/<ed>/copy.json --out out/<ed>/film.json
python3 scripts/video_kit.py timing --film out/<ed>/film.json        # each word's second

# look first, then render the silent picture
python3 scripts/video_kit.py still  --engine <clone>/video-engine --film out/<ed>/film.json --frames 0,90,180 --out out/<ed>/stills
# still also writes out/<ed>/stills/index.json (each frame's absolute path, second, pixel size and words).
# Name that file in every reviewer's and the judge's brief: they hold Read and Write only and can't list
# a folder, and a contact sheet cell (240 px) is not evidence of a type size. For frames made another way:
python3 scripts/video_kit.py index  --dir out/<ed>/stills [--film out/<ed>/film.json]
python3 scripts/video_kit.py render --engine <clone>/video-engine --film out/<ed>/film.json --out out/<ed>/silent.mp4

# voice, music, sound check, motion check, <video>.reel.json (runs deck_reel.py --film with the
# plan's own line starts)
python3 scripts/video_kit.py voice --film out/<ed>/film.json --silent out/<ed>/silent.mp4 \
    --copy out/<ed>/copy.json --out out/<ed>/reel.mp4 --lane velocity --edition <ed> [--square-out out/<ed>/reel_sq.mp4]
```

`voice` passes `--no-log` only when asked (previews). A real post lets deck_reel.py log its track.

Self-test, no browser, no network, in CI: `python3 scripts/video_kit.py --self-test`.

## Inputs

**scene_plan.json** is PLAYBOOK section 5 as written, plus two fields every shot must carry:
`purpose` (hook, context, answer, proof, turn, payoff...) and `camera.angle` (front, reverse,
overhead, low, high). `normalizePlan` turns shots into frame ranges and refuses a plan whose shots
leave a hole, overlap, miss frame 0 (H1) or put an action's peak outside its own shot.
`scripts/scene_plan.py` validates the editorial half of the plan, and this kit checks what it needs to
render.

**narration.json** beside copy.json, one line per plan line, in plan order. prep reads each line's
take from `.tmp/reel-voice` through `reel_voice.voice_all`. A missing take with no key exits 3 and
nothing is spent.

**kit.json** (or `plan.kit`, or `shot.kit` on a shot) binds the plan to the library. It is data,
never code:

```json
{
  "scenes": {"office": {
    "set": "office", "set_args": {"easel_x": 730},
    "actors": [{"id": "reader", "cast": "reader", "x": 300, "y": 1560, "scale": 1.5, "speaks": true, "look_at": "camera"}],
    "props": [{"id": "notice", "type": "notice", "x": 510, "y": 640, "args": {"rows": ["..."], "wrap_row": 9}}],
    "events": [
      {"prop": "notice", "act": "cascade", "at": {"s": 0}, "until": {"line": "l1", "word": "subjects"}},
      {"actor": "reader", "gesture": "point", "at": {"line": "l1", "word": "A"}, "target": "prop:notice.row9"}
    ]}},
  "shots": {"s1c": {"scene": "office", "subject": "actor:reader.medium", "camera": [{"dx": 170}]},
            "s2a": {"scene": "office", "subject": "prop:notice.row9.mid", "match": "prop:notice.row9"}},
  "captions": true, "tag": "ILLUSTRATION"
}
```

An event happens `at` a word (`{"line", "word", "occurrence"}`) or a second (`{"s"}`), and a span
act runs to `until`. prep refuses a word the voice never says and a word said twice with no
`occurrence`. Any key named like a timer (`at_fraction`, `fraction`, `delay`, `stagger`,
`then_at`, `at_frame`) is refused.

Every shot of a scene films the same staging at the same film time, so a wide, a medium and an
insert of one line show the same gesture on the same word. That is coverage. A shot picks its
scene, its `subject` (`actor:<id>.<face|head|chest|hand|feet|medium>` or
`prop:<id>.<anchor>`), and optional camera keys: a key without `at` adjusts the framing from the
shot's first frame (`dx`, `dy`, `zoom`, `focus`, `aperture`, `roll`), a key with `at` arrives on
its word with a new subject or framing.

## Outputs

`out/<ed>/film.json` (plan, bindings, word timing, a mouth shape and a loudness digit per frame),
`silent.mp4` (1080x1920, 30 fps), and from `voice` the voiced `reel.mp4` with `reel.mp4.reel.json`
(sha256, voice, track, sound and motion verdicts) and `reel.mp4.checks.json`.

## The rig

Rigged parts, not cut from images. Each cast member is a part table in `src/cast.json`: root,
pelvis, torso, neck, head, jaw, both eyes, lids and brows, mouth, upper and lower arm and hand on
each side, thigh, shin and foot on each side, every part with its parent, pivot and length. Parts
are vector, drawn in the engine's house style (ink outline, four-tone shading from
`lib/lighting`, the coat silhouette of `lib/Character.tsx`), because the Alaska cast is already
vector: a vector part bends at any joint with no seam and no inpainting, where a cut image tears at
the elbow and has nothing behind the arm when it moves.

`src/rig.ts` solves an actor at any frame:
- idle life: a breath on its own 3.2 to 4.2 s cycle, blinks with the odd double, saccades that snap
  in three frames, weight shifts, arms that drift off the ribcage (C9)
- gestures keyed to words: point, reach, holdup, shrug, nod, headshake, turn, look, walk, react,
  talk, present, tap, lean. Each has an anticipation pose and a peak pose, strikes on the word's
  first frame (C5), overshoots, settles and holds until the next gesture's anticipation (C4).
  Child joints trail the parent by two and four frames (overlap and follow-through), the eyes lead
  the head by three. Point, reach, tap and present aim at their target with two-bone IK on the
  part lengths, so the finger lands on the row the voice names. Walk moves the actor so it arrives
  on the word, with scissoring legs, a passing-position rise and counter-swinging arms.
- the mouth: prep aligns each word of the line to the Gemini take (voiced frames, syllable weights,
  every comma and full stop pinned to a real pause) and writes one Rhubarb shape per frame (X, A to
  H) from the word's spelling, opened or narrowed by the take's level frame by frame, held at least
  two frames, with M, B and P closing the lips. The mouth leads the sound by a frame. Loud syllables
  add a small head beat and lift the brows.

Cast in `cast.json`, each with a character card (role, three words, what each pose means, banned
uses): **reader** (the recurring Alaska AI reader who reads the record and puts a finger on the
line), **deckhand**, **official**, **trainee**, **engineer**. Three skeletons (adult, tall,
compact). `KitRigLook` renders every cast member and the gesture library to one still.

The reader talks in sync on camera. The engine's 2026-07-21 rule against narrator-synced mouths
was about a mouth flapping under a voice-over. Here the reader is the one reading, on screen, with
a gesture on the word it names.

## Props that act (`src/props/props.tsx`)

| type | acts |
|---|---|
| notice | `cascade` rows ink in as they are counted, `highlight` a marker sweeps a row while it is read, `mark` a row rings amber and its tab pops, `stamp` lands with a squash and inks, `ripple` a wave runs down the other rows, `dim`, `open` the rows part to show an empty dashed slot. Seen from the reverse it is the back of the sheet. |
| counter | `count` rolling digits in step with a cascade, a pop when it lands |
| chip | `show` a label that springs in on its word |
| gauge | `swing` the needle overshoots and settles |
| map | `draw` Alaska's coast draws on, `pin` drops with a ripple at a place: `args.place` names it in `assets/geo/ak-gazetteer.json` (USGS GNIS), prep fills its lon and lat and its `label`, which the map draws at the projected point. A typed lon and lat off GNIS, a pin with no place, or a chip naming a place beside the map is refused (owner, December 9th, 2026: maps must be geographically correct) |
| machine | `run` gears spin up and coast down, a piston pumps |
| clock, mug | always alive: the second hand ticks with an overshoot, steam rises |

Anchors (`row9`, `row9.end`, `slot`, `center`...) give eyelines, pointing targets and camera
subjects.

## Sets and angles (`src/sets/sets.tsx`)

`office`: the DOT&PF regional office in Juneau at a winter dusk. Depth 0.3 the channel through the
window (ferry crossing, gulls, water glints), 0.8 the panelled wall with shelf and ticking clock,
1.0 the actor plane (floor, the easel the notice hangs on, cast, props), 1.32 a desk corner, mug and
plant in front. Four layers, so any move separates them (M6).

Angles on one staging: `front`, `reverse` (the opposite wall with door and cabinet, the actor plane
mirrored so people face the other way and the key falls on their other side, paper seen from its
back), `overhead` (the desk top, props laid flat at `args.overhead`, a hand entering from the frame
edge to whatever the actor's gesture aims at), `low` and `high` (the camera below or above eye line,
each depth shifting by its own amount).

## Camera (`src/core.ts`)

Framings: extreme wide, wide, medium wide, medium, medium close, close, extreme close, insert,
overhead. Moves, starting on the shot's first frame (its sentence boundary) and landing on its
action's peak, or running the whole shot when the move says slow, creep or drift: push in, pull
out (reveal), truck, crane up, crane down, pan, tilt up, tilt down, arc, rack focus, hold (a held
frame still drifts a few px). A dolly changes each layer's scale by its depth, so near layers grow
faster than far ones. That difference is the parallax a zoom never makes. Focus blur grows with
distance from the focal depth, shallow by default on close and insert framings. A stamp landing
kicks the camera.

Transitions come from action: `cut on action` moves the cut to the nearest gesture's fastest frame
within four frames, `match cut` holds a named anchor's screen position across the cut and eases
into the new framing over 14 frames, `whip` smears across the cut from both sides. There is no
slide, wipe or crossfade on a timer.

## What can't be rendered

- a shot with nothing acting inside its frames (the slideshow guard, `idleShots`)
- a plan whose shots don't tile the film from frame 0, or whose action peaks outside its shot
- a binding keyed to a fraction of a shot or a frame count
- an event keyed to a word the voice never says
- a cast member, prop type or set the kit doesn't have

## The escape hatch

A shot can name `"component": "<Name>"`. `install --custom <dir>` copies `<Name>.tsx` (a default
export taking `{film, shot, frame, cam, scene}`) into `src/kit/custom` and registers it. The shot
still needs an event peaking inside it, so the guard holds for custom shots too. Use it for a scene
the library can't stage yet, then fold what it proves into the library.

## Sound

deck_reel.py mixes the voice at each plan line's `start_s` and the rotation's music under it, and
sound_check and motion_check must both pass before a reel.json is written. The plan's `sound`
entries (impacts, room tone) are not mixed yet.

## Sample

`video-kit/sample/preview.mp4` (480 px) is the first two lines of the December 7th DOT&PF story:
seven shots, five framings and two angles of one office, the reader pointing, tapping, talking and
shrugging on her words, the notice counting, stamping, highlighting and opening an empty slot.
