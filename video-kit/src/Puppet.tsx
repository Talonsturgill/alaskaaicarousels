// =============================================================================
// Puppet: draws one rigged cast member from its part table and the state rig.ts solved.
//
// Vector parts in the house style of lib/Character.tsx: an ink outline on every form, four-tone
// shading from lib/lighting's tones() with the key un-mirrored for facing, cel-stepped hands, a
// coat with a shoulder line, a waist and a hip. The difference is the rig: every joint (hips,
// knees, chest, neck, both shoulders, elbows and wrists) is its own group turning about its own
// pivot from cast.json, the eyes have lids and saccades, and the mouth is one of nine shapes the
// voice picks frame by frame. Nothing here moves the figure as a whole except the walk and the
// weight shift: the acting happens in the parts.
// =============================================================================

import React from 'react';
import {tones, LIGHT} from '../lib/lighting';
import type {HandShape, Viseme} from './core';
import {VISEME_OPEN} from './core';
import type {ActorState, Skeleton} from './rig';

export const INK = '#101423';
type Look = Record<string, any>;

/** The coat silhouette from lib/Character.tsx (2026-10-02 finish pass): shoulder line, waist, hip,
 *  torso space with (0,0) on the hip line and the collar at y -192. */
const BODY =
  'M0,-192 C22,-192 42,-190 56,-184 C70,-178 82,-168 84,-150 C86,-132 82,-112 78,-98 ' +
  'C74,-82 66,-66 66,-50 C66,-34 70,-18 70,-6 Q70,8 56,9 Q0,15 -56,9 Q-70,8 -70,-6 ' +
  'C-70,-18 -66,-34 -66,-50 C-66,-66 -74,-82 -78,-98 C-82,-112 -86,-132 -84,-150 ' +
  'C-82,-168 -70,-178 -56,-184 C-42,-190 -22,-192 0,-192 Z';

const Lit: React.FC<{id: string; base: string; flip: boolean}> = ({id, base, flip}) => {
  const t = tones(base);
  const dx = LIGHT.dir.x * (flip ? -1 : 1), dy = LIGHT.dir.y;
  return (
    <linearGradient id={id} x1={`${(0.5 - dx * 0.4) * 100}%`} y1={`${(0.5 + dy * 0.4) * 100}%`}
      x2={`${(0.5 + dx * 0.4) * 100}%`} y2={`${(0.5 - dy * 0.4) * 100}%`}>
      <stop offset="0%" stopColor={t.key} />
      <stop offset="45%" stopColor={t.base} />
      <stop offset="80%" stopColor={t.core} />
      <stop offset="100%" stopColor={t.shade} />
    </linearGradient>
  );
};

/** a limb segment along +y from 0 to len: ink, cloth, a core shadow on the far side and a lit edge */
const Tube: React.FC<{len: number; w: number; color: string; taper?: number; lit?: number; ls: number}> = ({len, w, color, taper = 0.86, lit = 1, ls}) => {
  const t = tones(color);
  const w2 = w * taper;
  const d = `M${-w / 2},0 L${-w2 / 2},${len} A${w2 / 2},${w2 / 2} 0 0 0 ${w2 / 2},${len} L${w / 2},0 A${w / 2},${w / 2} 0 0 0 ${-w / 2},0 Z`;
  return (
    <g>
      <path d={d} fill={t.base} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d={`M${-ls * w * 0.28},${w * 0.1} L${-ls * w2 * 0.28},${len}`} stroke={t.shade} strokeWidth={w * 0.32} strokeLinecap="round" opacity={0.8} />
      <path d={`M${ls * w * 0.3},${w * 0.15} L${ls * w2 * 0.3},${len - 4}`} stroke="#fff" strokeWidth={3.5} strokeLinecap="round" opacity={0.22 * lit} />
    </g>
  );
};

/** hands, authored with the wrist at (0,0) and the fingers toward +y, thumb on +x */
const HAND: Record<HandShape, string> = {
  relaxed: 'M-12,-2 C-16,8 -15,22 -9,30 C-4,35 6,35 11,29 C15,23 16,14 14,8 C19,7 21,2 18,-3 C15,-7 10,-5 9,-2 C3,-5 -6,-5 -12,-2 Z',
  open: 'M-13,-2 C-17,8 -17,16 -16,22 L-19,38 C-20,43 -14,44 -13,40 L-9,27 L-9,44 C-9,49 -3,49 -3,44 L-2,28 L1,45 C2,50 8,49 7,44 L6,27 L11,40 C13,45 18,42 16,37 L13,22 C14,14 15,8 14,4 C20,4 25,-1 22,-6 C19,-10 13,-7 9,-3 C3,-6 -7,-6 -13,-2 Z',
  palm: 'M-13,-2 C-17,8 -17,16 -16,22 L-20,36 C-21,41 -15,42 -14,38 L-9,26 L-9,42 C-9,47 -3,47 -3,42 L-2,27 L1,43 C2,48 8,47 7,42 L6,26 L11,37 C13,42 18,39 16,34 L13,21 C14,14 15,8 14,4 C22,6 28,0 24,-5 C20,-10 13,-7 9,-3 C3,-6 -7,-6 -13,-2 Z',
  // index finger on the thumb side (+x), never from the middle of the fist: a lone finger out of the
  // centre reads as a rude gesture at phone size (room notes, December 10th, 2026)
  point: 'M-12,-2 C-16,6 -15,18 -10,24 C-6,28 -1,28 3,26 L3,47 C3,53 12,53 12,47 L12,22 C15,18 16,10 14,6 C18,4 19,-1 16,-4 C13,-7 9,-5 8,-2 C2,-5 -6,-5 -12,-2 Z',
  fist: 'M-12,-2 C-16,6 -15,18 -10,24 C-5,28 7,28 12,23 C16,18 16,10 14,6 C18,4 19,-1 16,-4 C13,-7 9,-5 8,-2 C2,-5 -6,-5 -12,-2 Z',
  hold: 'M-12,-2 C-17,8 -16,22 -10,30 C-6,34 2,34 5,30 L4,22 C1,22 -2,18 -2,12 C-2,7 3,5 7,8 L10,14 C14,12 16,6 14,2 C18,0 19,-4 16,-6 C13,-8 9,-5 8,-2 C2,-5 -6,-5 -12,-2 Z',
};

const Hand: React.FC<{shape: HandShape; skin: string; cuff: string; id: string; ls: number}> = ({shape, skin, cuff, id, ls}) => {
  const t = tones(skin);
  const P = HAND[shape] || HAND.relaxed;
  return (
    <g>
      <rect x={-14} y={-12} width={28} height={12} rx={5} fill={cuff} stroke={INK} strokeWidth={4} />
      <clipPath id={id}><path d={P} /></clipPath>
      <path d={P} fill={skin} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <g clipPath={`url(#${id})`}>
        <rect x={-ls > 0 ? 2 : -30} y={-10} width={28} height={70} fill={t.shade} opacity={0.6} />
        <ellipse cx={ls * 6} cy={6} rx={6} ry={4} fill="#fff" opacity={0.28} />
      </g>
      {shape === 'point'
        ? <path d="M-8,15 v8 M-2,16 v8 M15,6 C11,10 7,14 4,19" stroke={INK} strokeWidth={2.2} opacity={0.5} strokeLinecap="round" fill="none" />
        : shape !== 'open' && shape !== 'palm' && <path d="M-6,16 v8 M0,17 v8 M6,16 v7" stroke={INK} strokeWidth={2.2} opacity={0.45} strokeLinecap="round" />}
    </g>
  );
};

/** nine mouth shapes in mouth space (centre at 0,0), after Rhubarb's chart */
const Mouth: React.FC<{v: Viseme; emotion: string; ink: string}> = ({v, emotion, ink}) => {
  const lip = '#8a3b32', cav = '#3a1418', tongue = '#c8605a', teeth = '#fbf6ee';
  const open = VISEME_OPEN[v];
  if (v === 'X') {
    const d = emotion === 'worried' ? 'M-12,4 q12,-9 24,0' : emotion === 'smug' ? 'M-12,0 q14,9 26,-4' : 'M-12,0 q12,4 24,0';
    return <path d={d} fill="none" stroke={ink} strokeWidth={5.5} strokeLinecap="round" />;
  }
  if (v === 'A') return <path d="M-12,0 q12,3 24,0 M-9,2 q9,4 18,0" fill="none" stroke={ink} strokeWidth={5} strokeLinecap="round" />;
  if (v === 'G') {
    return (
      <g>
        <path d="M-11,-2 q11,-4 22,0 q-2,8 -11,8 q-9,0 -11,-8 Z" fill={cav} stroke={ink} strokeWidth={4} strokeLinejoin="round" />
        <rect x={-8} y={-2} width={16} height={4} rx={1.5} fill={teeth} />
        <path d="M-9,5 q9,3 18,0" stroke={lip} strokeWidth={3} fill="none" strokeLinecap="round" />
      </g>
    );
  }
  if (v === 'F') {
    return (
      <g>
        <ellipse cx={0} cy={1} rx={7} ry={7.5} fill={cav} stroke={ink} strokeWidth={4.5} />
        <ellipse cx={0} cy={1} rx={9.5} ry={10} fill="none" stroke={lip} strokeWidth={2.5} opacity={0.6} />
      </g>
    );
  }
  const rx = v === 'E' ? 11 : v === 'B' ? 14 : 15 + open * 3;
  const ry = v === 'B' ? 4.5 : 4 + open * 12;
  return (
    <g>
      <clipPath id={`m_${v}`}><ellipse cx={0} cy={ry * 0.35} rx={rx} ry={ry} /></clipPath>
      <ellipse cx={0} cy={ry * 0.35} rx={rx} ry={ry} fill={cav} />
      <g clipPath={`url(#m_${v})`}>
        <rect x={-rx} y={ry * 0.35 - ry} width={rx * 2} height={Math.max(3, ry * 0.42)} fill={teeth} />
        {v !== 'B' && <ellipse cx={0} cy={ry * 0.35 + ry * (v === 'H' ? 0.1 : 0.75)} rx={rx * 0.7} ry={ry * 0.5} fill={tongue} />}
      </g>
      <ellipse cx={0} cy={ry * 0.35} rx={rx} ry={ry} fill="none" stroke={ink} strokeWidth={4.5} />
    </g>
  );
};

export const Puppet: React.FC<{st: ActorState; sk: Skeleton; look: Look; uid: string; emotion?: string}> = ({st, sk, look: L, uid, emotion = 'neutral'}) => {
  const {ch, facing, scale} = st;
  const P = sk.parts;
  const flip = facing === -1;
  const ls = flip ? 1 : -1; // the lit side's sign in rig space (key at screen upper left)
  const skin = L.skin, hair = L.hair;
  const sleeve = L.coat_style === 'vest' ? L.shirt : L.coat;
  const tSkin = tones(skin), tHair = tones(hair);
  const g = (n: string) => `${uid}_${n}`;
  const pel = P.pelvis.pivot;
  const torsoLen = P.torso.len || 192;
  const tk = torsoLen / 192;
  const breathS = 1 + 0.022 * ch.breath;
  const sq = ch.squash;

  const leg = (side: 'n' | 'f') => {
    const th = P[`thigh_${side}`], sh = P[`shin_${side}`];
    const deg = side === 'n' ? ch.legN : ch.legF;
    const knee = side === 'n' ? ch.kneeN : ch.kneeF;
    const pants = tones(L.pants);
    return (
      <g transform={`translate(${th.pivot[0]},${th.pivot[1]}) rotate(${-deg})`}>
        <Tube len={th.len!} w={th.w!} color={side === 'f' ? pants.core : L.pants} taper={0.9} ls={ls} lit={side === 'f' ? 0 : 1} />
        <g transform={`translate(0,${sh.pivot[1]}) rotate(${knee})`}>
          <Tube len={sh.len!} w={sh.w!} color={side === 'f' ? pants.core : L.pants} taper={0.92} ls={ls} lit={side === 'f' ? 0 : 1} />
          <g transform={`translate(0,${sh.len}) rotate(${deg - knee * 0.8})`}>
            <path d="M-14,-6 C-16,4 -14,12 -6,13 L34,13 C42,13 44,4 36,-1 C28,-5 14,-6 6,-9 Z" fill={L.shoes} stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
            <path d="M-12,11 L38,11" stroke="#fff" strokeWidth={2} opacity={0.15} />
          </g>
        </g>
      </g>
    );
  };

  const arm = (side: 'n' | 'f') => {
    const a = side === 'n' ? ch.near : ch.far;
    const up = P[`upper_arm_${side}`], fo = P[`fore_arm_${side}`];
    const col = side === 'f' ? tones(sleeve).core : sleeve;
    // A pointing hand aimed upward reads as a raised middle finger at phone size, whatever the
    // finger's side (room notes on three films, December 10th, 2026). Fingers run along +y; past
    // about 70 degrees from straight up the point stays, closer to up it becomes an open palm.
    const aim = (-(a.sh + a.el + a.wr) * Math.PI) / 180;
    const shape = a.hand === 'point' && Math.cos(aim) < -0.34 ? 'palm' : a.hand;
    return (
      <g transform={`translate(${up.pivot[0]},${up.pivot[1] - a.lift}) rotate(${-a.sh})`}>
        <Tube len={up.len!} w={up.w!} color={col} ls={ls} lit={side === 'f' ? 0 : 1} />
        <g transform={`translate(0,${fo.pivot[1]}) rotate(${-a.el})`}>
          <Tube len={fo.len! - 6} w={fo.w!} color={col} taper={0.88} ls={ls} lit={side === 'f' ? 0 : 1} />
          <path d={`M${-fo.w! * 0.4},6 q${fo.w! * 0.4},-5 ${fo.w! * 0.8},0`} stroke={INK} strokeWidth={2.4} opacity={0.3} fill="none" />
          <g transform={`translate(0,${fo.len}) rotate(${-a.wr})`}>
            <Hand shape={shape} skin={side === 'f' ? tSkin.core : skin} cuff={L.coat_style === 'vest' || L.coat_style === 'cardigan' ? L.shirt : L.trim} id={g(`h${side}`)} ls={ls} />
          </g>
        </g>
      </g>
    );
  };

  // ---- the head: features slide with the head turn, which is how a flat head turns in this style
  const turn = Math.max(-0.7, Math.min(0.7, ch.headTurn));
  const fx = 8 + turn * 20;
  const span = 19 * (1 - Math.abs(turn) * 0.28);
  const eyeY = -74;
  const lid = Math.max(0, Math.min(1, ch.lid));
  const wide = ch.wide;
  const browUp = ch.brow * 6 + wide * 5;
  const eye = (cx: number, key: string) => {
    const ry = 10.5 * (1 + wide * 0.25), rx = 9 * (1 + wide * 0.15);
    const ix = cx + ch.eyeX * 4.2, iy = eyeY + ch.eyeY * 3.2;
    return (
      <g key={key}>
        <clipPath id={g(`eye${key}`)}><ellipse cx={cx} cy={eyeY} rx={rx} ry={ry} /></clipPath>
        <ellipse cx={cx} cy={eyeY} rx={rx} ry={ry} fill="#fdfaf3" />
        <g clipPath={`url(#${g(`eye${key}`)})`}>
          <circle cx={ix} cy={iy} r={6.4} fill={L.eyes} />
          <circle cx={ix} cy={iy} r={3.9} fill={INK} />
          <circle cx={ix + 2 * -ls} cy={iy - 2.6} r={1.6} fill="#fff" opacity={0.9} />
          {/* the upper lid comes down over the eye: a blink, a squint, a heavy lid */}
          <rect x={cx - rx - 2} y={eyeY - ry - 2} width={rx * 2 + 4} height={(ry * 2 + 4) * (0.12 + lid * 0.88)} fill={tSkin.core} />
        </g>
        <path d={`M${cx - rx},${eyeY - ry + (ry * 2) * (0.12 + lid * 0.88) - 1} q${rx},${-3 + lid * 4} ${rx * 2},0`} stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" />
        <ellipse cx={cx} cy={eyeY} rx={rx} ry={ry} fill="none" stroke={INK} strokeWidth={3} opacity={0.55} />
      </g>
    );
  };
  const brow = (cx: number, sgn: number, key: string) => {
    const tilt = emotion === 'angry' ? -sgn * 4 : emotion === 'worried' ? sgn * 4 : 0;
    return <path key={key} d={`M${cx - 11},${-90 - browUp + tilt} q11,${-5 - ch.brow * 2} 22,${-tilt * 2}`} stroke={tHair.shade} strokeWidth={6} strokeLinecap="round" fill="none" />;
  };
  const headShape = 'M2,-140 C40,-140 64,-116 64,-80 C64,-50 52,-20 30,-10 C18,-4 -12,-4 -26,-12 C-50,-26 -60,-52 -60,-82 C-60,-116 -36,-140 2,-140 Z';
  const hairStyle = L.hair_style;
  const head = (
    <g>
      {hairStyle === 'long' && <path d="M-58,-96 C-76,-40 -70,10 -50,30 L24,30 C10,0 -2,-40 0,-80 Z" fill={tHair.base} stroke={INK} strokeWidth={5} />}
      {hairStyle === 'bun' && (
        <g>
          <circle cx={-46 - turn * 10} cy={-138} r={24} fill={tHair.base} stroke={INK} strokeWidth={5} />
          <path d={`M${-58 - turn * 10},-140 q12,-10 26,-4`} stroke={tHair.key} strokeWidth={3} opacity={0.5} fill="none" />
        </g>
      )}
      {/* neck */}
      <path d="M-16,-22 L-14,6 L18,6 L18,-22 Z" fill={tSkin.core} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-14,-4 q16,8 32,0" stroke={tSkin.shade} strokeWidth={8} opacity={0.7} fill="none" />
      <clipPath id={g('headclip')}><path d={headShape} /></clipPath>
      <path d={headShape} fill={`url(#${g('skin')})`} stroke={INK} strokeWidth={5.5} strokeLinejoin="round" />
      <g clipPath={`url(#${g('headclip')})`}>
        {/* the terminator: the side away from the key falls into a crisp core shadow */}
        <ellipse cx={-ls * 70 + turn * 10} cy={-70} rx={34} ry={90} fill={tSkin.shade} opacity={0.5} />
        <ellipse cx={fx - 26} cy={-50} rx={8} ry={5} fill="#c96f4a" opacity={0.2} />
        <ellipse cx={fx + 30} cy={-50} rx={8} ry={5} fill="#c96f4a" opacity={0.2} />
      </g>
      {/* ear on the back of the head, a second one shows only when the face turns to camera */}
      <g transform={`translate(${-56 - turn * 12},-74)`}>
        <ellipse cx={0} cy={0} rx={10} ry={15} fill={tSkin.core} stroke={INK} strokeWidth={4.5} />
        <path d="M-2,-6 q5,6 0,12" stroke={tSkin.shade} strokeWidth={3} fill="none" />
      </g>
      {turn < -0.25 && <ellipse cx={60} cy={-74} rx={8} ry={14} fill={tSkin.core} stroke={INK} strokeWidth={4.5} />}
      {/* hair crown */}
      <path d={`M-58,-84 C-62,-128 -30,-150 6,-148 C40,-146 66,-124 62,-92 C${44 + turn * 10},-112 ${10 + turn * 10},-118 -18,-112 C-34,-108 -46,-98 -58,-84 Z`}
            fill={tHair.base} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d={`M-30,-136 q24,-10 52,-2`} stroke={tHair.key} strokeWidth={4} opacity={0.45} fill="none" strokeLinecap="round" />
      {hairStyle === 'long' && <path d={`M${fx - 40},-112 C${fx - 50},-80 ${fx - 52},-50 ${fx - 44},-30`} stroke={tHair.base} strokeWidth={12} fill="none" strokeLinecap="round" />}
      {/* face */}
      <g transform={`translate(${fx - 8},0)`}>
        {eye(-span + 2, 'l')}
        {eye(span + 2, 'r')}
        {brow(-span + 2, -1, 'bl')}
        {brow(span + 2, 1, 'br')}
        <path d="M10,-66 q8,12 2,20 q-3,3 -9,1" stroke={INK} strokeWidth={3.6} opacity={0.65} fill="none" strokeLinecap="round" />
        <g transform={`translate(4,${-30 + VISEME_OPEN[st.viseme] * 2})`}>
          <Mouth v={st.viseme} emotion={emotion} ink={INK} />
        </g>
        {L.glasses && (
          <g>
            <circle cx={-span + 2} cy={eyeY} r={15} fill="#dfeaf2" opacity={0.14} stroke={INK} strokeWidth={3.4} />
            <circle cx={span + 2} cy={eyeY} r={15} fill="#dfeaf2" opacity={0.14} stroke={INK} strokeWidth={3.4} />
            <path d={`M${-span + 17},${eyeY - 2} q${span - 15},-5 ${2 * span - 30},0`} stroke={INK} strokeWidth={3} fill="none" />
            <line x1={-span - 13} y1={eyeY - 3} x2={-60 - turn * 6} y2={eyeY + 2} stroke={INK} strokeWidth={3} />
            <path d={`M${-span - 6},${eyeY - 9} q4,-4 9,-3`} stroke="#fff" strokeWidth={2.4} opacity={0.55} fill="none" />
          </g>
        )}
      </g>
      {L.headgear === 'beanie' && (
        <g>
          <path d="M-62,-96 C-64,-138 -30,-160 4,-160 C40,-160 68,-138 64,-96 Z" fill={L.hat || '#b23a3a'} stroke={INK} strokeWidth={5} />
          <rect x={-66} y={-106} width={134} height={22} rx={8} fill={tones(L.hat || '#b23a3a').core} stroke={INK} strokeWidth={5} />
        </g>
      )}
      {L.headgear === 'hardhat' && (
        <g>
          <path d="M-56,-104 C-56,-150 -20,-166 6,-166 C36,-166 64,-148 64,-104 Z" fill={L.hat || '#f2efe6'} stroke={INK} strokeWidth={5} />
          <path d="M-72,-100 L80,-100 C82,-94 78,-90 72,-90 L-64,-90 C-72,-90 -74,-96 -72,-100 Z" fill={tones(L.hat || '#f2efe6').core} stroke={INK} strokeWidth={5} />
          <path d="M2,-162 L4,-106" stroke={INK} strokeWidth={4} opacity={0.35} />
        </g>
      )}
    </g>
  );

  // ---- the coat, by style
  const coat = (
    <g>
      <clipPath id={g('body')}><path d={BODY} /></clipPath>
      <path d={BODY} fill={`url(#${g('coat')})`} stroke={INK} strokeWidth={5.5} strokeLinejoin="round" />
      <g clipPath={`url(#${g('body')})`}>
        <path d={BODY} transform={`translate(${-ls * 26},0)`} fill={tones(L.coat).shade} opacity={0.35} />
        {L.coat_style === 'cardigan' && (
          <g>
            <path d="M-24,-192 L0,-120 L24,-192 Z" fill={L.shirt} stroke={INK} strokeWidth={4} />
            <path d="M8,-150 L6,8" stroke={INK} strokeWidth={4} opacity={0.6} />
            {[-120, -88, -56, -24].map((y) => <circle key={y} cx={14} cy={y} r={4.5} fill={L.trim} stroke={INK} strokeWidth={2.5} />)}
            <rect x={-80} y={-14} width={160} height={24} fill={tones(L.coat).core} />
            {Array.from({length: 18}, (_, i) => <path key={i} d={`M${-76 + i * 9},-12 v20`} stroke={INK} strokeWidth={1.5} opacity={0.25} />)}
            <rect x={-56} y={-60} width={32} height={26} rx={4} fill="none" stroke={INK} strokeWidth={3} opacity={0.4} />
          </g>
        )}
        {L.coat_style === 'workjacket' && (
          <g>
            <rect x={-90} y={-120} width={180} height={14} fill="#dfe6ea" opacity={0.85} />
            <rect x={-90} y={-62} width={180} height={14} fill="#dfe6ea" opacity={0.85} />
            <path d="M-30,-192 L0,-170 L30,-192" fill={L.trim} stroke={INK} strokeWidth={4} />
            <path d="M2,-170 L2,8" stroke={INK} strokeWidth={4} opacity={0.5} />
          </g>
        )}
        {L.coat_style === 'suit' && (
          <g>
            <path d="M-22,-192 L0,-112 L22,-192 Z" fill={L.shirt} stroke={INK} strokeWidth={4} />
            <path d="M-22,-192 L-34,-150 L-10,-140 L0,-112 M22,-192 L34,-150 L10,-140 L0,-112" fill="none" stroke={INK} strokeWidth={4} />
            <circle cx={2} cy={-80} r={4} fill={INK} opacity={0.6} />
            <rect x={34} y={-140} width={22} height={6} rx={2} fill="#fff" opacity={0.8} />
          </g>
        )}
        {L.coat_style === 'flannel' && (
          <g opacity={0.35}>
            {Array.from({length: 9}, (_, i) => <rect key={`v${i}`} x={-90 + i * 22} y={-200} width={6} height={220} fill={INK} />)}
            {Array.from({length: 10}, (_, i) => <rect key={`h${i}`} x={-90} y={-196 + i * 22} width={180} height={6} fill={INK} />)}
            <path d="M-26,-192 L0,-160 L26,-192" fill={L.trim} stroke={INK} strokeWidth={4} />
          </g>
        )}
        {L.coat_style === 'vest' && (
          <g>
            <path d="M-26,-192 L0,-130 L26,-192 L40,-192 L40,10 L-40,10 L-40,-192 Z" fill={L.shirt} opacity={0.95} />
            <rect x={-90} y={-100} width={52} height={12} fill="#dfe6ea" />
            <rect x={38} y={-100} width={52} height={12} fill="#dfe6ea" />
            <path d="M-40,-190 L-40,10 M40,-190 L40,10" stroke={INK} strokeWidth={4} />
          </g>
        )}
        {/* the coat's lit contour and the hem's shadow on the legs */}
        <path d={BODY} transform={`translate(${ls * 5},0)`} fill="none" stroke="#fff" strokeWidth={5} opacity={0.12} />
      </g>
    </g>
  );

  const leanDeg = ch.lean;
  return (
    <g transform={`translate(${ch.x},${ch.y}) scale(${facing * scale},${scale})`}>
      <defs>
        <Lit id={g('coat')} base={L.coat} flip={flip} />
        <Lit id={g('skin')} base={skin} flip={flip} />
      </defs>
      <ellipse cx={4} cy={4} rx={70} ry={12} fill={INK} opacity={0.22} />
      <g transform={`translate(${pel[0]},${pel[1] - ch.bob})`}>
        {leg('f')}
        {leg('n')}
        <g transform={`rotate(${leanDeg}) scale(${1 + sq * 0.6},${(1 - sq) * breathS})`}>
          <g transform={`scale(${(P.torso.w || 150) / 150},${tk})`}>
            {arm('f')}
          </g>
          <g transform={`scale(${(P.torso.w || 150) / 150},${tk})`}>{coat}</g>
          <g transform={`translate(${P.neck.pivot[0]},${P.neck.pivot[1] * 1 - 2}) rotate(${ch.headTilt + ch.headNod * 0.35}) translate(0,${ch.headNod * 0.4})`}>
            <g transform={`translate(${P.head.pivot[0]},${P.head.pivot[1] + 16})`}>{head}</g>
          </g>
          <g transform={`scale(${(P.torso.w || 150) / 150},${tk})`}>
            {arm('n')}
          </g>
        </g>
      </g>
    </g>
  );
};
