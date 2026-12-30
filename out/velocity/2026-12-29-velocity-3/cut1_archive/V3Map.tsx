import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, push, slam, wf} from './V3Kit';
import {AkMap, Room, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1a: the Alaska test area; the quake dots flare on "quakes", the 7,181 count seats on "put".
// s5b: the same map (the loop home); the AI note on "AI", DESCRIPTIVE ONLY stamps on "descriptive".
const MX = 90, MY = 330, MW = 900;

const V3Map: React.FC<Props> = ({film, shot, frame}) => {
  const open = shot.shot_id === 's1a';
  let glow = 0;
  let over: React.ReactNode = null;
  if (open) {
    const qF = wf(film, 'l1', 'quakes');
    const pF = wf(film, 'l1', 'put');
    glow = landK(frame, qF, 0.3) * (1 - 0.6 * fromK(frame, qF + 8, 0.8));
    const k = fromK(frame, pF, 0.3);
    over = (
      <g opacity={k} transform={`translate(0 ${(1 - k) * 24})`}>
        <text x={150} y={1010} fontFamily={SANS} fontSize={132} fontWeight={800} fill={C.gold} letterSpacing={-2}>7,181</text>
        <Tag x={160} y={1100} text="FORECAST POINTS" size={52} />
        <Tag x={160} y={1180} text="2019 TO 2026" size={52} color={C.dim} />
      </g>
    );
  } else {
    const aF = wf(film, 'l5', 'AI');
    const dF = wf(film, 'l5', 'descriptive');
    const a = fromK(frame, aF, 0.3);
    const st = slam(frame, dF);
    glow = 0.15;
    over = (
      <>
        <g opacity={a} transform={`translate(0 ${(1 - a) * 20})`}>
          <Tag x={160} y={960} text="AI HELPED WRITE" size={52} color={C.ice} />
          <Tag x={160} y={1040} text="THE CODE AND TEXT" size={52} color={C.ice} />
          <Tag x={160} y={1115} text="DATA FROM USGS COMCAT" size={48} color={C.dim} plate={false} weight={600} />
        </g>
        <g opacity={st.o} transform={`translate(540 600) rotate(-7) scale(${st.s})`}>
          <rect x={-380} y={-70} width={760} height={124} rx={10} fill="#08111A" opacity={0.78} stroke={C.red} strokeWidth={7} />
          <text x={0} y={22} textAnchor="middle" fontFamily={SANS} fontSize={78} fontWeight={800} fill={C.red} letterSpacing={3}>DESCRIPTIVE ONLY</text>
        </g>
      </>
    );
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id={shot.shot_id} />
        <g transform={push(frame, shot.from, shot.dur, 0.035, 540, 580)}>
          <AkMap x={MX} y={MY} w={MW} frame={frame} glow={glow} id={shot.shot_id} />
          <text x={MX + MW - 10} y={MY + 520} textAnchor="end" fontFamily={SANS} fontSize={48} fontWeight={600} fill={C.gold} opacity={0.85}>TEST AREA</text>
        </g>
        {over}
      </svg>
    </div>
  );
};
export default V3Map;
