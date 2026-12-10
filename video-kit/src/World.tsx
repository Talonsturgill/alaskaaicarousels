// =============================================================================
// World: one staged scene, seen through one camera from one coverage angle.
//
// A scene is staged once, in world px on the front wall's terms: a set built in depth layers, props
// at their depths, actors on the actor plane (depth 1), and events keyed to spoken words. Every
// shot of that scene is a camera on the same staging at the same film time, so a wide, a medium, a
// close, an insert and a reverse of one line show the same gesture on the same word. That is what
// makes coverage instead of a slideshow: the picture is never a plate that moves, it is the world.
//
//   front     the room as staged
//   reverse   the camera turned round on the same staging: the opposite wall, the actor plane
//             mirrored (so people face the other way and the key light falls on their other side),
//             paper seen from the back
//   overhead  the desk top from above, props laid flat where the scene puts them, a hand entering
//             from the frame edge to whatever the actor's gesture aims at
//   low/high  the camera below or above eye line (depth layers shift by their depth)
// =============================================================================

import React from 'react';
import castData from './cast.json';
import {Puppet} from './Puppet';
import {PROPS} from './props/props';
import type {PAct, PropCtx} from './props/props';
import {SETS} from './sets/sets';
import type {SetLayer} from './sets/sets';
import {actorGestures, actorState, bodyAnchor, resolveSkeleton} from './rig';
import type {CastData, RGesture, Skeleton, ActorState} from './rig';
import {
  CAM0, EASE, H, W, blurFor, clamp01, gestureWeights, layerXform, resolveAt, toScreen,
} from './core';
import type {ActorEvent, ActorSpec, Cam, FilmData, PropEvent, PropSpec, SceneEvent, SceneSpec} from './core';

export const CAST = castData as unknown as CastData;
export const BASE: [number, number] = [W / 2, H / 2];

// ------------------------------------------------------------------ a scene, resolved once per film

export interface RScene {
  id: string; spec: SceneSpec;
  acts: Record<string, PAct[]>;
  gestures: Record<string, RGesture[]>;
  skeletons: Record<string, Skeleton>;
  /** every frame something in the scene peaks: a gesture or the start of a prop act */
  peaks: {frame: number; who: string; what: string}[];
}

const isActor = (e: SceneEvent): e is ActorEvent => (e as ActorEvent).actor !== undefined;

export function resolveScene(id: string, spec: SceneSpec, extra: SceneEvent[], film: FilmData): RScene {
  const events = [...(spec.events || []), ...extra];
  const acts: Record<string, PAct[]> = {};
  const peaks: RScene['peaks'] = [];
  const aev: (ActorEvent & {peak: number})[] = [];
  for (const e of events) {
    if (isActor(e)) {
      const peak = resolveAt(e.at, film.timing);
      aev.push({...e, peak});
      peaks.push({frame: peak, who: e.actor, what: e.gesture});
    } else {
      const pe = e as PropEvent;
      const at = resolveAt(pe.at, film.timing);
      const until = pe.until ? resolveAt(pe.until, film.timing) : at + 12;
      (acts[pe.prop] = acts[pe.prop] || []).push({act: pe.act, at, until: Math.max(at + 1, until), args: pe.args || {}});
      peaks.push({frame: at, who: pe.prop, what: pe.act});
    }
  }
  const gestures: Record<string, RGesture[]> = {};
  const skeletons: Record<string, Skeleton> = {};
  for (const a of spec.actors || []) {
    const c = CAST.cast[a.cast];
    if (!c) throw new Error(`video-kit: scene ${id} casts "${a.cast}", who is not in cast.json`);
    skeletons[a.id] = resolveSkeleton(CAST, c.skeleton);
    gestures[a.id] = actorGestures(a.id, aev, a.x);
  }
  for (const p of spec.props || []) if (!PROPS[p.type]) throw new Error(`video-kit: scene ${id} has a prop of type "${p.type}", which the kit does not have`);
  return {id, spec, acts, gestures, skeletons, peaks: peaks.sort((a, b) => a.frame - b.frame)};
}

// ------------------------------------------------------------------ positions in the world

export const propCtx = (sc: RScene, p: PropSpec, f: number, angle: string): PropCtx => ({f, acts: sc.acts[p.id] || [], angle, uid: `${sc.id}_${p.id}`});

/** a named point of a prop in world px (front staging) */
export function propPoint(sc: RScene, p: PropSpec, anchor: string, f: number): [number, number] | null {
  const T = PROPS[p.type];
  const a = T.anchor(p, anchor || 'center', propCtx(sc, p, f, 'front'));
  if (!a) return null;
  const s = p.scale ?? 1;
  return [p.x + a[0] * s, p.y + a[1] * s];
}

export function actorAt(sc: RScene, a: ActorSpec, f: number, film: FilmData, depth = 0): ActorState {
  return actorState(a, f, {
    skeleton: sc.skeletons[a.id], film, gestures: sc.gestures[a.id],
    target: (name, frame) => (depth > 2 ? null : target(sc, name, frame, film, depth + 1)),
  });
}

/** "prop:<id>[.<anchor>]", "actor:<id>[.<anchor>]" to a world point at frame f */
export function target(sc: RScene, name: string, f: number, film: FilmData, depth = 0): [number, number] | null {
  const m = /^(prop|actor):([^.]+)(?:\.(.+))?$/.exec(name);
  if (!m) return null;
  if (m[1] === 'prop') {
    const p = sc.spec.props.find((x) => x.id === m[2]);
    return p ? propPoint(sc, p, m[3] || 'center', f) : null;
  }
  const a = sc.spec.actors.find((x) => x.id === m[2]);
  if (!a) return null;
  return bodyAnchor(actorAt(sc, a, f, film, depth), sc.skeletons[a.id], m[3] || 'medium');
}

export function depthOf(sc: RScene, name: string): number {
  const m = /^(prop|actor):([^.]+)/.exec(name);
  if (m && m[1] === 'prop') return sc.spec.props.find((x) => x.id === m[2])?.z ?? 1;
  return 1;
}

/** the reverse angle mirrors the actor plane about the frame's centre line */
export const mirrorX = (p: [number, number]): [number, number] => [W - p[0], p[1]];

// ------------------------------------------------------------------ drawing

interface Item { z: number; order: number; node: React.ReactNode; clip?: {z: number; d: string}; front?: boolean }

const OverheadArm: React.FC<{from: [number, number]; to: [number, number]; look: Record<string, any>; w: number}> = ({from, to, look, w}) => {
  const tip: [number, number] = [from[0] + (to[0] - from[0]) * w, from[1] + (to[1] - from[1]) * w];
  const ang = Math.atan2(tip[0] - from[0], -(tip[1] - from[1])) * 180 / Math.PI;
  const len = Math.hypot(tip[0] - from[0], tip[1] - from[1]);
  return (
    <g transform={`translate(${from[0]},${from[1]}) rotate(${ang})`}>
      <ellipse cx={14} cy={-len / 2 + 30} rx={44} ry={len / 2 + 40} fill="#000" opacity={0.16} />
      <rect x={-38} y={-len + 40} width={76} height={len + 80} rx={36} fill={look.coat} stroke="#101423" strokeWidth={6} />
      <rect x={-34} y={-len + 26} width={68} height={26} rx={8} fill={look.shirt} stroke="#101423" strokeWidth={5} />
      {/* a flat hand, fingers together, thumb out to the side. The old single raised finger in the
          middle of the fist read as a rude gesture at phone size in every overhead reach (room notes,
          December 10th, 2026). */}
      <path d={`M-40,${-len - 6} C-52,${-len - 22} -54,${-len - 46} -42,${-len - 52} C-34,${-len - 56} -26,${-len - 44} -20,${-len - 30} Z`}
            fill={look.skin} stroke="#101423" strokeWidth={5} strokeLinejoin="round" />
      <path d={`M-26,${-len + 30} C-30,${-len - 10} -30,${-len - 60} -26,${-len - 82} C-20,${-len - 102} 20,${-len - 102} 26,${-len - 82} C30,${-len - 60} 30,${-len - 10} 26,${-len + 30} Z`}
            fill={look.skin} stroke="#101423" strokeWidth={5} strokeLinejoin="round" />
      <path d={`M-9,${-len - 64} v-26 M4,${-len - 64} v-28 M16,${-len - 64} v-24`} stroke="#101423" strokeWidth={3} opacity={0.45} strokeLinecap="round" />
    </g>
  );
};

/** the World as seen by `cam` from `angle` at frame f, as stacked full-frame SVG layers so each
 *  depth can take its own focus blur */
export const World: React.FC<{sc: RScene; f: number; cam: Cam; angle: string; film: FilmData}> = ({sc, f, cam, angle, film}) => {
  const spec = sc.spec;
  const setFn = SETS[spec.set];
  if (!setFn) throw new Error(`video-kit: no set "${spec.set}"`);
  const viewAngle = angle === 'overhead' ? 'overhead' : angle === 'reverse' ? 'reverse' : 'front';
  const layers: SetLayer[] = setFn({f, angle: viewAngle, args: spec.set_args || {}, uid: sc.id});
  const items: Item[] = layers.map((l, i) => ({z: l.z, order: i * 10, node: l.node, clip: l.clip, front: l.front}));
  const mirror = viewAngle === 'reverse';
  const mir = (node: React.ReactNode) => (mirror ? <g transform={`translate(${W},0) scale(-1,1)`}>{node}</g> : node);
  if (viewAngle === 'overhead') {
    for (const p of spec.props) {
      const ov = p.args?.overhead as {x: number; y: number; rot?: number; s?: number} | undefined;
      if (!ov) continue;
      const T = PROPS[p.type];
      items.push({z: 1, order: 500, node: (
        <g transform={`translate(${ov.x},${ov.y}) rotate(${ov.rot ?? 0}) scale(${ov.s ?? 1})`}>
          <T.draw p={p} c={propCtx(sc, p, f, 'front')} />
        </g>)});
    }
    // the reaching hand: whichever actor's current gesture aims at a prop on the desk
    for (const a of spec.actors) {
      const look = CAST.cast[a.cast].look as Record<string, any>;
      let best: {w: number; to: [number, number]} | null = null;
      for (const g of sc.gestures[a.id] || []) {
        if (!g.target?.startsWith('prop:')) continue;
        const pid = g.target.slice(5).split('.')[0];
        const p = spec.props.find((x) => x.id === pid);
        const ov = p?.args?.overhead as {x: number; y: number; s?: number} | undefined;
        if (!p || !ov) continue;
        const [, w] = gestureWeights(f - g.peak, g.hold, 2);
        if (w <= 0.01) continue;
        const loc = PROPS[p.type].anchor(p, g.target.split('.').slice(1).join('.') || 'center', propCtx(sc, p, f, 'front')) || [0, 0];
        const s = ov.s ?? 1;
        const to: [number, number] = [ov.x + loc[0] * s, ov.y + loc[1] * s];
        if (!best || w > best.w) best = {w: Math.min(1.04, w), to};
      }
      if (best) items.push({z: 1.15, order: 900, node: <OverheadArm from={[best.to[0] - 260, H + 260]} to={best.to} look={look} w={best.w} />});
    }
  } else {
    for (const p of spec.props) {
      const T = PROPS[p.type];
      const s = p.scale ?? 1;
      const [sw] = T.size(p);
      const unmirror = mirror ? `translate(${(p.type === 'notice' || p.type === 'map') ? sw : 0},0) scale(-1,1)` : '';
      items.push({z: p.z ?? 1, order: 400, node: mir(
        <g transform={`translate(${p.x},${p.y}) scale(${s}) ${unmirror}`}>
          <T.draw p={p} c={propCtx(sc, p, f, viewAngle)} />
        </g>)});
    }
    for (const a of spec.actors) {
      const st = actorAt(sc, a, f, film);
      if (!st.visible) continue;
      const look = CAST.cast[a.cast].look as Record<string, any>;
      items.push({z: 1, order: 600, node: mir(<Puppet st={st} sk={sc.skeletons[a.id]} look={look} uid={`${sc.id}_${a.id}`} emotion={a.emotion} />)});
    }
  }
  items.sort((a, b) => a.z - b.z || a.order - b.order);
  // group consecutive items of one depth into one SVG layer
  const groups: Item[][] = [];
  for (const it of items) {
    const g = groups[groups.length - 1];
    if (g && g[0].z === it.z && !it.clip && !g[0].clip) g.push(it); else groups.push([it]);
  }
  return (
    <>
      {groups.map((g, i) => {
        const z = g[0].z;
        const L = layerXform(cam, z, BASE);
        const blur = blurFor(cam, z);
        const tf = `translate(${L.tx},${L.ty}) scale(${L.s})`;
        const roll = cam.roll ? `rotate(${cam.roll} ${W / 2} ${H / 2})` : '';
        const clip = g[0].clip;
        const cid = `clip_${sc.id}_${i}`;
        let clipTf = '';
        if (clip) { const C = layerXform(cam, clip.z, BASE); clipTf = `translate(${C.tx},${C.ty}) scale(${C.s})`; }
        return (
          <svg key={i} width={W} height={H} viewBox={`0 0 ${W} ${H}`}
               style={{position: 'absolute', inset: 0, filter: blur > 0.3 ? `blur(${blur.toFixed(1)}px)` : undefined}}>
            {clip && <defs><clipPath id={cid} clipPathUnits="userSpaceOnUse"><path d={clip.d} transform={clipTf} /></clipPath></defs>}
            <g transform={roll}>
              <g clipPath={clip ? `url(#${cid})` : undefined}>
                <g transform={tf}>{g.map((it, k) => <React.Fragment key={k}>{it.node}</React.Fragment>)}</g>
              </g>
            </g>
          </svg>
        );
      })}
    </>
  );
};

/** where a world point lands on screen for this camera and angle (for match cuts and checks) */
export function screenOf(p: [number, number], z: number, cam: Cam, angle: string): [number, number] {
  const q = angle === 'reverse' ? mirrorX(p) : p;
  return toScreen(cam, z, BASE, q);
}

export {CAM0, EASE, clamp01};
