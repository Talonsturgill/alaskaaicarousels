import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, MONOF, Room, Tag, at, rise, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3a: overhead on a conveyor. The rule, a printed page with the PROPOSED tag tied to its corner, rides the belt
// down and drops into the operators' tray on "require"; the tray's plate lights on "operators".
const V145Belt: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const tR = at(film, 'l3', 'require');
  const tO = at(film, 'l3', 'operators');
  const ride = clamp01((f - shot.from) / Math.max(1, tR - shot.from));
  const after = Math.max(0, f - tR);
  const drop = EASE.standard(clamp01(after / sec(0.35)));
  const y = -360 + (520 - -360) * ride + 150 * drop;
  const sc = 1 - 0.06 * drop;
  const bump = after > 0 ? 8 * Math.exp(-after / 5) * Math.sin(after * 1.6) : 0;
  const swing = f < tR ? 10 * Math.sin(f / 6) : 16 * Math.exp(-after / 12) * Math.sin(after / 2.6);
  const lab = rise(f, tO, 0.25);
  const belt = (f * 7) % 60;
  const camY = -40 * EASE.inOut(k);
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room floor="plate" f={f} />
      <g transform={`translate(0 ${camY})`}>
        {/* frame rails and belt */}
        <rect x={250} y={-100} width={580} height={1060} fill="#26323C" />
        <rect x={250} y={-100} width={24} height={1060} fill="#5A6874" />
        <rect x={806} y={-100} width={24} height={1060} fill="#5A6874" />
        <rect x={290} y={-100} width={500} height={1060} fill="#141C22" />
        {Array.from({length: 20}).map((_, i) => (
          <rect key={i} x={290} y={-100 + i * 60 + belt} width={500} height={6} fill="#2E3B46" />
        ))}
        {/* the tray */}
        <g transform={`translate(0 ${bump})`}>
          <rect x={210} y={880} width={660} height={300} rx={18} fill="#3B4650" filter="url(#v145shadow)" />
          <rect x={236} y={900} width={608} height={200} rx={10} fill="#1B252E" />
        </g>
        {/* the rule riding the belt */}
        <g transform={`translate(540 ${y + 240}) scale(${sc}) translate(-540 ${-(y + 240)})`}>
          <g filter="url(#v145shadow)">
            <rect x={350} y={y} width={380} height={480} fill="#E9E6DC" />
          </g>
          <text x={380} y={y + 56} fontFamily={MONOF} fontSize={20} letterSpacing={2} fill="#5E646A">INTERIOR</text>
          <rect x={380} y={y + 70} width={320} height={4} fill="#22272B" />
          {Array.from({length: 9}).map((_, i) => <rect key={i} x={380} y={y + 110 + i * 38} width={300 - ((i * 47) % 90)} height={12} rx={3} fill="#B9B6AC" />)}
          <Tag x={690} y={y + 50} rot={-20 + swing} w={330} wireLen={50} />
        </g>
        {/* tray front lip and its plate */}
        <g transform={`translate(0 ${bump})`}>
          <rect x={210} y={1100} width={660} height={80} rx={12} fill="#4A5864" />
          <rect x={330} y={1040} width={420} height={70} rx={8} fill="#0A141E" stroke={lab > 0.5 ? C.snow : '#56636E'} strokeWidth={3} />
          <text x={540} y={1090} textAnchor="middle" fontFamily={BODY} fontWeight={800} fontSize={42} letterSpacing={6} fill={lab > 0 ? C.snow : C.grey} opacity={0.45 + 0.55 * lab}>OPERATORS</text>
        </g>
      </g>
    </svg>
  );
};
export default V145Belt;
