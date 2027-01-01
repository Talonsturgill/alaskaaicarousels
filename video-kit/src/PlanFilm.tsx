// =============================================================================
// PlanFilm: the one composition. It reads a scene plan (PLAYBOOK section 5), the kit bindings and the
// voice timing that scripts/video_kit.py prep merged into one film.json, and renders every shot.
//
// What it refuses, by throwing before a frame is drawn:
//   - a plan whose shots don't tile the film from frame 0, or whose action peaks outside its shot
//   - any binding keyed to a fraction of a shot or a frame count instead of a word or a second
//   - a shot with nothing acting inside it. Every shot must hold a gesture peak or a prop act that
//     starts inside its own frames. A shot whose only motion would be the camera crossing a still
//     picture is the slideshow the kit exists to replace, so it can't be rendered at all.
//   - an event keyed to a word the voice never says
//
// Cuts come from action: "cut on action" snaps the cut to the fastest frame of the nearest gesture
// (plus or minus 4 frames), "match cut" carries a named anchor's screen position across the cut and
// eases into the new framing, "whip" smears across the cut. A plain cut is a cut. There is no slide,
// wipe or crossfade on a timer anywhere in the kit.
// =============================================================================

import React, {useMemo} from 'react';
import {AbsoluteFill, staticFile, useCurrentFrame} from 'remotion';
import {GradeLayer} from '../lib/lighting';
import {
  CAM0, EASE, FPS, H, W, captionCards, clamp01, frameOn, mixCam, moveEnds, moveProgress, normalizePlan, resolveAt,
  shotAt, timerProblems, whip, cutFrames, idleShots,
} from './core';
import type {Cam, FilmData, NFilm, NShot, SceneEvent} from './core';
import {BASE, World, depthOf, mirrorX, resolveScene, screenOf, target} from './World';
import type {RScene} from './World';
import {CUSTOM} from './custom';

export interface Built { nf: NFilm; scenes: Record<string, RScene>; cuts: number[]; cards: {t: number; d: number; text: string}[] }

/** everything a frame needs, worked out once per film, with every refusal above */
export function buildFilm(film: FilmData): Built {
  const nf = normalizePlan(film.plan, film.kit);
  const problems = [...nf.problems, ...timerProblems(film.kit)];
  if (problems.length) throw new Error('video-kit: the plan can\'t render\n  ' + problems.join('\n  '));
  const extra: Record<string, SceneEvent[]> = {};
  for (const s of nf.shots) if (s.kit.events) (extra[s.scene] = extra[s.scene] || []).push(...s.kit.events);
  const scenes: Record<string, RScene> = {};
  for (const [id, spec] of Object.entries(film.kit.scenes || {})) scenes[id] = resolveScene(id, spec, extra[id] || [], film);
  const peaks = Object.fromEntries(Object.entries(scenes).map(([id, sc]) => [id, sc.peaks]));
  const cuts = cutFrames(nf, peaks);
  const idle = idleShots(nf, peaks, cuts);
  if (idle.length) throw new Error('video-kit: ' + idle.join('\n  '));
  const cards = film.kit.captions === false ? [] : captionCards(film.timing.lines, 20);
  return {nf, scenes, cuts, cards};
}

const shotIndex = (B: Built, f: number) => {
  let i = shotAt(B.nf, f);
  while (i + 1 < B.cuts.length && f >= B.cuts[i + 1]) i++;
  while (i > 0 && f < B.cuts[i]) i--;
  return i;
};

const defaultSubject = (s: NShot, sc: RScene): string => {
  const actor = sc.spec.actors[0];
  const prop = sc.spec.props[0];
  if (/insert|overhead/.test(s.framing) && prop) return `prop:${prop.id}.center`;
  if (actor) return `actor:${actor.id}.${/close/.test(s.framing) ? 'face' : 'medium'}`;
  return prop ? `prop:${prop.id}.center` : '';
};

/** the camera of shot i at frame f */
export function camAt(B: Built, film: FilmData, i: number, f: number, depth = 0): Cam {
  const s = B.nf.shots[i];
  const sc = B.scenes[s.scene];
  if (!sc) return CAM0;
  const keys = s.kit.camera || [];
  const k0 = keys.find((k) => !k.at) || {};
  const from = B.cuts[i];
  const frameKey = (k: typeof k0, at: number): Cam => {
    const framing = (k.framing || s.framing).toLowerCase();
    const wide = /wide/.test(framing) && !(k.subject || s.kit.subject);
    const subj = k.subject || s.kit.subject || defaultSubject(s, sc);
    let p: [number, number] = wide ? [BASE[0], BASE[1]] : (target(sc, subj, at, film) || [BASE[0], BASE[1]]);
    const z = wide ? 1 : depthOf(sc, subj);
    p = [p[0] + (k.dx || 0), p[1] + (k.dy || 0)];
    if (s.angle === 'reverse') p = mirrorX(p);
    const tight = /close|insert/.test(framing);
    const c = frameOn(p, z, framing, BASE, {
      zoom: k.zoom, roll: k.roll ?? 0,
      focus: k.focus ?? z, aperture: k.aperture ?? (tight ? 0.55 : /medium/.test(framing) ? 0.25 : 0),
    });
    if (/low/.test(s.angle)) c.cy += 170 / c.zoom;
    if (/high/.test(s.angle)) c.cy -= 170 / c.zoom;
    return c;
  };
  let cam = frameKey(k0, from);
  const [c0, c1] = moveEnds(s.move, cam);
  // a rack keeps the framing and moves only focus: it starts on the far depth and pulls to the subject
  cam = mixCam(c0, c1, moveProgress(f, from, s.dur, s.peak, s.move));
  // later keys arrive on their words
  let prevAt = from;
  for (const k of keys) {
    if (!k.at) continue;
    const at = resolveAt(k.at, film.timing);
    const ck = frameKey(k, at);
    const travel = Math.max(10, Math.min(30, at - prevAt));
    cam = mixCam(cam, ck, EASE.standard(clamp01((f - (at - travel)) / travel)));
    prevAt = at;
  }
  // a stamp landing in frame kicks the camera, decaying in a few frames
  for (const acts of Object.values(sc.acts)) {
    for (const a of acts) {
      if (a.act !== 'stamp') continue;
      const d = f - a.at;
      if (d >= 0 && d < 16) cam = {...cam, panY: cam.panY + 10 * Math.exp(-d / 3.2) * Math.cos(d * 1.9)};
    }
  }
  // match cut: the anchor holds its screen position across the cut, then eases into this framing
  if (s.kit.match && i > 0 && depth < 2 && f - from < 14) {
    const ps = B.nf.shots[i - 1];
    const prevCam = camAt(B, film, i - 1, from - 1, depth + 1);
    const pa = target(B.scenes[ps.scene], s.kit.match, from - 1, film);
    const pb = target(sc, s.kit.match, from, film);
    if (pa && pb) {
      const za = depthOf(B.scenes[ps.scene], s.kit.match), zb = depthOf(sc, s.kit.match);
      const was = screenOf(pa, za, prevCam, ps.angle);
      const now = screenOf(pb, zb, cam, s.angle);
      const u = 1 - EASE.decel(clamp01((f - from) / 14));
      cam = {...cam, panX: cam.panX + (was[0] - now[0]) * u, panY: cam.panY + (was[1] - now[1]) * u};
    }
  }
  return cam;
}

// ------------------------------------------------------------------ captions in the safe band (T4)

const Captions: React.FC<{cards: Built['cards']; f: number}> = ({cards, f}) => {
  const t = f / FPS;
  // never ahead of its word (T1); the newest card wins, so a card's 0.15 s tail never holds it over the next word
  const c = cards.filter((x) => t >= x.t + 0.03 && t < x.t + x.d + 0.15).pop();
  if (!c) return null;
  const fs = 64;                                    // T5: 60 to 72 px on 1080, one line of at most 20 characters (T2)
  const w = Math.min(900, c.text.length * fs * 0.6 + 64);
  const k = EASE.decel(clamp01((t - c.t - 0.03) / 0.12));
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
      <g opacity={k} transform={`translate(0,${(1 - k) * 8})`}>
        <rect x={510 - w / 2} y={1130} width={w} height={104} rx={18} fill="#0A1418" opacity={1} stroke="#F4EEE0" strokeWidth={3} />
        <text x={510} y={1204} textAnchor="middle" fontFamily="'JetBrains Mono', monospace" fontWeight={700} fontSize={fs} fill="#F4EEE0">{c.text}</text>
      </g>
    </svg>
  );
};

// T5 floor: every word on screen is 48 px or more, the tag included (20 px until 2026-12-31, when the judge
// hard-failed velocity-2 on it). JetBrains Mono advances 0.6 em, plus the letter spacing.
const TAG_PX = 48;
const Tag: React.FC<{text: string}> = ({text}) => {
  const w = text.length * (TAG_PX * 0.6 + 1.5) + 32;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
      <rect x={900 - w} y={252} width={w} height={66} rx={10} fill="#0A1418" opacity={0.78} />
      <text x={916 - w} y={302} fontFamily="'JetBrains Mono', monospace" fontWeight={700} fontSize={TAG_PX} letterSpacing={1.5} fill="#F2A93B">{text}</text>
    </svg>
  );
};

const FONTS = () => (
  <style>{`@font-face{font-family:Fraunces;src:url('${staticFile('fonts/Fraunces-Var.ttf')}') format('truetype');font-weight:100 900;font-display:block;}@font-face{font-family:'JetBrains Mono';src:url('${staticFile('fonts/JetBrainsMono-Bold.ttf')}') format('truetype');font-weight:700 800;font-display:block;}`}</style>
);

export const PlanFilm: React.FC<FilmData> = (film) => {
  const f = useCurrentFrame();
  const B = useMemo(() => buildFilm(film), [film]);
  const i = shotIndex(B, f);
  const s = B.nf.shots[i];
  const cam = camAt(B, film, i, f);
  // whip pans smear across their cut from both sides
  let wx = 0, wb = 0;
  const wh = (j: number, dir: number) => {
    if (j <= 0 || j >= B.nf.shots.length || !/whip/.test(B.nf.shots[j].transition)) return;
    const r = whip(f, B.cuts[j], dir);
    wx += r.dx; wb = Math.max(wb, r.blur);
  };
  wh(i, 1); wh(i + 1, 1);
  const Custom = s.kit.component ? CUSTOM[s.kit.component] : null;
  if (s.kit.component && !Custom) throw new Error(`video-kit: shot ${s.shot_id} names custom component "${s.kit.component}", which is not in src/kit/custom`);
  const g = film.kit.grade || {};
  return (
    <AbsoluteFill style={{background: '#101423', overflow: 'hidden'}}>
      <FONTS />
      <svg width={0} height={0} style={{position: 'absolute'}}>
        <filter id="kit_whip" x="-20%" y="0" width="140%" height="100%"><feGaussianBlur stdDeviation={`${wb} 0`} /></filter>
      </svg>
      <AbsoluteFill style={{transform: `translateX(${wx}px)`, filter: wb > 0.5 ? 'url(#kit_whip)' : undefined}}>
        {Custom ? <Custom film={film} shot={s} frame={f} cam={cam} scene={B.scenes[s.scene]} /> :
          <World sc={B.scenes[s.scene]} f={f} cam={cam} angle={s.angle} film={film} />}
      </AbsoluteFill>
      <GradeLayer f={f} warmth={g.warmth ?? 0.07} vignette={g.vignette ?? 0.5} grain={g.grain ?? 0.05} bloom={g.bloom ?? 0.45} />
      {film.kit.tag !== '' && <Tag text={film.kit.tag || 'ILLUSTRATION'} />}
      <Captions cards={B.cards} f={f} />
    </AbsoluteFill>
  );
};
