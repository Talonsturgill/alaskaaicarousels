import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';
import {C, SANS, fromK, landK, lerp, rnd, wf} from './V2Kit';
import {Illo, Note, Tag} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2b: the growth reached Alaska. The same coded map s3a pushes into (x -260, y 560, w 1200). The sponsors' memo
//      says Petersburg and Houston recently adopted temporary moratoriums (C15), so SPONSORS' MEMO sits over PAUSES ADOPTED: a pin drops on Houston on "growth" and on
//      Petersburg on "building", each with a pause mark; SPONSORS' MEMO and PAUSES ADOPTED seat on "data"; NO SITKA PROJECT NAMED on
//      "draft". Points from the gazetteer: Houston 61.6302778 N 149.8180556 W, Petersburg 56.811298 N 132.951307 W.
//      Sitka is not pinned here (it is the next shot), so no Sitka data center is ever drawn.
const MX = -260, MY = 560, MW = 1200;
const HOUSTON: [number, number] = [-149.8180556, 61.6302778];
const PETERSBURG: [number, number] = [-132.951307, 56.811298];
const SITKA: [number, number] = [-135.33, 57.0530556];

const Pin: React.FC<{x: number; y: number; k: number; bounce: number; label: string; lx: number; ly: number}> = ({x, y, k, bounce, label, lx, ly}) => {
  if (k <= 0) return null;
  const tw = label.length * 35, w = tw + 36;
  return (
    <g>
      <g transform={`translate(0 ${-(1 - k) * 240 - bounce})`}>
        <path d={`M${x} ${y} C ${x - 22} ${y - 30} ${x - 26} ${y - 50} ${x - 26} ${y - 60} A 26 26 0 1 1 ${x + 26} ${y - 60} C ${x + 26} ${y - 50} ${x + 22} ${y - 30} ${x} ${y} Z`} fill={C.gold} stroke="#0B0F16" strokeWidth={3} />
        {/* the pause mark on the pin head */}
        <circle cx={x} cy={y - 60} r={17} fill="#0B0F16" />
        <rect x={x - 8} y={y - 69} width={5} height={18} fill={C.gold} />
        <rect x={x + 3} y={y - 69} width={5} height={18} fill={C.gold} />
      </g>
      <g opacity={k}>
        <rect x={lx - w} y={ly - 58} width={w} height={74} rx={10} fill="#0A111C" opacity={0.86} />
        <text x={lx - 18 - tw} y={ly} textLength={tw} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={56} fontWeight={800} fill={C.snow}>{label}</text>
      </g>
    </g>
  );
};

const V2Paused: React.FC<Props> = ({film, shot, frame}) => {
  const gF = wf(film, 'l2', 'growth');
  const bF = wf(film, 'l2', 'building');
  const dtF = wf(film, 'l2', 'data');
  const dF = wf(film, 'l2', 'draft');
  const [hx, hy] = akProject(HOUSTON[0], HOUSTON[1], {x: MX, y: MY, w: MW});
  const [qx, qy] = akProject(PETERSBURG[0], PETERSBURG[1], {x: MX, y: MY, w: MW});
  const [sx, sy] = akProject(SITKA[0], SITKA[1], {x: MX, y: MY, w: MW});
  const draw = fromK(frame, shot.from, 0.7, EASE.inOut);           // the coast is still drawing as the cut lands
  const p1 = landK(frame, gF, 0.3, EASE.accel);
  const p2 = landK(frame, bF, 0.3, EASE.accel);
  const b1 = frame >= gF ? Math.exp(-(frame - gF) / 5) * Math.sin((frame - gF) / 2) * 10 : 0;
  const b2 = frame >= bF ? Math.exp(-(frame - bF) / 5) * Math.sin((frame - bF) / 2) * 10 : 0;
  const t1 = fromK(frame, dtF, 0.35);
  const t2 = fromK(frame, dF, 0.35);
  // the camera pushes toward Southeast from 0.94 to 1.0 about Sitka's point, and s3a carries on from 1.0
  const k = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const zs = lerp(0.94, 1.0, k);
  const s = MW / 1000;
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v2a-sea" cx={sx} cy={sy} r="1300" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#1B3550" />
          <stop offset="1" stopColor="#0A1422" />
        </radialGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={1920} fill="url(#v2a-sea)" />
      {Array.from({length: 34}).map((_, i) => {
        const y = 180 + i * 52;
        const x = ((rnd(i) * 1200 + frame * 0.8) % 1200) - 100;
        return <path key={i} d={`M${x} ${y} q 30 -8 60 0 t 60 0`} stroke="#4C7194" strokeWidth={2} fill="none" opacity={0.18} />;
      })}
      <g transform={`translate(${sx} ${sy}) scale(${zs}) translate(${-sx} ${-sy})`}>
        <path d={AK_GEO_PATH} transform={`translate(${MX} ${MY}) scale(${s})`} fill="#2C4A5E" fillOpacity={lerp(0.25, 1, clamp01((draw - 0.6) / 0.4))} stroke={C.ice} strokeWidth={2 / s} strokeOpacity={0.8} pathLength={1} strokeDasharray={`${draw} 1`} />
        <Pin x={hx} y={hy} k={p1} bounce={b1} label="HOUSTON" lx={hx - 40} ly={hy - 72} />
        <Pin x={qx} y={qy} k={p2} bounce={b2} label="PETERSBURG" lx={qx - 40} ly={qy - 72} />
      </g>
      <Illo />
      {/* C15 is the sponsors' memo's statement, not the towns' record: the source line rides with PAUSES ADOPTED */}
      <g opacity={t1} transform={`translate(0 ${(1 - t1) * 14})`}>
        <Tag x={150} y={530} text="SPONSORS' MEMO" size={48} color={C.ice} mono weight={700} />
        <Tag x={150} y={632} text="PAUSES ADOPTED" size={64} color={C.gold} />
      </g>
      <g opacity={t2}>
        <Note x={150} y={732} text="NO SITKA PROJECT NAMED" />
      </g>
    </svg>
  );
};
export default V2Paused;
