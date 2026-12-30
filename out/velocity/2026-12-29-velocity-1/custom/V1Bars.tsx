import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, Tile, wf, fromK, Tag} from './V1Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1c: the planner's notebook. Two sites, two drops in blackout risk. The second bar runs on "nearly" and
// locks on "nearly" at 2.9 times the first. NEARLY THREEFOLD lands on "threefold".
const Pencil: React.FC<{f: number; x: number}> = ({f, x}) => (
  <g transform={`translate(${x} ${700 + 8 * Math.sin(f / 4)})`}>
    <path d="M70 -120 Q160 -60 400 300" stroke="#7d4b3a" strokeWidth={90} fill="none" strokeLinecap="round" />
    <path d="M0 0 L60 -150" stroke="#f2b84b" strokeWidth={22} strokeLinecap="round" />
    <path d="M0 0 L12 -30" stroke="#2a2016" strokeWidth={10} strokeLinecap="round" />
    <ellipse cx={62} cy={-110} rx={50} ry={42} fill={C.skin} />
  </g>
);

const V1Bars: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const nearly = wf(film, 'l1', 'nearly');
  const three = wf(film, 'l1', 'threefold');
  const a = EASE.decel(clamp01((f - shot.from) / sec(0.4)));
  const b = EASE.inOut(clamp01((f - (shot.from + sec(0.1))) / Math.max(1, three - shot.from - sec(0.15))));
  const lab = fromK(f, three, 0.22);
  const ex = 190 + 700 * b;
  const unit = 240;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>
        <rect x={0} y={0} width={1080} height={1920} fill={C.table} />
        <g transform="rotate(-1.5 540 760)">
          <rect x={90} y={300} width={900} height={900} rx={10} fill={C.paper} />
          {[0, 1, 2, 3, 4, 5, 6, 7, 8].map((i) => <line key={i} x1={90} y1={380 + i * 92} x2={990} y2={380 + i * 92} stroke="#c9d6e6" strokeWidth={3} />)}
          <text x={150} y={400} fontFamily={SANS} fontSize={54} fontWeight={800} fill={C.ink}>DROP IN BLACKOUT RISK</text>
          <text x={150} y={500} fontFamily={SANS} fontSize={48} fontWeight={700} fill="#3f4656">ONE SITE</text>
          <g transform="translate(160 560)"><Tile x={0} y={0} s={0.6} f={f} /></g>
          <rect x={190} y={530} width={unit * a} height={60} rx={6} fill={C.teal} />
          <text x={150} y={680} fontFamily={SANS} fontSize={48} fontWeight={700} fill="#3f4656">ANOTHER SITE</text>
          <g transform="translate(160 740)"><Tile x={0} y={0} s={0.6} f={f} /></g>
          <rect x={190} y={710} width={unit * a * 0.25 + (700 - unit * 0.25) * b * a} height={60} rx={6} fill={C.teal} />
          {b >= 1 ? <circle cx={ex} cy={740} r={14 + 10 * (1 - clamp01((f - three) / sec(0.3)))} fill={C.ink} opacity={0.8} /> : null}
          <g opacity={lab} transform={`translate(0 ${(1 - lab) * 16})`}>
            <text x={150} y={930} fontFamily={SANS} fontSize={110} fontWeight={900} fill={C.red}>NEARLY</text>
            <text x={150} y={1060} fontFamily={SANS} fontSize={110} fontWeight={900} fill={C.red}>THREEFOLD</text>
          </g>
        </g>
      <g transform={`translate(${190 + (240 * Math.min(1, (frame - shot.from) / 12) * 0.25 + 0)} 0)`} opacity={0} />
      <Tag />
      </svg>
    </div>
  );
};
export default V1Bars;
