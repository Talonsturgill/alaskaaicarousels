import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, HubRing, at, lerp, ramp, GOLD, INK, PAPER, MONO, SERIF} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4-b: the condition as plumbing. A pipe runs from CONGRESS down to the dashed hub ring; on "money"
// a trickle starts down the pipe and stops at the gold valve; the law's own words tag the valve on
// "depends"; on "Congress" the wheel turns a notch and locks shut. Below the valve nothing flows.
const PX = 540, TOP = 470, VY = 760, HUBY = 970;
const V2Valve: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const dy = lerp(-40, 30, EASE.inOut(t));
  const money = at(film, 'l4', 'money');
  const dep = at(film, 'l4', 'depends');
  const cong = at(film, 'l4', 'Congress');
  const flow = clamp01((f - (money - sec(0.2))) / sec(0.6));
  const tag = ramp(f, dep - sec(0.15), 0.3, EASE.decel);
  const lock = ramp(f, cong - sec(0.3), 0.35, EASE.inOut);
  const swing = Math.sin(f / 9) * 2.5 * (1 - lock);
  const drops = [];
  for (let i = 0; i < 9; i++) {
    const ph = ((f * 4 + i * 34) % 300) / 300;
    const y = TOP + 90 + ph * (VY - 60 - TOP - 90);
    if (flow <= 0) break;
    drops.push(<circle key={i} cx={PX} cy={y} r={11} fill={GOLD} opacity={0.85 * flow} />);
  }
  return (
    <Frame>
      <Desk f={f} tint="#1d2633" seed={5} />
      <g transform={`translate(0, ${dy}) translate(540, 760) scale(1.2) translate(-540, -760)`}>
        {/* Congress box */}
        <rect x={PX - 210} y={TOP - 90} width={420} height={110} rx={14} fill={PAPER} />
        <text x={PX} y={TOP - 18} fontFamily={MONO} fontSize={50} fontWeight={800} fill={INK} textAnchor="middle" letterSpacing={5}>CONGRESS</text>
        {/* pipe */}
        <rect x={PX - 26} y={TOP + 20} width={52} height={HUBY - 90 - TOP - 20} fill="#3a4a56" />
        <rect x={PX - 14} y={TOP + 20} width={28} height={VY - TOP - 60} fill="#1b252d" />
        {drops}
        {/* the valve */}
        <g transform={`translate(${PX}, ${VY}) rotate(${lock * 45 + swing})`}>
          <circle r={74} fill="none" stroke={GOLD} strokeWidth={14} />
          <line x1={-74} y1={0} x2={74} y2={0} stroke={GOLD} strokeWidth={12} />
          <line x1={0} y1={-74} x2={0} y2={74} stroke={GOLD} strokeWidth={12} />
          <circle r={18} fill={GOLD} />
        </g>
        <rect x={PX - 44} y={VY - 16} width={88} height={32} rx={6} fill="#24313a" opacity={0.0} />
        {lock > 0.98 && <text x={PX + 100} y={VY + 14} fontFamily={MONO} fontSize={36} fontWeight={800} fill={GOLD}>SHUT</text>}
        {/* the hub ring at the pipe's end, unlit */}
        <HubRing cx={PX} cy={HUBY} r={80} trace={1} f={f} />
      </g>
      <g transform={`translate(0, ${dy})`}>
        {/* the law's own words, tagged on the valve */}
        <g opacity={tag} transform={`translate(${(1 - tag) * -220}, 0) rotate(-3, 260, ${VY})`}>
          <line x1={PX - 90} y1={VY} x2={330} y2={VY + 40} stroke={PAPER} strokeWidth={3} />
          <rect x={60} y={VY + 40} width={430} height={196} rx={10} fill={PAPER} />
          <text x={84} y={VY + 102} fontFamily={SERIF} fontSize={40} fontStyle="italic" fill={INK}>"Subject to the</text>
          <text x={84} y={VY + 150} fontFamily={SERIF} fontSize={40} fontStyle="italic" fill={INK}>availability of</text>
          <text x={84} y={VY + 196} fontFamily={SERIF} fontSize={40} fontStyle="italic" fill={INK}>appropriations"</text>
        </g>
      </g>
    </Frame>
  );
};
export default V2Valve;
