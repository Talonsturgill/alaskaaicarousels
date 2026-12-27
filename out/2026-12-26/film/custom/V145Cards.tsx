import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, MONOF, Room, at, rise, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const CARD = '#E9E6DC';

// s5b: the rule's clause file, a steel card drawer. A lifter pops one card up out of the deck on "audit":
// the Arctic OCS exploratory drilling clause, its gold tab lit. The label names it a separate provision on "clause".
const V145Cards: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const tA = at(film, 'l5', 'audit');
  const tC = at(film, 'l5', 'clause');
  const tE = at(film, 'l5', 'exploratory');
  const up0 = clamp01((f - shot.from) / Math.max(1, tA - shot.from));
  const over = f > tA ? 18 * Math.exp(-(f - tA) / 4) * Math.sin((f - tA) / 1.6) : 0;
  const lift = EASE.decel(up0);
  const cy = 860 - 560 * lift - over;
  const lab = rise(f, tC, 0.25);
  const tab = rise(f, tE, 0.4);
  const push = 1 + 0.06 * EASE.inOut(clamp01((f - tA) / Math.max(1, shot.from + shot.dur - tA)));
  const cardRow = (y: number, i: number, shade: string) => (
    <g key={`${y}-${i}`}>
      <rect x={180} y={y} width={720} height={Math.min(420, 1250 - y)} rx={10} fill={shade} stroke="#B9B6AC" strokeWidth={2} />
      <rect x={200 + ((i * 137) % 480)} y={y - 26} width={150} height={34} rx={8} fill={shade} stroke="#B9B6AC" strokeWidth={2} />
    </g>
  );
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room floor="desk2" f={f} />
      <g transform={`translate(540 640) scale(${push}) translate(-540 -640)`}>
        {/* drawer body */}
        <rect x={140} y={600} width={800} height={660} rx={16} fill="#3B4650" filter="url(#v145shadow)" />
        <rect x={160} y={620} width={760} height={420} rx={8} fill="#141C22" />
        {/* back cards */}
        {[640, 680, 720].map((y, i) => cardRow(y, i, i % 2 ? '#DAD6CA' : '#D2CEC2'))}
        {/* the clause card */}
        <g transform={`translate(0 ${cy - 760})`}>
          <rect x={170} y={760} width={740} height={520} rx={12} fill={CARD} filter="url(#v145shadow)" />
          <rect x={200} y={696} width={250} height={74} rx={10} fill={tab > 0 ? C.gold : '#C9B98F'} opacity={0.6 + 0.4 * tab} />
          <text x={230} y={748} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={2} fill="#22272B">AUDIT</text>
          <text x={210} y={880} fontFamily={DISP} fontWeight={700} fontSize={80} textLength={560} lengthAdjust="spacingAndGlyphs" fill="#22272B">ARCTIC OCS</text>
          <text x={212} y={944} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} textLength={670} lengthAdjust="spacingAndGlyphs" fill="#3A3F44">EXPLORATORY DRILLING</text>
          {Array.from({length: 4}).map((_, i) => <rect key={i} x={212} y={990 + i * 40} width={560 - ((i * 71) % 160)} height={12} rx={3} fill="#B9B6AC" />)}
        </g>
        {/* front cards hide the card's foot */}
        {[800, 840, 880, 920].map((y, i) => cardRow(y, i + 3, i % 2 ? '#DAD6CA' : '#CFCBBF'))}
        {/* drawer front */}
        <rect x={140} y={1040} width={800} height={220} rx={14} fill="url(#v145bezel)" />
        <rect x={420} y={1150} width={240} height={46} rx={20} fill="#C9D1D6" />
        <rect x={470} y={1080} width={140} height={50} rx={4} fill="#E9E6DC" stroke="#8C99A3" strokeWidth={3} />
      </g>
      <g opacity={lab} transform={`translate(0 ${16 * (1 - lab)})`}>
        <rect x={120} y={930} width={780} height={160} rx={12} fill="#0A141E" opacity={0.94} />
        <circle cx={180} cy={1010} r={22} fill="url(#v145gold)" filter="url(#v145glow)" />
        <text x={560} y={995} textAnchor="middle" fontFamily={BODY} fontWeight={800} fontSize={52} letterSpacing={2} fill={C.gold}>A SEPARATE</text>
        <text x={560} y={1060} textAnchor="middle" fontFamily={BODY} fontWeight={800} fontSize={52} letterSpacing={2} fill={C.gold}>AUDIT PROVISION</text>
      </g>
    </svg>
  );
};
export default V145Cards;
