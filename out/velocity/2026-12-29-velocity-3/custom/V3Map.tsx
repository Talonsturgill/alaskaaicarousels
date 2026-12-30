import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, push, slam, wf} from './V3Kit';
import {AkMap, Illo, Room, Stamp, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1a: the Alaska test area; the quake dots flare on "quakes", 7,181 ALASKA FORECAST POINTS seats on "put",
//      and the stake (an M4 within 7 days, or a false alarm) seats on "models".
// s5b: the same map (the loop home). The map rises in from below, carrying the page's lift from s5a;
//      the AI note seats on "AI", DESCRIPTIVE ONLY stamps on "descriptive" and holds.
const MX = 130, MY = 305, MW = 820;

/** Below the square, in the tall frame only: an illustrative seismograph strip, its trace scrolling, kicking with the dots. */
const Seismo: React.FC<{frame: number; kick: number}> = ({frame, kick}) => {
  const pts: string[] = [];
  for (let i = 0; i <= 216; i++) {
    const x = i * 5;
    const u = i + frame * 3;
    const n = Math.sin(u * 0.9) * 0.5 + Math.sin(u * 2.3 + 1) * 0.3 + Math.sin(u * 0.31) * 0.2;
    const burst = Math.exp(-Math.pow((x - 540) / 140, 2));
    const a = 10 + 150 * kick * burst + 26 * burst;
    pts.push(`${x},${(1560 + n * a).toFixed(1)}`);
  }
  return (
    <g>
      <rect x={0} y={1330} width={1080} height={460} fill="#EDE6D6" opacity={0.08} />
      {Array.from({length: 9}).map((_, i) => <line key={i} x1={0} y1={1360 + i * 50} x2={1080} y2={1360 + i * 50} stroke={C.ice} strokeWidth={1.5} opacity={0.18} />)}
      <polyline points={pts.join(' ')} fill="none" stroke={C.ice} strokeWidth={4} opacity={0.75} />
    </g>
  );
};

const V3Map: React.FC<Props> = ({film, shot, frame}) => {
  const open = shot.shot_id === 's1a';
  let glow = 0;
  let over: React.ReactNode = null;
  let rise = 0;
  if (open) {
    const qF = wf(film, 'l1', 'quakes');
    const pF = wf(film, 'l1', 'put');
    const mF = wf(film, 'l1', 'models');
    glow = landK(frame, qF, 0.3) * (1 - 0.6 * fromK(frame, qF + 8, 0.8));
    const k = fromK(frame, pF, 0.3);
    const m = fromK(frame, mF, 0.3);
    over = (
      <>
        <g opacity={k} transform={`translate(0 ${(1 - k) * 20})`}>
          <text x={150} y={900} textLength={360} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={120} fontWeight={800} fill={C.gold}>7,181</text>
          <Tag x={150} y={968} text="ALASKA FORECAST POINTS" size={50} />
        </g>
        <g opacity={m} transform={`translate(0 ${(1 - m) * 16})`}>
          <Tag x={150} y={1036} text="AN M4 WITHIN 7 DAYS," size={50} color={C.ice} />
          <Tag x={150} y={1098} text="OR A FALSE ALARM?" size={50} color={C.ice} />
        </g>
      </>
    );
  } else {
    const aF = wf(film, 'l5', 'AI');
    const dF = wf(film, 'l5', 'descriptive');
    const a = fromK(frame, aF, 0.3);
    const st = slam(frame, dF);
    rise = 1 - fromK(frame, shot.from, 0.4);
    glow = 0.15;
    over = (
      <>
        <g opacity={a} transform={`translate(0 ${(1 - a) * 16})`}>
          <Tag x={150} y={940} text="AI HELPED WRITE" size={52} color={C.ice} />
          <Tag x={150} y={1010} text="THE CODE AND TEXT" size={52} color={C.ice} />
          <Tag x={150} y={1078} text="DATA FROM USGS COMCAT" size={48} color={C.dim} plate={false} weight={600} />
        </g>
        <Stamp cx={510} cy={600} rot={-7} w={640} h={124} text="DESCRIPTIVE ONLY" size={76} o={st.o} s={st.s} />
      </>
    );
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id={shot.shot_id} />
        <g transform={`translate(0 ${rise * 260}) ${push(frame, shot.from, shot.dur, 0.03, 510, 560)}`}>
          <AkMap x={MX} y={MY} w={MW} frame={frame} glow={glow} id={shot.shot_id} />
        </g>
        <g opacity={1 - rise}><Tag x={560} y={370} text="TEST AREA" size={48} color={C.gold} /></g>
        <Seismo frame={frame} kick={open ? glow : 0.15} />
        {over}
        <Illo />
      </svg>
    </div>
  );
};
export default V3Map;
