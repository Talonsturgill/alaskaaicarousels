// =============================================================================
// video-kit core: the pure math under every Alaska film the kit renders.
//
// No React and no imports, so `node video-kit/test/selftest.mjs` tests it in CI without a browser.
// Everything here is a pure function of the plan, the voice timing and the frame number: Remotion
// renders frames out of order across tabs, so nothing may carry state from one frame to the next.
//
// Owner, December 8th, 2026: "moving whole painted pictures around (slide in, zoom, pose swap) is a
// slideshow and doesn't count as coded video" and "it's not about blocking bad, it's about creating
// good." So the kit has no API that moves a whole picture as a shot's action, and no API that keys
// anything to a fraction of a shot. Every action is keyed to a second on the film clock or to a word
// of the voice, the way the playbook's scene plan names it (section 5, rules C4, C5, P2).
// =============================================================================

export const FPS = 30;
export const W = 1080;
export const H = 1920;

// ------------------------------------------------------------------ the scene plan (playbook section 5)

export interface PlanAction { who: string; verb: string; peak_s: number; peak_word: string }
export interface PlanCharacter {
  cast_id: string; acts_on_words: string; verb: string; pose_card_meaning?: string;
  entrance?: string; objective?: string; obstacle?: string;
}
export interface PlanLabel { id: string; carries_words: string; text_on_screen: string }
export interface PlanSound { type: string; what: string; at_s: number; why: string }
export interface PlanCamera { move: string; motivated_by: string; angle: string }
export interface PlanShot {
  shot_id: string; start_s: number; duration_s: number; framing: string; purpose: string;
  what_the_viewer_sees: string; what_it_adds_beyond_the_words: string;
  action: PlanAction; characters: PlanCharacter[]; props_and_labels: PlanLabel[];
  camera: PlanCamera; carry_into_next_cut: string; transition: string; sound: PlanSound[];
  caption_chunk: string; removed_and_why?: string;
  /** optional render bindings for the kit, see README "kit bindings" */
  kit?: ShotKit;
}
export interface PlanLine {
  line_id: string; text: string; start_s: number; end_s: number; accent_word: string;
  accent_word_s: number; claim_ids: string[]; shots: PlanShot[];
}
export interface PlanBeat { beat_id: string; summary: string; link_to_next: string; lines: PlanLine[] }
export interface ScenePlan {
  film_id: string; proposition: string; payoff_frame: string; hook_question: string;
  hook_answered_at_s: number;
  protagonist: {cast_id: string; named_in_line: string; objective: string; obstacle: string};
  beats: PlanBeat[];
  music: {track_id: string; bpm: number; in_at_frame: number; ending: string; edits_on_downbeats: boolean};
  ending: {last_line_id: string; loops_to_frame_0: string};
  length_s: number;
  kit?: KitBindings;
}

// ------------------------------------------------------------------ kit bindings (data, never code)

/** When an event happens: a word of a voice line (the normal way) or a second on the film clock. */
export interface At { line?: string; word?: string; occurrence?: number; s?: number; offset_s?: number }

export type GestureName =
  | 'point' | 'reach' | 'holdup' | 'shrug' | 'nod' | 'turn' | 'walk' | 'react' | 'talk'
  | 'present' | 'tap' | 'lean' | 'headshake' | 'look';

export interface ActorEvent {
  actor: string; gesture: GestureName; at: At;
  /** frames the pose holds after its peak before it releases; default holds to the next gesture */
  hold_s?: number;
  /** what the gesture is aimed at: "prop:<id>.<anchor>", "actor:<id>.head", "camera" */
  target?: string;
  side?: 'near' | 'far';
  /** walk: where to, in world x */
  to_x?: number;
}
export interface PropEvent { prop: string; act: string; at: At; until?: At; args?: Record<string, unknown> }
export type SceneEvent = ActorEvent | PropEvent;

export interface ActorSpec {
  id: string; cast: string; x: number; y?: number; facing?: 1 | -1; scale?: number;
  /** the actor whose mouth the voice drives (on camera narrator or a quoted speaker) */
  speaks?: boolean;
  emotion?: string;
  /** where the eyes rest when no gesture aims them */
  look_at?: string;
  /** visible between these film seconds only (an actor leaves the scene) */
  from_s?: number; to_s?: number;
}
export interface PropSpec { id: string; type: string; x: number; y: number; z?: number; scale?: number; args?: Record<string, unknown> }
export interface SceneSpec {
  set: string; set_args?: Record<string, unknown>;
  actors: ActorSpec[]; props: PropSpec[]; events: SceneEvent[];
}
/** a camera key: from the shot's start (no `at`) or arriving on a word. dx and dy nudge the framed
 *  point in world px, zoom overrides the framing's lens, focus names the depth held sharp. */
export interface CamKey { at?: At; framing?: string; subject?: string; dx?: number; dy?: number; zoom?: number; roll?: number; focus?: number; aperture?: number }
export interface ShotKit {
  scene?: string;
  /** coverage angle; defaults to plan camera.angle */
  angle?: string;
  /** what the camera frames; "prop:<id>[.<anchor>]" or "actor:<id>[.<anchor>]" */
  subject?: string;
  /** optional explicit camera keys; otherwise derived from the plan's framing and camera.move */
  camera?: CamKey[];
  /** match cut: the anchor whose screen position carries across the cut into this shot */
  match?: string;
  /** escape hatch: a custom shot component registered in src/kit/custom */
  component?: string;
  /** extra events that belong to this shot's scene */
  events?: SceneEvent[];
}
export interface KitBindings {
  scenes: Record<string, SceneSpec>;
  shots?: Record<string, ShotKit>;
  captions?: boolean;
  credits?: {music: string; sources: string[]; site: string; seconds?: number};
  /** brand tag in a corner (the daily film's ILLUSTRATION chip) */
  tag?: string;
  grade?: {warmth?: number; vignette?: number; grain?: number; bloom?: number};
}

/** what scripts/video_kit.py prep hands the composition */
export interface WordTime { w: string; s: number; e: number }
export interface LineTiming { line_id: string; start_s: number; end_s: number; words: WordTime[] }
export interface FilmData {
  plan: ScenePlan;
  kit: KitBindings;
  timing: {lines: LineTiming[]};
  /** one character per frame from visemes.start_frame: X A B C D E F G H, see VISEMES */
  visemes?: {fps: number; start_frame: number; track: string};
  /** per frame voice loudness 0..9 (one digit per frame), drives talk beats and breath */
  loudness?: {start_frame: number; track: string};
}

// ------------------------------------------------------------------ small math

export const clamp = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v));
export const clamp01 = (v: number) => clamp(v, 0, 1);
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
/** deterministic hash in [0,1) */
export const h01 = (a: number, b = 0) => {
  const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453;
  return x - Math.floor(x);
};
export const seedOf = (s: string) => {
  let h = 7;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) % 100003;
  return h / 997;
};

/** cubic-bezier(x1,y1,x2,y2) as CSS defines it, solved by Newton then bisection */
export function bezier(x1: number, y1: number, x2: number, y2: number) {
  const cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx;
  const cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
  const sx = (t: number) => ((ax * t + bx) * t + cx) * t;
  const sy = (t: number) => ((ay * t + by) * t + cy) * t;
  const dx = (t: number) => (3 * ax * t + 2 * bx) * t + cx;
  return (x: number) => {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    let t = x;
    for (let i = 0; i < 8; i++) {
      const e = sx(t) - x;
      const d = dx(t);
      if (Math.abs(e) < 1e-6) return sy(t);
      if (Math.abs(d) < 1e-6) break;
      t -= e / d;
    }
    let lo = 0, hi = 1;
    t = x;
    for (let i = 0; i < 30; i++) {
      const v = sx(t);
      if (Math.abs(v - x) < 1e-6) break;
      if (v < x) lo = t; else hi = t;
      t = (lo + hi) / 2;
    }
    return sy(t);
  };
}

/** Material 3 motion tokens (playbook M2). Nothing in the kit moves on a linear ease (M1). */
export const EASE = {
  standard: bezier(0.2, 0, 0, 1),
  decel: bezier(0.05, 0.7, 0.1, 1),
  accel: bezier(0.3, 0, 0.8, 0.15),
  inOut: bezier(0.45, 0, 0.55, 1),
};

/** an arrival that overshoots once and lands exactly on 1 at u = 1 (the engine's settle curve) */
export function settle(u: number, k = 4.2, w = 5.6): number {
  if (u <= 0) return 0;
  if (u >= 1) return 1;
  const e = Math.exp(-k * u) * Math.cos(w * u);
  const e1 = Math.exp(-k) * Math.cos(w);
  return (1 - e) / (1 - e1);
}

// ------------------------------------------------------------------ the plan, flattened to frames

export interface NShot {
  shot_id: string; line_id: string; from: number; dur: number; framing: string; angle: string;
  move: string; transition: string; plan: PlanShot; kit: ShotKit; scene: string; peak: number;
}
export interface NFilm {
  shots: NShot[]; lines: PlanLine[]; totalFrames: number; fps: number; problems: string[];
}

export const sec = (s: number, fps = FPS) => Math.round(s * fps);

/** Flatten beats, lines and shots into frame ranges, in film order, and list what is wrong. The
 *  shots tile the film with no hole and no overlap: a hole would be a black frame and an overlap two
 *  pictures at once. A shot's binding comes from shot.kit, then kit.shots[shot_id]. */
export function normalizePlan(plan: ScenePlan, kit: KitBindings | undefined, fps = FPS): NFilm {
  const problems: string[] = [];
  const lines: PlanLine[] = [];
  const shots: NShot[] = [];
  const k = kit || plan.kit || {scenes: {}};
  const scenes = Object.keys(k.scenes || {});
  for (const b of plan.beats || []) {
    for (const l of b.lines || []) {
      lines.push(l);
      if (!l.shots || !l.shots.length) problems.push(`line ${l.line_id} has no shot`);
      for (const s of l.shots || []) {
        const bind: ShotKit = {...(k.shots?.[s.shot_id] || {}), ...(s.kit || {})};
        const scene = bind.scene || scenes[0] || '';
        if (!bind.component && !k.scenes?.[scene]) problems.push(`shot ${s.shot_id} names no scene the kit knows`);
        shots.push({
          shot_id: s.shot_id, line_id: l.line_id, from: sec(s.start_s, fps), dur: sec(s.start_s + s.duration_s, fps) - sec(s.start_s, fps),
          framing: (s.framing || 'medium').toLowerCase(), angle: (bind.angle || s.camera?.angle || 'front').toLowerCase(),
          move: (s.camera?.move || 'hold').toLowerCase(), transition: (s.transition || 'cut').toLowerCase(),
          plan: s, kit: bind, scene, peak: sec(s.action?.peak_s ?? s.start_s, fps),
        });
      }
    }
  }
  shots.sort((a, b) => a.from - b.from);
  for (let i = 0; i < shots.length; i++) {
    const s = shots[i];
    if (s.dur < 6) problems.push(`shot ${s.shot_id} is ${s.dur} frames, under 6`);
    if (i === 0 && s.from !== 0) problems.push(`the first shot starts at frame ${s.from}, not 0 (H1)`);
    if (i > 0) {
      const p = shots[i - 1];
      if (p.from + p.dur !== s.from) problems.push(`shots ${p.shot_id} and ${s.shot_id} leave ${s.from - p.from - p.dur} frames between them`);
    }
    if (s.peak < s.from || s.peak >= s.from + s.dur) problems.push(`shot ${s.shot_id} peaks at frame ${s.peak}, outside its own frames`);
  }
  const last = shots[shots.length - 1];
  const totalFrames = last ? last.from + last.dur : sec(plan.length_s, fps);
  if (Math.abs(totalFrames - sec(plan.length_s, fps)) > 1) problems.push(`the shots run ${totalFrames} frames but length_s says ${sec(plan.length_s, fps)}`);
  return {shots, lines, totalFrames, fps, problems};
}

export function shotAt(film: NFilm, frame: number): number {
  let lo = 0, hi = film.shots.length - 1;
  while (lo < hi) {
    const mid = (lo + hi + 1) >> 1;
    if (film.shots[mid].from <= frame) lo = mid; else hi = mid - 1;
  }
  return lo;
}

// ------------------------------------------------------------------ words and times

export const bareWord = (w: string) => w.toLowerCase().replace(/[^a-z0-9']/g, '');

/** the second a word of a line starts, from the aligned voice; null when the word is not there */
export function wordTime(timing: {lines: LineTiming[]}, line: string, word: string, occurrence = 1): number | null {
  const lt = timing.lines.find((x) => x.line_id === line);
  if (!lt) return null;
  const want = word.split(/\s+/).map(bareWord).filter(Boolean);
  if (!want.length) return null;
  let seen = 0;
  for (let i = 0; i + want.length <= lt.words.length; i++) {
    if (want.every((w, j) => bareWord(lt.words[i + j].w) === w)) {
      seen++;
      if (seen === occurrence) return lt.words[i].s;
    }
  }
  return null;
}

/** an At to a film frame. Throws on a word the voice does not say: a gesture keyed to a word that
 *  is not spoken would land nowhere, which is the slideshow failure the kit exists to prevent. */
export function resolveAt(at: At, timing: {lines: LineTiming[]}, fps = FPS): number {
  if (typeof at.s === 'number') return sec(at.s + (at.offset_s || 0), fps);
  if (at.line && at.word) {
    const t = wordTime(timing, at.line, at.word, at.occurrence || 1);
    if (t === null) throw new Error(`video-kit: the voice never says "${at.word}" in line ${at.line}`);
    return sec(t + (at.offset_s || 0), fps);
  }
  throw new Error(`video-kit: an event needs {line, word} or {s}; got ${JSON.stringify(at)}`);
}

/** Lint a binding for a timer: anything keyed to a fraction of a shot or a bare frame count. */
export function timerProblems(kit: KitBindings): string[] {
  const out: string[] = [];
  const walk = (v: unknown, path: string) => {
    if (Array.isArray(v)) v.forEach((x, i) => walk(x, `${path}[${i}]`));
    else if (v && typeof v === 'object') {
      for (const [key, x] of Object.entries(v as Record<string, unknown>)) {
        if (/^(then_at|at_fraction|fraction|delay|stagger|at_frame|frac)$/.test(key)) {
          out.push(`${path}.${key}: the kit keys nothing to a fraction of a shot or a frame count; key it to a word or a second`);
        }
        walk(x, `${path}.${key}`);
      }
    }
  };
  walk(kit, 'kit');
  return out;
}

// ------------------------------------------------------------------ visemes

/** Mouth shapes, after Rhubarb's chart: X rest, A closed (M B P), B teeth (S T K), C open (EH AE),
 *  D wide (AA), E rounded (AO ER), F pucker (UW OW W), G teeth on lip (F V), H tongue (L). */
export const VISEMES = ['X', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'] as const;
export type Viseme = typeof VISEMES[number];
/** how open each shape is, for jaw drop and the talk beat */
export const VISEME_OPEN: Record<Viseme, number> = {X: 0, A: 0, B: 0.25, C: 0.6, D: 1, E: 0.55, F: 0.3, G: 0.2, H: 0.45};

/** The mouth at a film frame. The shape shows `lead` frames before its sound (the eye reads the lips
 *  ahead of the ear), so a track sampled at frame f reads the voice at f + lead. */
export function visemeAt(v: FilmData['visemes'] | undefined, frame: number, lead = 1): Viseme {
  if (!v || !v.track) return 'X';
  const i = frame + lead - v.start_frame;
  if (i < 0 || i >= v.track.length) return 'X';
  const c = v.track[i] as Viseme;
  return (VISEMES as readonly string[]).includes(c) ? c : 'X';
}

export function loudAt(l: FilmData['loudness'] | undefined, frame: number): number {
  if (!l || !l.track) return 0;
  const i = frame - l.start_frame;
  if (i < 0 || i >= l.track.length) return 0;
  return (l.track.charCodeAt(i) - 48) / 9;
}

/** Clean a raw per-frame shape string: every shape holds at least `minHold` frames (a one-frame
 *  mouth reads as chatter), and closed shapes (A, G) are kept even when short, because a lip that
 *  never closes on an M is the cheapest tell there is. Pure, so prep and the self-test share it. */
export function holdVisemes(raw: string, minHold = 2): string {
  const out = raw.split('');
  let i = 0;
  while (i < out.length) {
    let j = i;
    while (j < out.length && out[j] === out[i]) j++;
    if (j - i < minHold && i > 0) {
      const keep = out[i] === 'A' || out[i] === 'G';
      if (keep && j < out.length) { out[j] = out[i]; j++; }
      else if (!keep) for (let k = i; k < j; k++) out[k] = out[i - 1];
    }
    i = j;
  }
  return out.join('');
}

// ------------------------------------------------------------------ the rig's channels

export interface ArmCh { sh: number; el: number; wr: number; hand: HandShape; lift: number }
export type HandShape = 'relaxed' | 'open' | 'point' | 'fist' | 'hold' | 'palm';
export interface RigCh {
  x: number; y: number; lean: number; bob: number; breath: number; squash: number;
  headTilt: number; headTurn: number; headNod: number;
  eyeX: number; eyeY: number; lid: number; wide: number; brow: number;
  near: ArmCh; far: ArmCh;
  legN: number; legF: number; kneeN: number; kneeF: number; stride: number;
}

export const restArm = (side: 'near' | 'far'): ArmCh =>
  side === 'near' ? {sh: 7, el: 14, wr: 0, hand: 'relaxed', lift: 0} : {sh: -5, el: 16, wr: 0, hand: 'relaxed', lift: 0};

export function restRig(x = 0, y = 0): RigCh {
  return {
    x, y, lean: 0, bob: 0, breath: 0, squash: 0, headTilt: 0, headTurn: 0, headNod: 0,
    eyeX: 0, eyeY: 0, lid: 0, wide: 0, brow: 0, near: restArm('near'), far: restArm('far'),
    legN: 0, legF: 0, kneeN: 0, kneeF: 0, stride: 0,
  };
}

// ------------------------------------------------------------------ idle life (playbook C9)

/** A held character is never frozen: breath on a 3.2 to 4.2 s cycle with a hold at the top, a
 *  blink every 2 to 5.5 s with an occasional double, small saccades every 0.5 to 2.2 s that snap
 *  in three frames, and a weight shift every few seconds. Per actor seed, so two people never blink
 *  together. */
export function idle(frame: number, seed: number, fps = FPS) {
  const t = frame / fps;
  const cyc = 3.2 + h01(seed, 9) * 1.0;
  const p = ((t / cyc + h01(seed, 3)) % 1 + 1) % 1;
  const breath = p < 0.4 ? EASE.inOut(p / 0.4) : p < 0.52 ? 1 : 1 - EASE.inOut((p - 0.52) / 0.48);
  // blinks
  let blink = 0;
  {
    let ev = h01(seed, 5) * 2;
    for (let i = 0; i < 400 && ev < t + 0.4; i++) {
      const on = (t - ev) * fps;
      const dbl = h01(seed + 3.1, i) < 0.2;
      const one = (o: number) => (o >= 0 && o < 5 ? [0.55, 1, 1, 0.6, 0.2][Math.floor(o)] : 0);
      blink = Math.max(blink, one(on), dbl ? one(on - 7) : 0);
      ev += 2.0 + 3.5 * h01(seed + 1.7, i);
    }
  }
  // saccades: piecewise holds joined by 3 frame snaps
  const sacc = (axis: number) => {
    let ev = 0, prev = 0, cur = 0;
    for (let i = 0; i < 400; i++) {
      const hold_s = 0.5 + 1.7 * h01(seed + axis * 13.3, i);
      if (ev + hold_s > t) {
        const u = clamp01((t - ev) * fps / 3);
        return lerp(prev, cur, EASE.decel(u));
      }
      ev += hold_s;
      prev = cur;
      cur = (h01(seed + axis * 7.9, i + 1) - 0.5) * (axis ? 0.35 : 0.6);
    }
    return cur;
  };
  // weight shift: discrete, fast departure, slow settle
  const wgap = 2.8;
  const wi = Math.floor((t + h01(seed, 11) * wgap) / wgap);
  const wu = ((t + h01(seed, 11) * wgap) % wgap) / 0.9;
  const wPrev = (h01(seed + 2.2, wi - 1) - 0.5) * 2, wCur = (h01(seed + 2.2, wi) - 0.5) * 2;
  const weight = lerp(wPrev, wCur, settle(clamp01(wu)));
  return {breath, blink, eyeX: sacc(0), eyeY: sacc(1), weight};
}

// ------------------------------------------------------------------ gestures (playbook 6.4)

/** frames of anticipation and strike before a gesture's peak, and of release after its hold */
export const GESTURE_TIMING = {antic: 4, strike: 6, release: 12, settle: 10};

/** Each gesture is an anticipation pose and a peak pose over the rig's channels. The peak frame is
 *  the accent word's first frame (C5): the body accelerates into it, overshoots a touch past it and
 *  settles. Child joints trail the parent (shoulder, then elbow two frames later, then the wrist and
 *  hand four frames later), which is the overlap and follow-through of the twelve principles. */
export interface GesturePose {
  antic: Partial<Flat>; peak: Partial<Flat>; hand?: HandShape; side?: 'near' | 'far' | 'both';
  /** gestures that repeat inside their hold (a nod nods twice) */
  pulse?: {channel: keyof Flat; amp: number; period: number; count: number};
}
/** the channels a gesture can drive, flattened so arm joints have their own names */
export interface Flat {
  lean: number; bob: number; squash: number; headTilt: number; headTurn: number; headNod: number;
  brow: number; wide: number; eyeX: number; eyeY: number;
  nSh: number; nEl: number; nWr: number; nLift: number; fSh: number; fEl: number; fWr: number; fLift: number;
}

export const GESTURES: Record<GestureName, GesturePose> = {
  // aim comes from the target (IK), these are the defaults with no target
  point: {antic: {nSh: -6, nEl: 58, lean: -2, squash: 0.02}, peak: {nSh: 72, nEl: 8, nWr: -4, lean: 3, brow: 0.25}, hand: 'point', side: 'near'},
  reach: {antic: {nSh: -4, nEl: 64, lean: -3}, peak: {nSh: 64, nEl: 22, lean: 6}, hand: 'open', side: 'near'},
  holdup: {antic: {nSh: 20, nEl: 70, squash: 0.03, bob: 4}, peak: {nSh: 150, nEl: -18, lean: -2, headTilt: -4, brow: 0.3}, hand: 'hold', side: 'near'},
  // both forearms swing up and out, palms up, shoulders rise and the head tips: the far arm goes back so it shows past the body
  shrug: {antic: {squash: 0.03, bob: 4, nEl: 30, fEl: -20}, peak: {nSh: 24, nEl: 112, nWr: -36, nLift: 14, fSh: -26, fEl: -104, fWr: 30, fLift: 14, headTilt: 8, brow: 0.9, bob: -5, lean: -2}, hand: 'palm', side: 'both'},
  nod: {antic: {headNod: -3}, peak: {headNod: 9, brow: 0.1}, pulse: {channel: 'headNod', amp: 7, period: 9, count: 2}},
  headshake: {antic: {headTurn: 0.08}, peak: {headTurn: -0.2}, pulse: {channel: 'headTurn', amp: 0.28, period: 8, count: 3}},
  turn: {antic: {lean: -1}, peak: {headTurn: 0.55, lean: 2}},
  look: {antic: {}, peak: {}},
  walk: {antic: {lean: -2, squash: 0.02}, peak: {lean: 4}},
  react: {antic: {squash: 0.05, bob: 6, lean: 2}, peak: {lean: -9, nSh: 28, nEl: 70, fSh: 22, fEl: 66, wide: 1, brow: 1, bob: -8, headTilt: -5}, hand: 'open', side: 'both'},
  talk: {antic: {nEl: 30}, peak: {nSh: 30, nEl: 72, nWr: -10, headNod: 3, brow: 0.2}, hand: 'open', side: 'near'},
  present: {antic: {nSh: 4, nEl: 50, lean: -2}, peak: {nSh: 52, nEl: 30, nWr: -20, lean: 3, headTurn: 0.25}, hand: 'palm', side: 'near'},
  tap: {antic: {nSh: 40, nEl: 50}, peak: {nSh: 52, nEl: 30}, hand: 'point', side: 'near', pulse: {channel: 'nWr', amp: 10, period: 6, count: 2}},
  lean: {antic: {lean: -2}, peak: {lean: 8, headNod: 4}},
};

/** plan verbs to gestures, so a plan whose character "points" or "shrugs" renders without code */
export const VERB_GESTURE: [RegExp, GestureName][] = [
  [/\bpoint/, 'point'], [/\breach|\bgrab|\btouch/, 'reach'], [/\bhold(s)? up|\braise|\blift|\bshow/, 'holdup'],
  [/\bshrug/, 'shrug'], [/\bnod/, 'nod'], [/\bshake/, 'headshake'], [/\bturn/, 'turn'], [/\bwalk|\bstep|\bcross/, 'walk'],
  [/\breact|\bflinch|\bstartle|\bjolt|\bgasp/, 'react'], [/\bpresent|\boffer|\bgesture/, 'present'],
  [/\btap|\bcount|\btick/, 'tap'], [/\blean/, 'lean'], [/\blook|\bglance|\bwatch|\bread|\bscan/, 'look'],
  [/\bsay|\btell|\bspeak|\btalk|\bexplain|\bask/, 'talk'],
];
export function gestureForVerb(verb: string): GestureName | null {
  const v = verb.toLowerCase();
  for (const [re, g] of VERB_GESTURE) if (re.test(v)) return g;
  return null;
}

/** Weight of a gesture at `d` frames from its peak, for a joint delayed by `delay` frames.
 *  Returns [anticipation weight, peak weight]: anticipation rises over antic+strike frames before
 *  the strike, the strike takes the joint from the anticipation to past the peak (overshoot) and
 *  settles, the pose holds for `hold` frames, then releases on an accelerating curve. */
export function gestureWeights(d: number, hold: number, delay = 0): [number, number] {
  const {antic, strike, release, settle: st} = GESTURE_TIMING;
  const t = d - delay;
  const t0 = -(antic + strike);
  if (t < t0) return [0, 0];
  if (t < -strike) return [EASE.inOut((t - t0) / antic), 0];
  // strike: crosses the peak value on the peak frame and overshoots just after it
  const u = (t + strike) / (strike + st);
  const s = settle(clamp01(u), 4.6, 5.2);
  const a = 1 - clamp01((t + strike) / strike);
  if (t <= hold) return [a, s];
  const r = clamp01((t - hold) / release);
  return [0, (1 - EASE.accel(r)) * s];
}

/** two-bone arm IK in rig space (y down, angles from straight down, + toward +x). Returns the
 *  shoulder angle and the elbow's bend relative to it for a wrist at (tx, ty) from the shoulder. */
export function armIK(tx: number, ty: number, up: number, fore: number, bendSign = 1): {sh: number; el: number; reach: number} {
  const dist = Math.hypot(tx, ty);
  const d = clamp(dist, Math.abs(up - fore) + 1, up + fore - 0.5);
  const toTarget = Math.atan2(tx, ty);
  const cosA = clamp((up * up + d * d - fore * fore) / (2 * up * d), -1, 1);
  const cosE = clamp((up * up + fore * fore - d * d) / (2 * up * fore), -1, 1);
  const a = Math.acos(cosA);
  const e = Math.PI - Math.acos(cosE);
  const sh = (toTarget + bendSign * a) * 180 / Math.PI;
  return {sh, el: -bendSign * e * 180 / Math.PI, reach: dist};
}

// ------------------------------------------------------------------ the camera (playbook 6.5)

/** The camera in world terms. The world is laid out for a wide shot of the actor plane (depth 1):
 *  (cx, cy) is the world point at the frame centre, zoom the lens, dolly how far the camera has
 *  physically moved in (near layers grow faster than far ones: that difference is parallax),
 *  panX/panY a rotation (every depth shifts the same), roll in degrees, focus the depth in focus
 *  and aperture how fast the blur grows away from it. */
export interface Cam { cx: number; cy: number; zoom: number; dolly: number; panX: number; panY: number; roll: number; focus: number; aperture: number }
export const CAM0: Cam = {cx: 540, cy: 960, zoom: 1, dolly: 0, panX: 0, panY: 0, roll: 0, focus: 1, aperture: 0};

/** how a layer at depth z sits on screen: screen = (W/2,H/2) + scale * (world - anchor) + pan */
export function layerXform(cam: Cam, z: number, base: [number, number]) {
  // a dolly brings the camera nearer every layer by the same distance, so near layers (high z)
  // grow faster than far ones; that difference is the parallax a zoom alone never makes
  const s = cam.zoom / clamp(1 - cam.dolly * 0.55 * z, 0.25, 2);
  const ax = base[0] + (cam.cx - base[0]) * z;
  const ay = base[1] + (cam.cy - base[1]) * z;
  return {s, ax, ay, tx: W / 2 + cam.panX - s * ax, ty: H / 2 + cam.panY - s * ay};
}

export function toScreen(cam: Cam, z: number, base: [number, number], p: [number, number]): [number, number] {
  const L = layerXform(cam, z, base);
  return [L.tx + L.s * p[0], L.ty + L.s * p[1]];
}

/** blur in px for a layer at depth z (rack focus); 0 when the aperture is closed */
export function blurFor(cam: Cam, z: number): number {
  if (!cam.aperture) return 0;
  return clamp(Math.abs(z - cam.focus) * cam.aperture * 10, 0, 14);
}

/** Coverage. Each framing is a lens and the share of the frame height the subject fills, so a
 *  wide, a medium, a close and an insert of the same staged action are four looks at one world. */
export const FRAMINGS: Record<string, {zoom: number; dolly: number; yBias: number}> = {
  'extreme wide': {zoom: 0.8, dolly: 0, yBias: 0},
  wide: {zoom: 1.0, dolly: 0, yBias: 0},
  'medium wide': {zoom: 1.35, dolly: 0.08, yBias: -0.02},
  medium: {zoom: 1.75, dolly: 0.12, yBias: -0.04},
  'medium close': {zoom: 2.3, dolly: 0.16, yBias: -0.05},
  close: {zoom: 3.0, dolly: 0.2, yBias: -0.05},
  'extreme close': {zoom: 4.2, dolly: 0.24, yBias: 0},
  insert: {zoom: 3.4, dolly: 0.16, yBias: 0},
  overhead: {zoom: 1.0, dolly: 0, yBias: 0},
};
export const framingOf = (f: string) => FRAMINGS[f] || FRAMINGS[f.replace(/[-_]/g, ' ')] || FRAMINGS.medium;

/** The camera that puts a world point at depth z at the frame centre with a framing's lens. */
export function frameOn(p: [number, number], z: number, framing: string, base: [number, number], extra: Partial<Cam> = {}): Cam {
  const fr = framingOf(framing);
  const dolly = extra.dolly ?? fr.dolly;
  const zoom = extra.zoom ?? fr.zoom;
  // solve anchor so that layer z puts p at the centre: ax = p (in layer z), cx = base + (p-base)/z
  const zz = Math.max(0.05, z);
  const s = zoom / clamp(1 - dolly * 0.55 * zz, 0.25, 2);
  const yShift = fr.yBias * H / s;
  return {...CAM0, ...extra, zoom, dolly,
    cx: base[0] + (p[0] - base[0]) / zz, cy: base[1] + (p[1] + yShift - base[1]) / zz};
}

export function mixCam(a: Cam, b: Cam, t: number): Cam {
  const o = {} as Cam;
  for (const k of Object.keys(a) as (keyof Cam)[]) o[k] = lerp(a[k], b[k], t);
  return o;
}

/** Named moves (playbook M4: a move is motivated, starts on a sentence boundary and travels toward
 *  what the voice names). Given the shot's framed camera `c`, returns the camera at the start and at
 *  the end of the move. Push and pull are dollies, so the layers separate as the camera travels. */
export function moveEnds(move: string, c: Cam): [Cam, Cam] {
  const m = move.toLowerCase();
  const d = (o: Partial<Cam>): Cam => ({...c, ...o});
  if (/push|dolly in|creep/.test(m)) return [d({dolly: c.dolly - 0.12, zoom: c.zoom * 0.88}), c];
  if (/pull|dolly out|reveal/.test(m)) return [d({dolly: c.dolly + 0.1, zoom: c.zoom * 1.22}), c];
  if (/truck|track|slide/.test(m)) return [d({cx: c.cx - 160 / c.zoom}), c];
  if (/crane up|pedestal up|boom up|rise/.test(m)) return [d({cy: c.cy + 240 / c.zoom}), c];
  if (/crane down|pedestal down|boom down|descend/.test(m)) return [d({cy: c.cy - 240 / c.zoom}), c];
  if (/pan/.test(m)) return [d({panX: 220}), c];
  if (/tilt up/.test(m)) return [d({panY: -260}), c];
  if (/tilt/.test(m)) return [d({panY: 260}), c];
  if (/arc|orbit/.test(m)) return [d({cx: c.cx + 120 / c.zoom, roll: -1.2, dolly: c.dolly - 0.05}), c];
  if (/rack/.test(m)) return [d({focus: c.focus - 0.45, aperture: 1.0}), d({focus: c.focus, aperture: 1.0})];
  // a held frame still breathes: a slow drift is not a move and earns nothing (M5)
  return [d({cx: c.cx - 8, dolly: c.dolly - 0.01}), c];
}

/** progress of a camera move at frame f of a shot: starts at the shot's first frame (its sentence
 *  boundary) and lands on the shot's peak, or runs the whole shot for a slow move */
export function moveProgress(f: number, from: number, dur: number, peak: number, move: string): number {
  const slow = /slow|creep|drift|hold/.test(move.toLowerCase());
  const end = slow ? from + dur : Math.max(from + 10, Math.min(from + dur, peak + 4));
  return EASE.standard(clamp01((f - from) / Math.max(1, end - from)));
}

// ------------------------------------------------------------------ cuts

/** A cut on action moves the cut to the frame where the outgoing action moves fastest, inside a
 *  window of plus or minus 4 frames around the planned cut, so the motion carries across it. */
export function snapCutOnAction(plannedCut: number, gesturePeaks: number[]): number {
  let best = plannedCut, bestD = 5;
  for (const p of gesturePeaks) {
    // the strike's fastest frame is about two frames before its peak
    const fast = p - 2;
    const d = Math.abs(fast - plannedCut);
    if (d < bestD) { best = fast; bestD = d; }
  }
  return best;
}

/** whip pan envelope across a cut at frame `cut`: offset in px and blur in px for frame f */
export function whip(f: number, cut: number, dir = 1, half = 4): {dx: number; blur: number} {
  const t = (f - cut) / half;
  if (t < -1 || t > 1) return {dx: 0, blur: 0};
  const speed = 1 - Math.abs(t);
  const dx = t < 0 ? -dir * EASE.accel(t + 1) * 420 : dir * (1 - EASE.decel(t)) * 420;
  return {dx, blur: Math.round(speed * 46)};
}

// ------------------------------------------------------------------ captions (playbook 6.8)

/** Chunk the aligned words into caption cards: at most `maxChars` per card, a card never breaks a
 *  number from its unit or ends on a word pointing forward, and each card shows on its first word's
 *  frame (T1) and holds to the next card. */
export function captionCards(lines: LineTiming[], maxChars = 34): {t: number; d: number; text: string}[] {
  const tail = new Set(['a', 'an', 'the', 'of', 'to', 'in', 'on', 'and', 'or', 'with', 'for', 'one', 'nine', 'by', 'under', 'is', 'from']);
  const cards: {t: number; d: number; text: string}[] = [];
  for (const l of lines) {
    let cur: WordTime[] = [];
    const flush = () => {
      if (!cur.length) return;
      cards.push({t: cur[0].s, d: cur[cur.length - 1].e - cur[0].s, text: cur.map((w) => w.w).join(' ')});
      cur = [];
    };
    for (let i = 0; i < l.words.length; i++) {
      const w = l.words[i];
      const len = cur.map((x) => x.w).join(' ').length;
      if (cur.length && len + 1 + w.w.length > maxChars) {
        // pull a dangling tail word onto the next card
        const carry: WordTime[] = [];
        while (cur.length > 1 && tail.has(bareWord(cur[cur.length - 1].w))) carry.unshift(cur.pop()!);
        flush();
        cur = carry;
      }
      cur.push(w);
      if (/[.?!]$/.test(w.w)) flush();
    }
    flush();
  }
  for (let i = 0; i < cards.length - 1; i++) {
    const pause = cards[i + 1].t - (cards[i].t + cards[i].d);
    if (pause < 0.6) cards[i].d = cards[i + 1].t - cards[i].t;
  }
  return cards;
}

// ------------------------------------------------------------------ the no-slideshow guard

/** every frame something in a scene acts: a gesture's peak or the start of a prop act */
export function scenePeaks(scene: SceneSpec, extra: SceneEvent[], timing: {lines: LineTiming[]}, fps = FPS): {frame: number; who: string; what: string}[] {
  const out: {frame: number; who: string; what: string}[] = [];
  for (const e of [...(scene.events || []), ...extra]) {
    const a = e as ActorEvent;
    if (a.actor !== undefined) out.push({frame: resolveAt(a.at, timing, fps), who: a.actor, what: a.gesture});
    else { const p = e as PropEvent; out.push({frame: resolveAt(p.at, timing, fps), who: p.prop, what: p.act}); }
  }
  return out.sort((x, y) => x.frame - y.frame);
}

/** acts that run across a span (they start once and keep going), so a cut is never snapped to them */
const SPAN_ACTS = /cascade|highlight|ripple|dim|count|draw|run/;

/** The cut frames: each shot's planned start, except a "cut on action", which moves to the fastest
 *  frame of the nearest gesture or impact within 4 frames, never closer than 6 frames to either
 *  neighbouring cut. */
export function cutFrames(nf: NFilm, peaks: Record<string, {frame: number; what: string}[]>): number[] {
  const cuts = nf.shots.map((s) => s.from);
  for (let i = 1; i < nf.shots.length; i++) {
    const s = nf.shots[i];
    if (!/on action/.test(s.transition)) continue;
    const pk = [...(peaks[s.scene] || []), ...(peaks[nf.shots[i - 1].scene] || [])].filter((p) => !SPAN_ACTS.test(p.what)).map((p) => p.frame);
    cuts[i] = clamp(snapCutOnAction(s.from, pk), cuts[i - 1] + 6, s.from + s.dur - 6);
  }
  return cuts;
}

/** A shot with nothing acting inside its own frames would be a camera moving over a still picture,
 *  which is a slideshow. One problem per such shot; PlanFilm refuses to render any. */
export function idleShots(nf: NFilm, peaks: Record<string, {frame: number}[]>, cuts: number[]): string[] {
  const out: string[] = [];
  nf.shots.forEach((s, i) => {
    const a = cuts[i], b = i + 1 < cuts.length ? cuts[i + 1] : nf.totalFrames;
    if (!(peaks[s.scene] || []).some((p) => p.frame >= a && p.frame < b)) {
      out.push(`shot ${s.shot_id} (frames ${a} to ${b}) has nothing acting inside it. Key a gesture or a prop act to a word it covers; a camera moving over a still picture is a slideshow.`);
    }
  });
  return out;
}
