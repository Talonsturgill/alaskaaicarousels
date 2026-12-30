import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, lerp, rnd, wf} from './V2Kit';
import {House, Illo, Tag} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3b: the island grid. The dam spills and the powerhouse turbine spins up on "hydro"; one closed loop runs from it
//      around the town's lit homes; a dashed, empty outline of one data center draws on the loop ending on "center";
//      COULD seats on "could"; dashed sparks drift along the loop toward it from "take"; A POSSIBILITY, NOT A PROJECT
//      seats on "need". The homes stay lit: nothing here is shown losing power.
const L = {x0: 190, y0: 760, x1: 890, y1: 1100}; // the loop
const OUT = {x: 640, y: 690, w: 230, h: 140};    // the dashed outline, astride the loop's top edge
const PH = {x: 190, y: 930};                    // powerhouse on the loop's left edge

const loopPt = (t: number) => {
  const w = L.x1 - L.x0, h = L.y1 - L.y0, P = 2 * (w + h);
  let d = ((t % 1) + 1) % 1 * P;
  if (d < w) return {x: L.x0 + d, y: L.y0};
  d -= w; if (d < h) return {x: L.x1, y: L.y0 + d};
  d -= h; if (d < w) return {x: L.x1 - d, y: L.y1};
  d -= w; return {x: L.x0, y: L.y1 - d};
};

const V2Hydro: React.FC<Props> = ({film, shot, frame}) => {
  const hF = wf(film, 'l3', 'hydro');
  const cF = wf(film, 'l3', 'center');
  const coF = wf(film, 'l3', 'could');
  const tF = wf(film, 'l3', 'take');
  const nF = wf(film, 'l3', 'need');
  const spin = landK(frame, hF, 0.35);
  const spinAng = frame * (6 + 30 * spin);
  const out = landK(frame, cF, 0.5, EASE.inOut);
  const could = fromK(frame, coF, 0.3);
  const take = fromK(frame, tF, 0.4);
  const poss = fromK(frame, nF, 0.3);
  const k = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const zs = lerp(1.14, 1.0, k);
  const per = 2 * (OUT.w + OUT.h);
  const tOut = (OUT.x + OUT.w / 2 - L.x0) / (2 * ((L.x1 - L.x0) + (L.y1 - L.y0)));
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v2h-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#141B33" />
          <stop offset="1" stopColor="#5A5476" />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={1920} fill="#10223A" />
      <g transform={`translate(0 200) translate(540 900) scale(${zs}) translate(-540 -900)`}>
        <rect x={-100} y={-300} width={1300} height={940} fill="url(#v2h-sky)" />
        <path d="M-100 560 L80 330 L230 450 L380 300 L560 470 L760 340 L960 480 L1200 380 L1200 700 L-100 700 Z" fill={C.mtn2} />
        <path d="M360 322 L380 300 L402 324 L390 330 L380 318 L370 334 Z M740 362 L760 340 L782 366 L770 370 L760 356 L750 372 Z" fill="#DCE4EE" />
        {/* the island: shoreline, sea all around, no line leaves it */}
        <path d="M40 640 Q 20 900 70 1180 Q 300 1260 620 1230 Q 960 1250 1010 1120 Q 1060 860 1000 640 Z" fill="#26443A" stroke="#7FB3C9" strokeWidth={4} />
        <rect x={-100} y={1250} width={1300} height={800} fill="#10223A" />
        {Array.from({length: 18}).map((_, i) => {
          const y = 1290 + i * 34;
          const x = ((rnd(i) * 1300 + frame * (0.6 + rnd(i + 3))) % 1300) - 100;
          return <rect key={i} x={x} y={y} width={80 + 60 * rnd(i + 1)} height={4} fill="#7FB3C9" opacity={0.15} />;
        })}
        {/* lake and dam */}
        <path d="M60 470 Q 160 430 300 460 L330 560 L70 560 Z" fill="#3D6E8F" />
        <path d="M300 456 L340 456 L360 600 L290 600 Z" fill="#9AA3AD" stroke="#0B0F16" strokeWidth={3} />
        {Array.from({length: 6}).map((_, i) => {
          const t = ((frame * (0.04 + 0.08 * spin) + i / 6) % 1);
          return <line key={i} x1={346 + t * 6} y1={470 + t * 130} x2={350 + t * 10} y2={490 + t * 130} stroke="#CFE8F5" strokeWidth={6} opacity={0.3 + 0.6 * spin} />;
        })}
        {/* penstock down to the powerhouse */}
        <path d={`M330 600 Q 300 760 ${PH.x + 30} ${PH.y - 50}`} stroke="#6F7D8C" strokeWidth={22} fill="none" />
        <rect x={PH.x - 70} y={PH.y - 60} width={140} height={110} fill="#B9B3A6" stroke="#0B0F16" strokeWidth={3} />
        <path d={`M${PH.x - 80} ${PH.y - 60} L${PH.x} ${PH.y - 100} L${PH.x + 80} ${PH.y - 60} Z`} fill={C.roof} stroke="#0B0F16" strokeWidth={3} />
        <circle cx={PH.x} cy={PH.y} r={36} fill="#1E2430" stroke={C.gold} strokeWidth={4} />
        <g transform={`rotate(${spinAng} ${PH.x} ${PH.y})`}>
          {[0, 60, 120, 180, 240, 300].map((a) => <path key={a} d={`M${PH.x} ${PH.y} L${PH.x + 30} ${PH.y - 8} L${PH.x + 30} ${PH.y + 8} Z`} fill={C.gold} transform={`rotate(${a} ${PH.x} ${PH.y})`} />)}
        </g>
        <circle cx={PH.x} cy={PH.y} r={60} fill={C.gold} opacity={0.15 * spin} />
        {/* the loop: one closed line */}
        <rect x={L.x0} y={L.y0} width={L.x1 - L.x0} height={L.y1 - L.y0} rx={30} fill="none" stroke={C.gold} strokeWidth={8} opacity={0.85} />
        {Array.from({length: 14}).map((_, i) => {
          const p = loopPt(frame / 300 + i / 14);
          return <circle key={i} cx={p.x} cy={p.y} r={6} fill="#FFF1C2" opacity={0.8} />;
        })}
        {/* the town's homes inside the loop, lit throughout */}
        {Array.from({length: 11}).map((_, i) => {
          const row = Math.floor(i / 4), col = i % 4;
          const x = 300 + col * 140 + (row % 2) * 60, y = 860 + row * 92;
          return <House key={i} x={x} y={y} w={96} h={70} wall={[C.wall1, C.wall2, C.wall3, C.wall4, C.wall5][i % 5]} lit={1} seed={i + 500} />;
        })}
        {/* one data center: a dashed, empty outline (a possibility, not a building) */}
        <mask id="v2h-draw">
          <rect x={OUT.x} y={OUT.y} width={OUT.w} height={OUT.h} fill="none" stroke="#fff" strokeWidth={16} strokeDasharray={`${out * per} ${per}`} />
        </mask>
        <rect x={OUT.x} y={OUT.y} width={OUT.w} height={OUT.h} fill="#8CC8E6" fillOpacity={0.06 * out} stroke={C.ice} strokeWidth={6} strokeDasharray="18 14" mask="url(#v2h-draw)" />
        {take > 0 ? Array.from({length: 10}).map((_, i) => {
          const tt = tOut - 0.22 + ((frame - tF) / 90 + i / 10) % 0.22;
          const p = loopPt(tt);
          const near = clamp01(1 - Math.abs(tt - tOut) / 0.22);
          return <circle key={`s${i}`} cx={p.x} cy={p.y - 8 * near} r={7} fill="none" stroke={C.ice} strokeWidth={3} strokeDasharray="4 4" opacity={take * (0.3 + 0.6 * near)} />;
        }) : null}
      </g>
      <Illo />
      <g opacity={could} transform={`translate(0 ${(1 - could) * 12})`}>
        <Tag x={560} y={822} text="COULD" size={72} color={C.ice} />
      </g>
      <g opacity={poss} transform={`translate(0 ${(1 - poss) * 12})`}>
        <Tag x={150} y={560} text="A POSSIBILITY," size={60} color={C.snow} />
        <Tag x={150} y={640} text="NOT A PROJECT" size={60} color={C.snow} />
      </g>
    </svg>
  );
};
export default V2Hydro;
