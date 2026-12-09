// =============================================================================
// video-kit rig: what each cast member's body is doing at a frame.
//
// Pure (no React), so the self-test runs it in node. Puppet.tsx only draws what this returns.
// An actor's state is its rest pose, plus idle life (breath, blinks, saccades, weight shifts), plus
// every gesture the scene keys to a word, plus the mouth shape the voice is making on that frame.
// =============================================================================

import {
  GESTURES, armIK, clamp, gestureWeights, idle, loudAt, restRig, seedOf, visemeAt, FPS, GESTURE_TIMING, EASE, clamp01,
} from './core';
import type {ActorEvent, ActorSpec, ArmCh, FilmData, Flat, GestureName, HandShape, RigCh, Viseme} from './core';

export interface Part { parent: string | null; pivot: [number, number]; len?: number; w?: number; z: number }
export interface Skeleton { height: number; parts: Record<string, Part> }
export interface CastData {
  required_parts: string[];
  skeletons: Record<string, {extends?: string; height: number; parts?: Record<string, Part>; scale_parts?: Record<string, number>}>;
  cast: Record<string, {skeleton: string; look: Record<string, unknown>; card: {role: string; personality: string[]; poses: Record<string, string>; banned: string[]}}>;
}

/** A skeleton with its `extends` and `scale_parts` applied: a scaled part's length grows and so does
 *  the pivot of every child hung off its far end. */
export function resolveSkeleton(data: CastData, name: string): Skeleton {
  const sk = data.skeletons[name];
  if (!sk) throw new Error(`video-kit: no skeleton "${name}"`);
  if (!sk.extends) return {height: sk.height, parts: JSON.parse(JSON.stringify(sk.parts || {}))};
  const base = resolveSkeleton(data, sk.extends);
  const parts = {...base.parts, ...(sk.parts || {})};
  for (const [id, k] of Object.entries(sk.scale_parts || {})) {
    const p = parts[id];
    if (!p) continue;
    const oldLen = p.len || 0;
    parts[id] = {...p, len: oldLen * k};
    for (const [cid, c] of Object.entries(parts)) {
      if (c.parent === id && c.pivot[1] === oldLen) parts[cid] = {...c, pivot: [c.pivot[0], oldLen * k]};
    }
  }
  // the torso is drawn up from the pelvis (negative y), so its children scale toward -y
  if (sk.scale_parts?.torso) {
    const k = sk.scale_parts.torso;
    for (const [cid, c] of Object.entries(parts)) if (c.parent === 'torso') parts[cid] = {...c, pivot: [c.pivot[0], c.pivot[1] * k]};
  }
  // legs that grow lift the pelvis
  const legK = (sk.scale_parts?.thigh_n || 1);
  parts.pelvis = {...parts.pelvis, pivot: [0, base.parts.pelvis.pivot[1] * legK]};
  return {height: sk.height, parts};
}

/** Everything wrong with the cast table: a missing part, a parent that does not exist, a cycle, a
 *  cast member on an unknown skeleton or without a full character card. Empty means complete. */
export function castProblems(data: CastData): string[] {
  const out: string[] = [];
  for (const name of Object.keys(data.skeletons)) {
    let sk: Skeleton;
    try { sk = resolveSkeleton(data, name); } catch (e) { out.push(String(e)); continue; }
    for (const req of data.required_parts) if (!sk.parts[req]) out.push(`skeleton ${name} has no part ${req}`);
    for (const [id, p] of Object.entries(sk.parts)) {
      if (p.parent !== null && !sk.parts[p.parent]) out.push(`skeleton ${name} part ${id} hangs off missing ${p.parent}`);
      const seen = new Set<string>();
      let cur: string | null = id;
      while (cur) {
        if (seen.has(cur)) { out.push(`skeleton ${name} part ${id} is in a cycle`); break; }
        seen.add(cur);
        cur = sk.parts[cur]?.parent ?? null;
      }
      if (!Array.isArray(p.pivot) || p.pivot.length !== 2 || p.pivot.some((v) => typeof v !== 'number' || !isFinite(v))) out.push(`skeleton ${name} part ${id} has no numeric pivot`);
    }
  }
  const lookKeys = ['skin', 'hair', 'hair_style', 'eyes', 'coat', 'coat_style', 'shirt', 'trim', 'pants', 'shoes', 'headgear'];
  for (const [id, c] of Object.entries(data.cast)) {
    if (!data.skeletons[c.skeleton]) out.push(`cast ${id} uses unknown skeleton ${c.skeleton}`);
    for (const k of lookKeys) if (c.look?.[k] === undefined) out.push(`cast ${id} look has no ${k}`);
    if (!c.card?.role) out.push(`cast ${id} card has no role`);
    if (!c.card?.personality || c.card.personality.length !== 3) out.push(`cast ${id} card needs three personality words`);
    if (!c.card?.poses || !Object.keys(c.card.poses).length) out.push(`cast ${id} card names no pose meanings`);
    if (!c.card?.banned || !c.card.banned.length) out.push(`cast ${id} card names no banned uses`);
    for (const g of Object.keys(c.card?.poses || {})) if (!(g in GESTURES)) out.push(`cast ${id} card names pose ${g}, which is not a gesture`);
  }
  return out;
}

// ------------------------------------------------------------------ resolved events

export interface RGesture { gesture: GestureName; peak: number; hold: number; target?: string; side: 'near' | 'far'; to_x?: number; from_x?: number }

/** An actor's gestures in film frames. A gesture holds until the next one of the same actor
 *  begins its anticipation (C4: a pose holds until the voice gives new information), or for
 *  hold_s when the plan says so. */
export function actorGestures(actorId: string, events: (ActorEvent & {peak: number})[], startX: number): RGesture[] {
  const mine = events.filter((e) => e.actor === actorId).sort((a, b) => a.peak - b.peak);
  const lead = GESTURE_TIMING.antic + GESTURE_TIMING.strike;
  let x = startX;
  return mine.map((e, i) => {
    const next = mine[i + 1];
    const until = next ? next.peak - lead - 2 - e.peak : 9999;
    const hold = e.hold_s !== undefined ? Math.min(until, Math.round(e.hold_s * FPS)) : until;
    const g: RGesture = {gesture: e.gesture, peak: e.peak, hold: Math.max(4, hold), target: e.target, side: e.side || 'near'};
    if (e.gesture === 'walk') { g.from_x = x; g.to_x = e.to_x ?? x; x = g.to_x; }
    return g;
  });
}

export const WALK_SPEED = 170; // world px a second at scale 1, a brisk walk (Williams: 12s at 24 fps)
const STRIDE = 92;             // world px per step

/** where a walking actor is: it sets off so that it arrives on the gesture's peak */
export function walkX(g: RGesture, frame: number, scale: number): {x: number; phase: number; moving: number} {
  const from = g.from_x ?? 0, to = g.to_x ?? from;
  const dist = Math.abs(to - from);
  const durF = Math.max(12, Math.round(dist / (WALK_SPEED * scale) * FPS));
  const u = clamp01((frame - (g.peak - durF)) / durF);
  const e = EASE.standard(u);
  const x = from + (to - from) * e;
  return {x, phase: (Math.abs(x - from) / (STRIDE * scale)) * Math.PI, moving: u > 0 && u < 1 ? 1 : 0};
}

// ------------------------------------------------------------------ the actor at a frame

export interface ActorCtx {
  skeleton: Skeleton;
  film: FilmData;
  /** world position of a named target at this frame, or null */
  target: (name: string, frame: number) => [number, number] | null;
  gestures: RGesture[];
}
export interface ActorState { ch: RigCh; viseme: Viseme; speaking: boolean; facing: 1 | -1; scale: number; visible: boolean }

const DELAY: Partial<Record<keyof Flat, number>> = {
  nSh: 0, nEl: 2, nWr: 4, nLift: 0, fSh: 1, fEl: 3, fWr: 5, fLift: 1,
  lean: -1, bob: -1, squash: -2, headTilt: 1, headTurn: 0, headNod: 1, brow: 0, wide: -1, eyeX: -3, eyeY: -3,
};

function flatten(c: RigCh): Flat {
  return {lean: c.lean, bob: c.bob, squash: c.squash, headTilt: c.headTilt, headTurn: c.headTurn, headNod: c.headNod,
    brow: c.brow, wide: c.wide, eyeX: c.eyeX, eyeY: c.eyeY,
    nSh: c.near.sh, nEl: c.near.el, nWr: c.near.wr, nLift: c.near.lift, fSh: c.far.sh, fEl: c.far.el, fWr: c.far.wr, fLift: c.far.lift};
}

export function actorState(a: ActorSpec, frame: number, ctx: ActorCtx): ActorState {
  const scale = a.scale ?? 1;
  const facing = (a.facing ?? 1) as 1 | -1;
  const seed = seedOf(a.id);
  const sk = ctx.skeleton;
  const visible = (a.from_s === undefined || frame >= Math.round(a.from_s * FPS)) && (a.to_s === undefined || frame < Math.round(a.to_s * FPS));
  let x = a.x;
  let walkPhase = 0, walking = 0;
  for (const g of ctx.gestures) {
    if (g.gesture !== 'walk') continue;
    const wx = walkX(g, frame, scale);
    if (frame >= g.peak - 400) { x = wx.x; if (wx.moving) { walkPhase = wx.phase; walking = 1; } }
  }
  const y = a.y ?? 0;
  const ch = restRig(x, y);
  const emo = a.emotion || 'neutral';
  ch.brow = emo === 'worried' ? -0.4 : emo === 'smug' ? 0.2 : 0;

  // idle life
  const id = idle(frame, seed);
  ch.breath = id.breath;
  ch.lid = id.blink;
  ch.lean = id.weight * 1.1;
  ch.x += id.weight * 2.2 * scale;
  ch.headTilt = id.weight * -1.4;
  // arms breathe off the ribcage and drift a degree or two on their own clocks
  const t = frame / FPS;
  ch.near.sh += 2.2 * Math.sin(t * 2 * Math.PI / 4.1 + seed) + 1.2 * id.breath;
  ch.far.sh -= 1.8 * Math.sin(t * 2 * Math.PI / 3.3 + seed * 1.7) + 1.0 * id.breath;
  ch.near.el += 2.0 * Math.sin(t * 2 * Math.PI / 2.3 + seed * 2.1);

  // where the eyes and head rest
  const headWorld = (): [number, number] => [x + facing * 6 * scale, y - (sk.height - 70) * scale];
  const lookAt = (name: string | undefined, wgt: number) => {
    if (!name || wgt <= 0) return;
    let dx: number, dy: number;
    if (name === 'camera') { dx = -facing * 120; dy = 0; } else {
      const p = ctx.target(name, frame);
      if (!p) return;
      const h = headWorld();
      dx = (p[0] - h[0]) * facing; dy = p[1] - h[1];
    }
    const L = Math.max(80, Math.hypot(dx, dy));
    ch.eyeX += wgt * clamp(dx / L * 1.1, -1, 1);
    ch.eyeY += wgt * clamp(dy / L * 1.0, -1, 1);
    ch.headTurn += wgt * clamp(dx / 900, -0.5, 0.35);
    ch.headNod += wgt * clamp(dy / 40, -7, 9);
  };
  lookAt(a.look_at, 1);
  ch.eyeX = clamp(ch.eyeX + id.eyeX, -1, 1);
  ch.eyeY = clamp(ch.eyeY + id.eyeY, -1, 1);

  // gestures, layered in peak order
  let handN: HandShape = 'relaxed', handF: HandShape = 'relaxed';
  for (const g of ctx.gestures) {
    const d = frame - g.peak;
    if (d < -(GESTURE_TIMING.antic + GESTURE_TIMING.strike + 6)) continue;
    const def = GESTURES[g.gesture];
    const v0 = flatten(ch);
    const peak: Partial<Flat> = {...def.peak};
    const antic: Partial<Flat> = {...def.antic};
    const tgt = g.target ? ctx.target(g.target, frame) : null;
    // aim the arm at the target: a point is a straight arm along the line to it, a reach or a tap
    // puts the hand on it (two-bone IK on the part lengths)
    if (tgt && (g.gesture === 'point' || g.gesture === 'reach' || g.gesture === 'tap' || g.gesture === 'present')) {
      const sh = sk.parts.upper_arm_n.pivot;
      const pel = sk.parts.pelvis.pivot;
      const sx = x + facing * sh[0] * scale, sy = y + (pel[1] + sh[1]) * scale;
      const lx = (tgt[0] - sx) * facing / scale, ly = (tgt[1] - sy) / scale;
      const up = sk.parts.upper_arm_n.len || 84, fore = (sk.parts.fore_arm_n.len || 74) + 18;
      if (g.gesture === 'point' || g.gesture === 'present') {
        const ang = Math.atan2(lx, ly) * 180 / Math.PI;
        peak.nSh = clamp(ang - 5, -40, 178);
        peak.nEl = g.gesture === 'present' ? 26 : 9;
      } else {
        const ik = armIK(lx, ly, up, fore, -1);
        peak.nSh = clamp(ik.sh, -40, 178);
        peak.nEl = ik.el;
      }
      peak.lean = (peak.lean ?? 0) + clamp(lx / 60, -3, 5);
    }
    const keys = new Set<keyof Flat>([...Object.keys(antic), ...Object.keys(peak)] as (keyof Flat)[]);
    const nearOnly = def.side !== 'both' && g.side === 'far';
    for (const k0 of keys) {
      // a far-side gesture drives the far arm with the near arm's numbers
      let k = k0;
      if (nearOnly && k0[0] === 'n') k = ('f' + k0.slice(1)) as keyof Flat;
      const [wa, wp] = gestureWeights(d, g.hold, DELAY[k] ?? 0);
      if (!wa && !wp) continue;
      const base = v0[k];
      const av = antic[k0] !== undefined ? antic[k0]! : base;
      const pv = peak[k0] !== undefined ? peak[k0]! : base;
      setFlat(ch, k, base + wa * (av - base) + wp * (pv - base));
    }
    const [, wHand] = gestureWeights(d, g.hold, 3);
    if (def.hand && wHand > 0.35) {
      if (def.side === 'both') { handN = def.hand; handF = def.hand; }
      else if (nearOnly) handF = def.hand; else handN = def.hand;
    }
    if (def.pulse && d > 0 && d < g.hold) {
      const cyc = d / def.pulse.period;
      if (cyc < def.pulse.count) setFlat(ch, def.pulse.channel, flatten(ch)[def.pulse.channel] + def.pulse.amp * Math.sin(cyc * 2 * Math.PI) * (1 - cyc / (def.pulse.count + 1)));
    }
    // eyes go to the target first, the head follows (DELAY above)
    if (tgt || g.target === 'camera') {
      const [, w] = gestureWeights(d, g.hold, -3);
      lookAt(g.target, clamp01(w));
    }
  }
  ch.near.hand = handN; ch.far.hand = handF;

  // walking: legs scissor, the body rises on the passing position and the arms counter-swing
  if (walking) {
    const s = Math.sin(walkPhase);
    ch.legN = 24 * s; ch.legF = -24 * s;
    ch.kneeN = 34 * Math.max(0, -Math.sin(walkPhase + 0.6)); ch.kneeF = 34 * Math.max(0, Math.sin(walkPhase + 0.6));
    ch.bob += -7 * Math.abs(Math.cos(walkPhase));
    ch.near.sh -= 15 * s; ch.far.sh += 15 * s;
    ch.lean += 3;
  }

  // the voice: mouth shape, and small head life on the loud syllables
  const speaking = !!a.speaks;
  let vis: Viseme = 'X';
  if (speaking) {
    vis = visemeAt(ctx.film.visemes, frame);
    const ld = loudAt(ctx.film.loudness, frame);
    ch.headNod += 2.2 * ld;
    ch.brow += 0.25 * ld;
  }
  ch.lid = clamp01(Math.max(ch.lid, 0) * (1 - ch.wide * 0.6));
  return {ch, viseme: vis, speaking, facing, scale, visible};
}

function setFlat(c: RigCh, k: keyof Flat, v: number) {
  switch (k) {
    case 'nSh': c.near.sh = v; break; case 'nEl': c.near.el = v; break; case 'nWr': c.near.wr = v; break; case 'nLift': c.near.lift = v; break;
    case 'fSh': c.far.sh = v; break; case 'fEl': c.far.el = v; break; case 'fWr': c.far.wr = v; break; case 'fLift': c.far.lift = v; break;
    default: (c as unknown as Record<string, number>)[k] = v;
  }
}

/** world position of a body anchor ("head", "hand", "chest", "feet") for camera framing and eyelines */
export function bodyAnchor(st: ActorState, sk: Skeleton, name: string): [number, number] {
  const {ch, facing, scale} = st;
  const pel = sk.parts.pelvis.pivot[1];
  const torsoTop = pel - (sk.parts.torso.len || 192);
  if (name === 'head' || name === 'face') return [ch.x + facing * 6 * scale, ch.y + (torsoTop - 80) * scale];
  if (name === 'chest') return [ch.x, ch.y + (pel - 110) * scale];
  if (name === 'feet') return [ch.x, ch.y];
  if (name === 'hand') {
    const sh = sk.parts.upper_arm_n.pivot;
    const up = sk.parts.upper_arm_n.len || 84, fo = sk.parts.fore_arm_n.len || 74;
    const a1 = ch.near.sh * Math.PI / 180, a2 = (ch.near.sh + ch.near.el) * Math.PI / 180;
    const lx = sh[0] + Math.sin(a1) * up + Math.sin(a2) * fo, ly = pel + sh[1] + Math.cos(a1) * up + Math.cos(a2) * fo;
    return [ch.x + facing * lx * scale, ch.y + ly * scale];
  }
  // a framing point between the face and the chest for a medium
  return [ch.x, ch.y + (torsoTop + 10) * scale];
}

export type {ArmCh};
