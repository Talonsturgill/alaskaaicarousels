# F. Animating the library: making painted cutouts move in code

Research file for the video playbook. Scope: how to turn a library of painted transparent PNGs (five full-body poses and five head-and-shoulders faces per character, plus backdrop and foreground layers) into real animation inside Remotion 4.0.399, with no paid image or video generation.

Tagging. [S: url] means a page I read during this research (December 2026) says it. [R] means my own reasoning or a code sketch I wrote for this library. Code sketches are [R] unless marked otherwise. Where a page could not be read or did not hold the fact, I say so.

Version warning that runs through this file. Several Remotion features are newer than 4.0.399. Version numbers rise in order, so anything marked "available from 4.0.4xx or 4.0.5xx" below is not in the installed version and needs an upgrade before use [R]. I flag each one.

License baseline. Remotion itself is free "for individuals and companies of up to 3 people", and a company license is "Required if you do not qualify for the Free License" (Automators $0.01 per render with a $100 monthly minimum, Creators $25 per seat per month) [S: https://www.remotion.dev/docs/license/pricing.md]. @remotion/paths, @remotion/noise and @remotion/shapes are MIT [S: https://www.remotion.dev/docs/paths/, https://www.remotion.dev/docs/noise/, https://www.remotion.dev/docs/shapes/]. @remotion/lottie and @remotion/rive pages link to the Remotion License [S: https://www.remotion.dev/docs/lottie/, https://www.remotion.dev/docs/rive/].

---

## 1. Cut-out puppet animation of a single painted still

### 1.1 What the studios do, and what transfers

**Toon Boom Harmony.** A cut-out model is broken into separate parts, each on its own layer. Pegs are "a special type of layer that do not contain any drawing" and move the drawings beneath them. A forearm is a child of the arm and a hand a child of the forearm, so the hand follows both. Arms link to the torso, legs to the hips. "Your character rig should always have a master peg which connects to all of its parts." Render order follows the timeline stack, and a layer can be nudged on Z to change order mid-shot [S: https://docs.toonboom.com/help/harmony-24/premium/getting-started/character-building.html]. Harmony also has a Bone deformer that lets a single unsplit drawing bend at joints: "The Bone deformation allows you to create a bone-like structure in which each part is solid", and Harmony "will deform the drawing to make it look articulated" [S: https://docs.toonboom.com/help/harmony-24/advanced/getting-started/deformation.html]. The pages I read did not cover pivots, joint patches or drawing substitution, so I cannot quote Harmony on those.

**Moho bones.** "Each bone has a single parent (or maybe no parent at all, in which case it's called a root bone)." "When a parent bone is moved, all of its children move with it." Each bone has an adjustable region of influence, and bones are "invisible in the final Moho output" because they act only through attached layers [S: https://www.lostmarble.com/moho/manual/bone_layers.html]. The page covers vector layers. It does not describe binding image layers or smart bones.

**Adobe Character Animator.** Artwork is a layered Photoshop or Illustrator file whose layer names auto-tag parts: Head with eyes, brows, Blink layers, and a Mouth group. The mouth set is Ah, D, Ee, F, L, M, Oh, R, S, Uh, W-Oo, Neutral, Smile, Surprised, and "all the mouth shapes are driven by audio except neutral, smile, and surprised which come from the camera." A group attaches at its Origin handle, or at its bounding-box center if none exists. Sticks make rigid segments: "The area around the segment cannot bend, but the segment can stretch or shrink", with a gap left at the elbow so it can bend [S: https://helpx.adobe.com/adobe-character-animator/using/prepare-artwork.html].

**Spine.** Region attachments become meshes ("converted to a mesh attachment with 4 vertices, one in each corner"), a Trace button builds a hull from alpha, and "Meshes can be deformed automatically when bones are transformed by using weights." Deform keys move vertices only in straight lines and "should be avoided or kept to a minimum" [S: https://esotericsoftware.com/spine-meshes]. Two-bone IK pulls a child's tip to a target bone and is "useful for many tasks such as keeping feet from penetrating the floor during a walk animation" [S: https://esotericsoftware.com/spine-ik-constraints].

**Live2D Cubism.** Warp deformers bend the mesh inside them, rotation deformers turn it: "If you want to rotate an object without changing its shape, use a rotation deformer", because large rotation by warp shrinks the shape through linear vertex interpolation [S: https://docs.live2d.com/en/cubism-editor-manual/deformer/].

**What transfers to code [R].**
1. A tree of transforms with one master node (Harmony master peg, Moho root bone). In React this is nested absolutely positioned divs, each with its own `transform-origin` at the joint.
2. Pivot handles stored as data per part (Character Animator Origin). Keep a JSON rig file per character: part image, parent, pivot in parent space, z order.
3. Rigid parts that rotate at joints (Character Animator sticks, Spine bones without meshes). This covers 90 percent of what a 30-second news short needs.
4. Substitution for mouths, hands and eyes (Character Animator mouth group). Swap images, do not deform them.
5. Mesh warp only for soft areas (cloth, hair, a bending torso), and only when rigid rotation shows seams.
6. Two-bone IK for planted feet and hands on props (Spine IK). In code this is the law of cosines on two segment lengths.

### 1.2 Cutting the still into parts

The full-body poses are single paintings, so each part has to be cut out once, offline, and the area behind it filled.

**Cut list for one pose [R].** Head (with neck stub), torso, upper arm, forearm, hand, for the arm that will move. The other arm can stay painted on the torso if it never moves. Mouth and eye patches come from the face set (section 3). Legs only if the character walks (section 2).

**Overlap at joints [R].** Cut each child part with extra paint past the joint, a round cap centered on the pivot, so the child covers the parent at every rotation angle inside its range. The parent keeps its own paint under the joint. This is the cut-out version of Character Animator's elbow gap: the overlap hides the seam because a round cap rotating about its own center never exposes an edge. Keep rotation ranges modest (shoulder about plus or minus 35 degrees, elbow 0 to 90) so the cap is never stretched past what was painted.

**Feathered seam [S] plus [R].** CSS `mask-image` takes gradients and uses only the mask's alpha: "element areas masked by opaque sections of the mask-image will be rendered, while areas masked by transparent image sections are hidden" [S: https://developer.mozilla.org/en-US/docs/Web/CSS/mask-image]. MDN's example is `mask-image: radial-gradient(black 50%, transparent 60%)` [S: same]. For a part, a 6 to 12 px alpha ramp at the cut edge blends it into the layer below [R]. Better still, bake the feather into the PNG alpha at cut time so the render does no masking work [R].

**Filling what the moved part used to cover.** When the forearm rotates away from the torso, the torso image must have paint where the arm was.
- OpenCV `cv.inpaint(img, mask, 3, cv.INPAINT_TELEA)` fills a masked region from its neighbors. Two algorithms: Telea's Fast Marching Method (2004) and Navier-Stokes (Bertalmio, Bertozzi, Sapiro 2001). The tutorial frames it as repair of small damaged areas such as strokes and spots [S: https://docs.opencv.org/4.x/df/d3d/tutorial_py_inpainting.html]. License: "OpenCV 4.5.0 and higher versions are licensed under the Apache 2 License" [S: https://opencv.org/license/]. Caveat [R]: on an arm-sized hole in painted texture, Telea gives a smeared blob. It is fine for thin gaps and for areas a moving part only uncovers briefly.
- LaMa, "Resolution-robust Large Mask Inpainting with Fourier Convolutions" (WACV 2022), "generalizes surprisingly well to much higher resolutions (~2k) than it saw during training (256x256)". It takes an image plus a mask named `[image]_maskXXX[suffix]` in the same folder, runs with `python3 bin/predict.py model.path=$(pwd)/big-lama indir=... outdir=...`, and the Docker script accepts `device=cpu` [S: https://github.com/advimman/lama]. Code license Apache 2.0 [S: https://github.com/advimman/lama/blob/main/LICENSE]. The big-lama weights mirror on Hugging Face is listed as apache-2.0 [S: https://huggingface.co/smartywu/big-lama]. Caveat [R]: this is a one-time offline step per pose, run locally, costing nothing per video. Painted texture can come out softer than the original, so check each fill at 100 percent.
- Cheapest of all [R]: avoid the hole. Choose motion where the moved part stays over its original silhouette most of the time (small gesture beats), and keep the big gestures for the "present" pose, which already has the arm out.

### 1.3 Rotating parts about joints in Remotion

```tsx
// [R] one rig node. Children are positioned in the parent's local space,
// so rotations compose down the tree like Harmony pegs or Moho bones.
type PartProps = {
  src: string
  x: number            // part's top-left inside parent
  y: number
  pivot: [number, number] // joint, in this part's own pixels
  rot: number          // degrees
  z?: number
  children?: React.ReactNode
}
const Part: React.FC<PartProps> = ({src, x, y, pivot, rot, z = 0, children}) => (
  <div style={{
    position: 'absolute', left: x, top: y, zIndex: z,
    transformOrigin: `${pivot[0]}px ${pivot[1]}px`,
    transform: `rotate(${rot}deg)`,
  }}>
    <Img src={staticFile(src)} />
    {children}
  </div>
)
```

Caveat [R]: CSS `z-index` only sorts inside one stacking context, and every transformed div creates one. To put a forearm in front of the torso while the upper arm sits behind it, render the arm chain twice (behind and in front) and show one copy, or flatten the tree into a list of parts with computed world transforms and sort by z. The flat list is cleaner for anything beyond one arm.

**Two-bone IK in code [R].** For a hand that must touch a prop: given upper length a, forearm length b, and distance d from shoulder to target, the elbow angle is `acos((a*a + b*b - d*d) / (2*a*b))` and the shoulder angle is the target angle minus `acos((a*a + d*d - b*b) / (2*a*d))`. Clamp d to `a + b` so the arm never pops. This mirrors Spine's two-bone IK with its bend direction flag [S for the concept: https://esotericsoftware.com/spine-ik-constraints].

### 1.4 Mesh and puppet warp in the browser

Use warp for soft motion (a breathing torso, a coat hem, hair), not for limbs.

- **SVG `feDisplacementMap`.** Displaces `in` by channels of `in2` with `P'(x,y) = P(x + scale*(XC - 0.5), y + scale*(YC - 0.5))`. MDN's example feeds `feTurbulence baseFrequency="0.05" numOctaves="2"` into `feDisplacementMap scale="50" xChannelSelector="R" yChannelSelector="G"`. Baseline widely available since July 2015 [S: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap]. Use [R]: a painted gradient map as `in2` (mid gray = no move) with `scale` animated from `useCurrentFrame()` gives a cheap localized bulge or sway. Keep `scale` under about 10 on characters or the paint smears. Feed `feTurbulence` a frame-driven `seed` or `baseFrequency` only if you want shimmer (heat, water), never on faces. Caveat [R]: SVG filters on a 1080x1920 layer every frame add render time, so apply them to the smallest element that needs them.
- **PixiJS `MeshPlane`.** "renders a texture mapped to a plane with configurable vertex density". Built with `texture`, `verticesX`, `verticesY`. Deform by editing `plane.geometry.getAttribute('aPosition').buffer.data` and calling `buffer.update()` [S: https://pixijs.download/release/docs/scene.MeshPlane.html]. PixiJS is MIT [S: https://github.com/pixijs/pixijs]. To drive it from Remotion, stop the ticker with `app.ticker.stop()` and call `app.renderer.render(app.stage)` yourself [S: https://pixijs.com/8.x/guides/concepts/render-loop.md], once per Remotion frame inside an effect keyed on `useCurrentFrame()`, guarded by `delayRender()` until textures load [R]. Remotion's rule is to "Code your video in a way that animations run purely off the value of useCurrentFrame()" and to use `delayRender()` when loading [S: https://www.remotion.dev/docs/flickering]. Remotion has no official Pixi package. Its third-party page does not mention PixiJS, Spine or Live2D [S: https://www.remotion.dev/docs/third-party].
- **@remotion/three.** A plane mesh with the PNG as texture, vertices moved per frame, inside `<ThreeCanvas width height>`. You "can (and must)" animate declaratively from `useCurrentFrame()` instead of `useFrame()`. During render `frameloop` is forced to `'never'` [S: https://www.remotion.dev/docs/three-canvas]. Three "does not render with the default OpenGL renderer", so set `Config.setChromiumOpenGlRenderer('angle')` or `chromiumOptions: {gl: 'angle'}` for `renderMedia()` [S: https://www.remotion.dev/docs/three].
- **@remotion/skia** also works but needs a webpack override and an entry-point loader, and is slow on CPU without `--gl=angle` [S: https://www.remotion.dev/docs/skia].

Pick [R]: feDisplacementMap for small soft motion with zero new dependencies. A Three plane mesh if real grid warp is wanted, since @remotion/three is official and already solves the frame-sync problem.

### 1.5 Can Spine or Live2D runtimes run inside Remotion?

- **Spine.** Web runtimes exist in the spine-ts family: Web Canvas, WebGL, Web Player, Web Components, Three.js (spine-threejs) and PixiJS (spine-pixi) [S: https://esotericsoftware.com/spine-runtimes]. The API's `Animation.apply` takes an explicit `time` ("The time in seconds the skeleton is being posed for") with `lastTime` of -1 on the first call [S: https://esotericsoftware.com/spine-api-reference], so posing per Remotion frame is possible [R]. License: each user of a product built on the runtimes needs "their own Spine Editor license, unless you have licensed the Spine Editor" [S: https://esotericsoftware.com/spine-runtimes-license]. Editor prices read: Essential $69, Professional $379, Enterprise $2,499 base plus $379 per user, Enterprise required over $500,000 annual revenue. "Meshes and other advanced features are not included" in Essential, and IK is Professional [S: https://esotericsoftware.com/spine-purchase]. Verdict [R]: a one-time paid editor license plus manual rigging in a GUI app. It conflicts with the no-spend, no-manual-work direction, and the code rig in 1.3 covers the same ground for this style.
- **Live2D.** "License only required upon releasing your content. Not during trial or development." "Individuals and small-scale businesses are exempt from the license agreement and payment", but "small-scale" is not defined by revenue on that page, video content has its own plans, and the license must be done "at least one month prior to the release" [S: https://www.live2d.com/en/sdk/license/]. I found no Remotion integration [S: https://www.remotion.dev/docs/third-party]. Verdict [R]: models must be built by hand in the Cubism Editor with deformers and parameters. Too much manual setup for a daily newsroom, and the license terms for video need a direct answer from Live2D before use.
- **Rive and Lottie** run in Remotion officially (section 4). They suit props, icons and graphics more than painted characters, because both need the art rebuilt in their own editors [R].

---

## 2. Walk and gesture cycles for cut-outs

### 2.1 Walk timing

Richard Williams' tempo chart, as quoted from The Animator's Survival Kit (page 109) by a student blog, frames per step at 24 fps:
- 4 frames: very fast run, 6 steps a second
- 6 frames: run or very fast walk, 4 steps a second
- 8 frames: slow run or "cartoon" walk, 3 steps a second
- 12 frames: "Brisk, business-like walk", the "Natural" walk, 2 steps a second
- 16 frames: strolling walk, 2/3 of a second per step
- 20 frames: elderly or tired person, almost a second a step
- 24 frames: slow step, one step per second
[S: https://s184753.blogspot.com/2019/01/more-research-animators-survival-kit.html]. Confidence moderate: a secondary quote of the book, but it agrees with AnimSchool, which says most walks are "on 12s" and that 16s and 8s were common in older 2D work [S: https://blog.animschool.edu/?p=588], and with SIGGRAPH's HyperGraph notes, which give 8 to 16 frames per step at 24 fps with "a half second per step being about average" [S: https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/walking/learning_to_walk.htm].

Converted to 30 fps [R]: keep the seconds, not the frames. Natural walk 0.5 s per step = 15 frames per step, 30 frames per full cycle. Strolling 0.67 s = 20 frames. Cartoon walk 0.33 s = 10 frames.

### 2.2 Walk key poses

Four main poses per step: contact (front heel down), down (hips lowest), passing (back leg passes the front), up (hips highest) [S: https://blog.animschool.edu/?p=588]. A Monmouth University page adapted from Williams places contacts at frames 1, 13 and 25 of a 24-frame cycle, down at 4 and 16, and push-off at 10 and 22, with passing exactly between contacts and the body moving up there [S: https://animation.monmouth.edu/instruct/?p=351]. HyperGraph adds the one rule that breaks walks most often: feet "must stay locked to the ground", or the walk reads as sliding [S: HyperGraph URL above].

**For this library [R].** There is one painted "walk mid-stride" pose. Two ways to make it walk:
1. Cheap and convincing at phone size: keep the walk pose whole, translate it across the frame at constant speed, and add a vertical bob that hits its low point at contact and down and its high point at passing. One cycle at 30 fps natural walk is 15 frames per step, so `bob = -6 * Math.abs(Math.sin(Math.PI * frame / 15))` px gives two highs per cycle (one per step). Add a 1 to 2 degree torso rock in counter-phase and a head that lags the torso by 2 frames. Flip the image horizontally every other step only if the stride is symmetric enough to hide it.
2. Real legs: cut thigh, shin and foot from the walk pose, rig hips as the root, and key the four poses above. Drive the feet with the two-bone IK from 1.3 so contacts stay planted while the hips advance. This is a few hours of rig work per character, once.
Option 1 gets most of the value. Option 2 matters only if walking becomes a recurring shot.

### 2.3 Anticipation, overshoot, follow-through, moving holds

Definitions from the twelve principles (Thomas and Johnston, The Illusion of Life, 1981) as summarized on Wikipedia [S: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation]:
- Anticipation prepares the audience for an action (a dancer bends the knees before jumping).
- Follow through and overlapping action: loose parts keep moving after the body stops and are pulled back. Parts move at different rates. Drag is a part taking a few frames to catch up.
- Moving hold: animating between two very similar positions so even still characters show subtle motion like breathing and don't look "lifeless".
- Slow in and slow out: more drawings near the start and end of an action.
- Secondary action supports the main action without distracting from it.
- Arcs: natural movement follows arched paths, mechanical movement goes straight.

**Code mapping in Remotion [R], with the APIs [S].**

`spring()` defaults are `mass: 1`, `damping: 10`, `stiffness: 100`, `overshootClamping: false`. Springs "can overshoot" and settle, raising `damping` reduces bounce, and `overshootClamping: true` stops it. `durationInFrames`, `delay` and `reverse` reshape the curve, applied in that order [S: https://www.remotion.dev/docs/spring]. `interpolate(input, inputRange, outputRange, options)` accepts multi-point ranges, `easing`, and `extrapolateLeft/Right` of `extend`, `clamp`, `identity` or `wrap` [S: https://www.remotion.dev/docs/interpolate]. Easing offers `quad`, `cubic`, `sin`, `exp`, `circle`, `back`, `elastic`, `bounce`, `bezier(x1,y1,x2,y2)`, `poly(n)` and the `in`, `out`, `inOut` modifiers [S: https://www.remotion.dev/docs/easing]. Version caveat: the interpolate page says an easing array per segment is allowed, and `wrap` with more than two keyframes changed at 4.0.539. Check per-segment easing arrays against 4.0.399 before relying on them [R].

```tsx
// [R] a "present" gesture timed to a word. t0 = word start frame.
const f = frame - t0
// anticipation: 4 frames back, then the hit
const antic = interpolate(f, [-4, 0], [0, -8], {
  extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  easing: Easing.out(Easing.quad),
})
// hit with a little overshoot (default spring overshoots slightly)
const hit = spring({frame: f, fps, config: {damping: 12}, durationInFrames: 12})
const shoulder = antic + hit * 38
// follow-through: forearm and hand use the same curve, delayed
const elbowHit = spring({frame: f - 2, fps, config: {damping: 9}})
const wrist = spring({frame: f - 4, fps, config: {damping: 7}}) * 10
```

Numbers [R]: 3 to 6 frames of anticipation at 30 fps reads clearly on a phone. Offset each child joint 2 frames behind its parent for overlap, and give children lower damping so they wobble a beat longer.

**Moving hold for every on-screen second [R].** This single change kills the slideshow read. `noise2D(seed, x, y)` returns a value in [-1, 1] that changes smoothly with x and y, and the same seed and inputs always give the same value [S: https://www.remotion.dev/docs/noise/noise-2d].

```tsx
// [R] idle life on any rigged character
const t = frame / fps
const breathe = 1 + 0.008 * Math.sin(t * 2 * Math.PI / 3.5)   // torso scaleY, 3.5 s breath
const sway = noise2D('sway-' + id, t * 0.3, 0) * 1.2            // degrees, torso
const headTilt = noise2D('head-' + id, t * 0.4, 1) * 2.5        // degrees, head
const headNod = noise2D('nod-' + id, t * 0.5, 2) * 3            // px, head y
```

Keep idle amplitudes small (torso under 1.5 degrees, head under 3) or the character looks drunk. Pivot the torso scale at the hips so breathing lifts the shoulders, not the feet [R].

**Blinks [R].** Every 2.5 to 5 seconds (seeded with `random()`, which "If the seed is the same, the output is always the same" [S: https://www.remotion.dev/docs/random]), close the eyes for 3 to 4 frames. Without painted closed eyes, crop the eye region from the face, and for those frames scale it to about 10 percent height at its center over a skin-colored lid shape sampled from just above the eye.

**Pose changes [R].** Five full-body poses are five key drawings. Hard-swap between them on a word, but hide the swap with a 3-frame squash (scaleY 0.97 then spring back) or by cutting during a camera push. A cross-fade between two poses reads as a slideshow, a swap on an accent reads as acting.

---

## 3. Mouth flaps synced to the voice track

### 3.1 How many mouth shapes are enough

Rhubarb's chart: "The first six mouth shapes (A-F) are the basic mouth shapes and the absolute minimum you have to draw for your character." Three more (G, H, X) are optional. The six "were invented at the Hanna-Barbera studios for shows such as Scooby-Doo and The Flintstones" [S: https://github.com/DanielSWolf/rhubarb-lip-sync]. Character Animator uses 11 audio-driven visemes plus Neutral, Smile and Surprised [S: https://helpx.adobe.com/adobe-character-animator/using/prepare-artwork.html]. A viseme priority list ranks full lip closure (m/b/p) and rounded lips (w/r/oo) as the most visible, and t/d, k/g, h as "hard or impossible to see" [S: https://kb.flawlessai.com/lip-sync-theory].

For this library [R]: the face set has one closed mouth (neutral, also smile, worried) and one open mouth (talking). Two shapes plus amplitude already beat a still. Getting to four is the sweet spot for a 1080-wide phone frame: closed (A/X), slightly open (B/C/E), wide open (D), rounded (F). The two in-between shapes can be made in code from the open mouth by scaling its patch (slightly open = scaleY 0.55, rounded = scaleX 0.7 and scaleY 0.8) [R]. Full-body shots show the mouth at a few dozen pixels, so flaps matter most on head-and-shoulders shots [R].

### 3.2 Making the mouth patch from the existing faces [R]

The neutral and talking faces should share framing. Diff them offline (OpenCV `absdiff` or the sharp library), threshold, and take the bounding box of changed pixels. That box is the mouth region. Crop it from each face, feather its edge 8 to 12 px (bake into alpha, or `mask-image: radial-gradient(black 55%, transparent 75%)` per the MDN gradient-mask method [S: https://developer.mozilla.org/en-US/docs/Web/CSS/mask-image]), and overlay the chosen patch on the neutral face at that box. Do the same for eyes using the surprised face. If a diff shows changes outside the mouth (a head tilt between paintings), that character's pair cannot be patched cleanly and should fall back to whole-face swaps.

### 3.3 Amplitude-driven flaps with @remotion/media-utils

- `useAudioData()` loads the whole file into memory. `useWindowedAudioData()` loads only the audio near the current frame [S: https://www.remotion.dev/docs/audio/visualization].
- `useWindowedAudioData({src, frame, fps, windowInSeconds})` returns `{audioData, dataOffsetInSeconds}`. Available from 4.0.240. Formats beyond WAV since 4.0.383. `windowInSeconds` cannot change after the first render. You must pass `dataOffsetInSeconds` on to the visualizer [S: https://www.remotion.dev/docs/use-windowed-audio-data]. Both version gates are below 4.0.399, so it works on the installed version [R]. The `requestInit` option arrived in 4.0.458 and is not available [R from S].
- `visualizeAudio({audioData, frame, fps, numberOfSamples, smoothing, optimizeFor, dataOffsetInSeconds})` returns `numberOfSamples` values in [0, 1], low frequencies on the left. `numberOfSamples` must be a power of two. `frame` is the frame of the audio track, not the composition, so subtract any audio offset. `optimizeFor: "speed"` exists from 4.0.83, `dataOffsetInSeconds` from 4.0.268 [S: https://www.remotion.dev/docs/visualize-audio].
- `getWaveformPortion({audioData, startTimeInSeconds, durationInSeconds, numberOfSamples, outputRange, dataOffsetInSeconds, normalize})` returns `{index, amplitude}` bars of volume only. `normalize` defaults to true (it was false by mistake from 4.0.267 to 4.0.279) [S: https://www.remotion.dev/docs/get-waveform-portion].

```tsx
// [R] mouth open amount for this frame from voice loudness
const {audioData, dataOffsetInSeconds} = useWindowedAudioData({
  src: staticFile('vo.wav'), frame: frame - voStart, fps, windowInSeconds: 10,
})
let open = 0
if (audioData) {
  const bars = getWaveformPortion({
    audioData, dataOffsetInSeconds, normalize: false,
    startTimeInSeconds: (frame - voStart) / fps,
    durationInSeconds: 1 / fps, numberOfSamples: 4,
  })
  const rms = Math.sqrt(bars.reduce((s, b) => s + b.amplitude ** 2, 0) / bars.length)
  open = rms
}
// map with hysteresis in a precomputed pass (see caveat)
```

Caveats [R]. Set `normalize: false` so a single loud frame does not read as "fully open" in a quiet window. Flaps that change every frame chatter, so hold each mouth for at least 2 frames (at 30 fps) and use two thresholds (open above 0.12, close below 0.06, tune per voice). Hysteresis needs the previous frame's state, and Remotion renders frames out of order across tabs, so compute the whole mouth track once (in `calculateMetadata` or a pre-render script with `getAudioData()`) and look it up by frame. Amplitude cannot tell "mmm" from "ahh", so labials will flap open. That is the known limit of amplitude flaps and why Rhubarb exists.

### 3.4 Rhubarb Lip Sync (phoneme-shaped flaps, offline, free)

- What it outputs: TSV (default), XML, JSON or DAT. JSON cues look like `{ "start": 0.00, "end": 0.05, "value": "X" }`. "At the beginning of the recording (0.00s), the mouth is closed (shape X)" [S: https://github.com/DanielSWolf/rhubarb-lip-sync].
- Shapes: A closed for P, B, M. B slightly open, clenched teeth, most consonants (K, S, T). C open, EH and AE, also an in-between from A or B to D. D wide open, AA. E slightly rounded, AO and ER, also an in-between from C or D to F. F puckered, UW, OW, W. G upper teeth on lower lip, F and V. H tongue behind upper teeth, long L. X idle for pauses [S: same].
- Options: `--extendedShapes` defaults to `GHX`, pass `""` for basic only. `--dialogFile` takes the script text, and "It is always a good idea to specify the dialog text." Recognizers: `pocketSphinx` (default, English) and `phonetic` (any language, less precise). Input: "WAVE (.wav) and Ogg Vorbis (.ogg)". `--quiet` and `--machineReadable` exist for tool integration [S: same].
- Preston Blair names: with DAT export, `--datUsePrestonBlair` maps A to MBP, B to etc, C to E, D to AI, E to O, F to U, G to FV, H to L, X to rest [S: same]. That mapping is the only Preston Blair chart I could read from a primary source. I could not find a readable primary page that draws the full Preston Blair set, so I give no further Preston Blair claims.
- Speed: the README says it "uses multithreading" with one thread per core and that more threads do not help [S: same]. It gives no seconds-per-minute figure, so measure on a 45-second Gemini track before scheduling it [R].
- License: Rhubarb is MIT. PocketSphinx, sphinxbase and the CMU US English acoustic model are under variations of 2-clause BSD [S: https://github.com/DanielSWolf/rhubarb-lip-sync/blob/master/LICENSE.md].

```tsx
// [R] map Rhubarb cues to the four-patch set
const PATCH: Record<string, 'closed'|'small'|'wide'|'round'> = {
  A: 'closed', X: 'closed', B: 'small', C: 'small', E: 'small',
  G: 'small', H: 'small', D: 'wide', F: 'round',
}
const t = (frame - voStart) / fps
const cue = cues.find((c) => t >= c.start && t < c.end)
const mouth = PATCH[cue?.value ?? 'X']
```

Because the script text is known (it is the TTS input), always pass it as `--dialogFile` [R from S].

### 3.5 Word and phoneme timing from aligners

- The narration already carries Gemini word timestamps, so words are solved [context]. Words drive gestures, blinks on pauses, and pose swaps on emphasized words [R].
- `@remotion/install-whisper-cpp` (MIT, from 4.0.115) installs whisper.cpp and transcribes locally [S: https://www.remotion.dev/docs/install-whisper-cpp/]. `transcribe()` needs a 16-bit 16 kHz WAV. `tokenLevelTimestamps: true` adds `--dtw`, "Recommended to get actually accurate timings", needs whisper.cpp 1.5.5 or later, and the docs say to prefer `t_dtw` over `offsets`. `splitOnWord` adds `--split-on-word`. Models range from `tiny` to `large-v3-turbo` [S: https://www.remotion.dev/docs/install-whisper-cpp/transcribe]. Use [R]: a cross-check on Gemini word times, not a phoneme source, since tokens are sub-words.
- Montreal Forced Aligner (Kaldi based, MIT, conda install) exists [S: https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner], but Rhubarb with `--dialogFile` already gives mouth-level timing, so a phoneme aligner adds little here [R].

**Sync offset [R].** Show each mouth shape 1 to 2 frames before its sound. The source pages I read did not state a lead, so treat this as a tuning value to check by eye.

---

## 4. Props, objects, graphics and depth

### 4.1 Springs, easing and noise on props [R]
Every prop that enters should arrive on a spring, not a linear slide. A tablet raised into frame: `spring({frame: f, fps, config: {damping: 14}})` for y, plus a 2-degree overshoot on rotation from a lower-damped spring delayed 2 frames. Signs and papers that hang: rotation from `noise2D` at 0.5 Hz, 1 to 2 degrees. A stamp or gavel hit: 3 frames of anticipation up, a fast `Easing.in(Easing.exp)` down, then a squash (scaleY 0.9, scaleX 1.08) springing back, keeping volume as the squash-and-stretch principle says [S: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation].

### 4.2 Drawn-on lines with @remotion/paths
`evolvePath(progress, path)` returns `strokeDasharray` and `strokeDashoffset` for a `<path>`. 0 is invisible, 1 fully drawn, above 1 devolves from the start [S: https://www.remotion.dev/docs/paths/evolve-path]. The package (MIT) also has `getLength`, `getPointAtLength`, `getTangentAtLength`, `interpolatePath`, `warpPath` and more [S: https://www.remotion.dev/docs/paths/]. Uses [R]: underline a key figure on the word that names it, draw arrows from a character's pointing hand to a callout, and move a dot along a path with `getPointAtLength` while its tip draws.

### 4.3 @remotion/shapes
MIT SVG shape generators [S: https://www.remotion.dev/docs/shapes/]. The shape list did not render for me, but `makeStar({innerRadius, outerRadius, points: 5})` appears in the custom presentation example [S: https://www.remotion.dev/docs/transitions/presentations/custom.md].

### 4.4 Maps: drawing a state on
- Data: `us-atlas` ships `states-10m.json` (quantized, not projected) and `states-albers-10m.json` (projected with `d3.geoAlbersUsa().scale(1300).translate([487.5, 305])` to fit 975x610), derived from Census Bureau cartographic boundary shapefiles, 2017 edition [S: https://app.unpkg.com/us-atlas@3.0.1/files/README.md].
- `topojson.feature(topology, object)` "Returns the GeoJSON Feature or FeatureCollection", and `topojson.mesh` returns shared borders once. ISC license [S: https://github.com/topojson/topojson-client].
- `d3.geoPath(projection)` with a null context returns an SVG path string for any GeoJSON. `path.centroid()` gives a label point and `path.bounds()` a zoom box. D3 is ISC [S: https://d3js.org/d3-geo/path]. `projection.fitSize([width, height], object)` fits the object into the box [S: https://d3js.org/d3-geo/projection].

```tsx
// [R] Texas outline drawn on, then a pin drop with a ripple
const states = feature(topo, topo.objects.states) as FeatureCollection
const texas = states.features.find((s) => s.properties?.name === 'Texas')!
const projection = geoAlbers().fitSize([900, 900], texas)
const d = geoPath(projection)(texas)!
const draw = interpolate(frame, [0, 40], [0, 1], {
  extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic),
})
const {strokeDasharray, strokeDashoffset} = evolvePath(draw, d)
const [px, py] = projection([-97.74, 30.27])!   // Austin
const drop = spring({frame: frame - 45, fps, config: {damping: 9}})
const ring = interpolate(frame - 55, [0, 25], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})
// pin: translateY((1 - drop) * -120). ripple: circle r = 10 + ring*60, opacity 1 - ring
```

For Alaska use its own projection (the Albers USA composite moves Alaska as an inset) [R]. Remotion's own map guide uses MapLibre GL JS and Turf.js, not d3: `interactive: false`, `fadeDuration: 0`, `delayRender()` released after `map.once('idle')`, `preserveDrawingBuffer: true`, and render with `--gl=angle` and `--concurrency=1` for WebGL-heavy maps [S: https://www.remotion.dev/docs/maps]. [R]: the d3 SVG route needs no tiles, no network and no WebGL, so it is the cheaper default for outlines and pins. MapLibre is for street-level or terrain shots.

### 4.5 Particles [R]
No particle package is in Remotion. Build them as a list seeded with `random('p-x-' + i)` [S: https://www.remotion.dev/docs/random] and position each as a pure function of frame (start point, velocity, gravity, `noise2D` drift). Never step a simulation frame by frame in state. Remotion's third-party page suggests "baking" physics (Matter.js) into a timeline for the same reason [S: https://www.remotion.dev/docs/third-party]. Uses: dust when a character lands from a pose swap, sparks on a "breaking" stamp, snow on Alaska backdrops.

### 4.6 Motion blur and its cost, on 4.0.399
- `<Trail layers lagInFrames trailOpacity>` duplicates its children once per layer, so cost scales with `layers`. From 3.2.39 [S: https://www.remotion.dev/docs/motion-blur/trail].
- `<CameraMotionBlur shutterAngle={180} samples={10}>`: each sample is a separate render pass, docs recommend 5 to 10 samples, and "The technique is destructive to colors", so keep samples low. Children must be absolutely positioned. From 3.2.39 [S: https://www.remotion.dev/docs/motion-blur/camera-motion-blur].
- Remotion now marks both "not recommended" and recommends `<HtmlInCanvasMotionBlur width height samples shutterAngle>` (default samples 8, shutter 180), plus a `motionBlur` prop on transitions [S: https://www.remotion.dev/docs/motion-blur-guide]. HtmlInCanvasMotionBlur is available from 4.0.529 [S: https://www.remotion.dev/docs/motion-blur/html-in-canvas-motion-blur] and transition `motionBlur` from 4.0.545 [S: https://www.remotion.dev/docs/motion-blur-guide]. Neither exists in 4.0.399 [R].
- Rule [R]: on 4.0.399, wrap only the moving element (a swung arm, a whip pan) in `<CameraMotionBlur samples={5}>` for the 6 to 10 frames it moves fast, never the whole composition. Five samples on a 10-frame burst adds about 40 extra frame renders, which is cheap. On the whole 45-second video it would multiply render time roughly by the sample count.

### 4.7 @remotion/transitions on 4.0.399
- `<TransitionSeries>` with `linearTiming({durationInFrames})` or `springTiming({config})`. A transition overlaps its neighbors, so a 40-frame and a 60-frame scene with a 30-frame transition total 70 frames [S: https://www.remotion.dev/docs/transitions/transitionseries.md].
- Presentations and their versions: `fade`, `slide`, `wipe` (directions `from-left` through `from-bottom-left`, eight in all) [S: https://www.remotion.dev/docs/transitions/presentations/wipe], `flip` from 4.0.54 (`direction`, `perspective` default 1000) [S: https://www.remotion.dev/docs/transitions/presentations/flip], `clockWipe` from 4.0.74 (needs `width`, `height`) [S: https://www.remotion.dev/docs/transitions/presentations/clock-wipe], `iris` from 4.0.316 (needs `width`, `height`) [S: https://remotion.dev/docs/transitions/presentations/iris]. `cube` is from 4.0.540 and is not in 4.0.399 [S: https://www.remotion.dev/docs/transitions/presentations/cube].
- Custom presentations: a function returning `{component, props}`. The component receives `children`, `presentationDirection` ("entering" or "exiting"), `presentationProgress` (0 to 1), `presentationDurationInFrames` (from 4.0.153) and `passedProps`. The docs' star wipe builds a `makeStar` path, centers it with `getBoundingBox` and `translatePath`, and clips the entering scene with it [S: https://www.remotion.dev/docs/transitions/presentations/custom.md]. Section 5 uses this hook for action-driven transitions.

### 4.8 @remotion/lottie and @remotion/rive
- Lottie: install `@remotion/lottie` with `lottie-web` [S: https://www.remotion.dev/docs/lottie/]. `<Lottie animationData>` with `loop`, `playbackRate`, `direction`, `renderer` ("svg", "canvas" or "html", from 4.0.105). Memoize `animationData`, since a new identity restarts the animation [S: https://www.remotion.dev/docs/lottie/lottie]. Remotion seeks with lottie-web's `goToAndStop()`, so some expressions can flicker [S: https://www.remotion.dev/docs/lottie/]. Use [R]: free Lottie icons for props (a ticking clock, a checkmark), never for the painted characters.
- Rive: `<RemotionRiveCanvas src fit alignment artboard animation onLoad>`, with `onLoad` from 4.0.58 and `assetLoader` from 4.0.181. The examples import from `@rive-app/canvas-advanced`. The page does not mention state machines [S: https://www.remotion.dev/docs/rive/remotionrivecanvas]. Rive text runs can be set in `onLoad` (the docs set a run named "city" to "Tokyo") [S: same], which is useful for a reusable lower-third [R].

### 4.9 @remotion/three for 2.5D depth
Install `three`, `@react-three/fiber`, `@remotion/three`, `@types/three`. Use `<ThreeCanvas width height>`, animate from `useCurrentFrame()`, pass `layout="none"` to any `<Sequence>` inside, and render with the `angle` GL backend [S: https://www.remotion.dev/docs/three, https://www.remotion.dev/docs/three-canvas]. The inherited `<Sequence>` props on ThreeCanvas arrive at 4.0.528, so on 4.0.399 wrap it in a normal Sequence instead [R from S].

2.5D recipe [R]: put backdrop, midground and character PNGs on planes at z = -6, -3 and 0 with a perspective camera. A slow dolly (camera z 10 to 9.2 over the shot) plus a 1-degree yaw gives real parallax from the existing layers, with no new art. The same effect in plain CSS: one parent with `perspective: 1200px`, children with `translateZ`, and animate the parent. CSS is cheaper to render and avoids WebGL flags, so start there and move to Three only if lighting or real 3D cards are wanted.

---

## 5. Transitions that come from the action

### 5.1 The editing ideas
- Match cut: "a cut from one shot to another in which the composition of the two shots are matched", linked by action or subject, with the bone-to-satellite cut in 2001 as the graphic match example [S: https://en.wikipedia.org/wiki/Match_cut].
- Cutting on action: cut to another view that matches the first shot's action. It makes a "visual bridge" that pulls attention from the edit and "gives the impression of continuous time" [S: https://en.wikipedia.org/wiki/Cutting_on_action].
- Whip pan: "the camera pans so quickly that the picture blurs into indistinct streaks", "commonly used as a transition between shots" [S: https://en.wikipedia.org/wiki/Whip_pan]. That page does not say the blur hides the cut, which is my inference [R].

### 5.2 Building them in Remotion [R]

**Cut on a gesture.** The character's arm swings out on a spring (section 2.3). Cut on the frame of peak angular speed, which is the first 2 to 4 frames after the anticipation ends. The next shot opens with the arm already moving the same direction (the present pose, or a prop sliding in the same direction). No presentation needed, just a hard cut placed by the gesture's timing.

**Wipe by a moving object.** A foreground layer (a painted pillar, a passing truck, the character crossing frame in the walk pose) travels across at speed. A custom presentation clips the entering scene with a rectangle whose left edge follows that object's trailing edge, so the new scene appears to be revealed by it. Use the presentation API: render the wiping object in the entering branch, compute its x from `presentationProgress`, and set the clip from the same x [S for the API: https://www.remotion.dev/docs/transitions/presentations/custom.md].

**Graphic match.** End shot A on a round form (a gavel head, a clock, a pin ripple), start shot B on a round form at the same screen position and size. `iris({width, height})` centered there, or a short `fade` of 4 to 6 frames, carries it.

**Whip pan in code.** Exiting scene translates out, entering scene translates in, both blurred only along the motion axis, with blur tied to speed.

```tsx
// [R] custom presentation: horizontal whip pan
const Whip: React.FC<TransitionPresentationComponentProps<{width: number}>> =
  ({children, presentationDirection, presentationProgress, passedProps}) => {
  const w = passedProps.width
  // ease in to a fast middle, ease out at the end
  const p = Easing.inOut(Easing.exp)(presentationProgress)
  const x = presentationDirection === 'exiting' ? -p * w : (1 - p) * w
  // speed peaks at progress 0.5
  const speed = 1 - Math.abs(presentationProgress - 0.5) * 2
  const blur = Math.round(speed * 60)
  const id = 'whip-' + presentationDirection
  return (
    <AbsoluteFill>
      <svg width={0} height={0} style={{position: 'absolute'}}>
        <filter id={id} x="-20%" y="0" width="140%" height="100%">
          <feGaussianBlur stdDeviation={`${blur} 0`} edgeMode="duplicate" />
        </filter>
      </svg>
      <AbsoluteFill style={{transform: `translateX(${x}px)`, filter: `url(#${id})`}}>
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  )
}
// use with linearTiming({durationInFrames: 8}) at 30 fps
```

Why SVG and not CSS `blur()` [S plus R]: `stdDeviation` with two numbers sets x and y separately, and "If stdDeviation is 0 in only one of X or Y, then the effect is that the blur is only applied in the direction that has a non-zero value" [S: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stdDeviation]. CSS `blur()` takes one radius, which blurs in every direction and looks like defocus, not motion [R]. MDN advises widening the filter region for larger blurs (`x="-30%" ... width="160%"`) [S: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feGaussianBlur]. Timing [R]: 6 to 10 frames total at 30 fps, with the blur peaking at the midpoint where both scenes are mostly off screen. Add a whoosh on the sound track timed to the midpoint. Alternative on 4.0.399: wrap the translating scenes in `<CameraMotionBlur samples={5}>` for real temporal blur at higher render cost and some color loss [S: https://www.remotion.dev/docs/motion-blur/camera-motion-blur].

**Motivate the whip [R].** A whip pan reads best when something in shot A looks or points off frame first (the character's head turns, the hand points), so the camera seems to follow attention. Put the head turn 4 to 6 frames before the whip starts.

---

## Ranked: most visible improvement for least effort, for this library [R]

1. **Moving holds on every character, every frame** (noise2D sway, breathing scale at the hips, seeded blinks). Hours of work, applies to every video, removes the frozen-still read on its own.
2. **Amplitude mouth flaps on head-and-shoulders shots** from `useWindowedAudioData` plus `getWaveformPortion`, using the neutral and talking faces as a diffed, feathered mouth patch, with a precomputed track, 2-frame minimum hold and hysteresis. Uses art the library already has.
3. **Pose swaps on stressed words** with a 3-frame anticipation squash and spring settle, timed from Gemini word timestamps. Turns five stills into acting beats.
4. **Spring and anticipation on every prop and caption entrance**, plus evolvePath underlines and arrows on key words. No new art.
5. **One rigged gesture arm per character** (upper arm, forearm, hand cut from the present pose, overlap caps, inpainted torso via LaMa once offline), driven by spring with 2-frame follow-through. Highest payoff per hour among the rig jobs.
6. **Action-driven transitions**: cut on the gesture, foreground-object wipes, and the SVG whip pan custom presentation in place of cross-fades.
7. **Parallax depth** from the existing backdrop and foreground layers with CSS perspective and translateZ, moving to @remotion/three only if needed.
8. **Drawn-on state maps** with us-atlas, topojson-client, d3-geo and evolvePath, plus pin drop and ripple.
9. **Rhubarb four-patch lip sync** with `--dialogFile`, once the amplitude version is live and the two code-derived mouth shapes look right.
10. **Walk via bob and rock on the single walk pose.** Leave full leg rigs, mesh warp, Spine and Live2D for later or never. Spine and Live2D cost money or licensing review and need manual GUI rigging. Upgrading Remotion past 4.0.545 unlocks HtmlInCanvasMotionBlur, transition motion blur and the cube presentation, which is worth a separate upgrade check.

## Sources that could not be read or did not hold the fact
- https://www.remotion.dev/docs/transitions/custom-presentation failed at its site. The `.md` path for the same page worked.
- The Remotion transitions index pages did not list presentations, so each presentation page was read on its own.
- Rhubarb's README gives no processing speed figure.
- No primary page drawing the full Preston Blair chart was found. Only Rhubarb's mapping to Preston Blair names is used.
- Toon Boom pages read did not cover joint patches, pivots or drawing substitution. Moho page did not cover image-layer binding or smart bones.
- MFA README did not describe its output format.
- Easing.back's default overshoot value is not on the Remotion Easing page.
