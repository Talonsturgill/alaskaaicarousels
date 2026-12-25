// s2b: the stake. The base's own coal plant (illustrative), with what rides on it: its steam heats the base
// buildings and its line powers them. COAL PLANT lands on "coal", the steam header to the base glows on
// "heat", the power line lights on "power".
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, at, pop, prog, push, tag, bgOf, snow, plate, textBox} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V2Plant: React.FC<Props> = ({film, shot, frame}) => {
  const fCoal = at(film, 'l2', 'coal');
  const fHeat = at(film, 'l2', 'heat');
  const fPow = at(film, 'l2', 'power');
  const coal = pop(prog(frame, fCoal, 0.3, -0.05));
  const heat = prog(frame, fHeat, 0.35, -0.05);
  const pow = prog(frame, fPow, 0.3, -0.05);
  const s = push(frame, shot.from, shot.dur, 0.04);
  const ox = 510, oy = 760;
  const ground = 900;
  const puffs = Array.from({length: 6}, (_, i) => {
    const u = ((frame * 0.012) + i / 6) % 1;
    return {x: 302 + Math.sin(u * 5 + i) * 14 + u * 90, y: 510 - u * 40, r: 18 + u * 34, o: (1 - u) * 0.5};
  });
  const flow = (frame * 3) % 60;
  return (
    <div style={bgOf('#4a2c16', '#160c06')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          <rect x={120} y={ground} width={780} height={130} fill="#1a2430" />
          {/* coal pile */}
          <path d={`M 130 ${ground} Q 175 ${ground - 70} 225 ${ground}`} fill="#111" />
          {/* plant */}
          <rect x={200} y={640} width={220} height={ground - 640} fill="#4b3d31" stroke={C.coal} strokeWidth={5} />
          <rect x={285} y={520} width={34} height={120} fill="#3b2f26" stroke={C.coal} strokeWidth={4} />
          {[0, 1, 2].map((i) => (
            <rect key={i} x={225 + i * 66} y={700} width={40} height={60} fill={C.coal} opacity={0.4 + 0.5 * coal} />
          ))}
          {puffs.map((p, i) => <circle key={i} cx={p.x} cy={p.y} r={p.r} fill="#c8d0d8" opacity={p.o} />)}
          {/* base buildings it feeds */}
          {[[600, 700, 120, 200], [740, 760, 140, 140]].map(([x, y, w, h], i) => (
            <g key={i}>
              <rect x={x} y={y} width={w} height={h} fill="#55606b" stroke={pow > 0.5 ? C.scada : '#6d7884'} strokeWidth={4} />
              {[0, 1, 2].map((j) => (
                <rect key={j} x={x + 16 + j * (w - 32) / 3} y={y + 30} width={(w - 32) / 3 - 10} height={30}
                  fill={pow > 0.5 ? '#ffd970' : '#26313c'} />
              ))}
            </g>
          ))}
          {/* steam header, buried run to the buildings */}
          <path d={`M 420 ${ground - 60} L 600 ${ground - 60}`} stroke={heat > 0 ? C.steam : '#3a4652'} strokeWidth={18}
            strokeDasharray="36 24" strokeDashoffset={-flow * heat} opacity={0.4 + 0.6 * heat} />
          {/* power line */}
          <line x1={420} y1={660} x2={600} y2={700} stroke={pow > 0 ? C.scada : '#3a4652'} strokeWidth={8} />
          <line x1={720} y1={700} x2={740} y2={760} stroke={pow > 0 ? C.scada : '#3a4652'} strokeWidth={8} />
        </g>
        {snow(frame, 60, 0, 1300, [textBox(120, 430, 'COAL PLANT', 96, 'start', false), textBox(120, 1095, 'BASE HEAT', 64),
          textBox(900, 1095, 'BASE POWER', 64, 'end')])}
        {tag()}
        {plate('coal', 120, 430, 'COAL PLANT', 96, {mono: false, fill: C.coal, opacity: clamp01(coal * 1.4)})}
        {plate('heat', 120, 1095, 'BASE HEAT', 64, {fill: C.steam, opacity: heat})}
        {plate('pow', 900, 1095, 'BASE POWER', 64, {anchor: 'end', fill: C.scada, opacity: pow})}
      </svg>
    </div>
  );
};
export default V2Plant;
