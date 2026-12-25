// s4b: ground cross-section. The soil cuts away on "utilidor" to show the buried steam and power corridor;
// new distribution lines draw overhead and underground on "lines".
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, at, prog, push} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V2Utilidor: React.FC<Props> = ({film, shot, frame}) => {
  const fUt = at(film, shot.line_id, 'utilidor');
  const fLines = at(film, shot.line_id, 'lines');
  const cut = prog(frame, fUt, 0.45, -0.15);
  const ln = prog(frame, fLines, 0.5, -0.1);
  const s = push(frame, shot.from, shot.dur, 0.05);
  const ox = 540, oy = 760;
  const GROUND = 600;
  const flow = (frame * 5) % 80;
  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg, #2a3a52 0%, #48607c 30%, #48607c 31%, #3a2d22 31%, #2b2119 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* sky band and snow surface */}
          <rect x={-60} y={280} width={W + 120} height={GROUND - 280} fill="#40556f" />
          <rect x={-60} y={GROUND - 18} width={W + 120} height={22} fill="#e9eef3" />
          {/* soil */}
          <rect x={-60} y={GROUND + 4} width={W + 120} height={560} fill={C.soil} />
          {Array.from({length: 40}, (_, i) => (
            <circle key={i} cx={(i * 137) % W} cy={GROUND + 40 + ((i * 89) % 480)} r={4 + (i % 3) * 2} fill={C.soil2} />
          ))}
          {/* cutaway trench revealed */}
          <g>
            <clipPath id="v2ut-cut">
              <rect x={540 - 330 * cut} y={GROUND + 4} width={660 * cut} height={400} />
            </clipPath>
            <g clipPath="url(#v2ut-cut)">
              <rect x={210} y={GROUND + 4} width={660} height={400} fill="#1d1712" />
              {/* concrete utilidor box */}
              <rect x={300} y={GROUND + 90} width={480} height={300} rx={10} fill="#5f6870" stroke={C.concrete} strokeWidth={10} />
              <rect x={320} y={GROUND + 110} width={440} height={260} fill="#262c32" />
              {/* steam pipe */}
              <circle cx={430} cy={GROUND + 240} r={70} fill="#d9dee3" />
              <circle cx={430} cy={GROUND + 240} r={46} fill="#ffffff" />
              <circle cx={430} cy={GROUND + 240} r={46 + 10 * Math.sin(frame * 0.3)} fill="none" stroke="#ffffff" strokeWidth={3} opacity={0.5} />
              {/* power cable tray */}
              {[0, 1, 2].map((i) => (
                <circle key={i} cx={600 + i * 50} cy={GROUND + 200} r={18} fill={C.reactor} />
              ))}
              {[0, 1, 2].map((i) => (
                <circle key={`b${i}`} cx={600 + i * 50} cy={GROUND + 260} r={18} fill={C.reactor} opacity={0.7} />
              ))}
              <text x={430} y={GROUND + 352} textAnchor="middle" fill={C.steam} fontFamily={MONO} fontSize={34}>STEAM</text>
              <text x={650} y={GROUND + 330} textAnchor="middle" fill={C.reactor} fontFamily={MONO} fontSize={34}>POWER</text>
            </g>
          </g>
          <g opacity={clamp01(cut * 1.5)}>
            <rect x={330} y={GROUND - 100} width={420} height={70} rx={8} fill="#0c1622" opacity={0.85} />
            <text x={540} y={GROUND - 48} textAnchor="middle" fill={C.ink} fontFamily={MONO} fontSize={48}>NEW UTILIDOR</text>
            <line x1={540} y1={GROUND - 30} x2={540} y2={GROUND + 85} stroke={C.ink} strokeWidth={4} />
          </g>
          {/* overhead line: poles and wire */}
          <g opacity={clamp01(ln * 3)}>
            {[90, 990].map((x, i) => (
              <g key={i}>
                <rect x={x - 8} y={330} width={16} height={GROUND - 340} fill="#6b5a48" />
                <rect x={x - 60} y={350} width={120} height={12} fill="#6b5a48" />
              </g>
            ))}
            <path d={`M 40 356 Q 540 ${356 + 70} ${40 + 1000 * ln} 356`} fill="none" stroke={C.coal} strokeWidth={6} />
            <path d={`M 140 356 Q 540 ${356 + 60} ${140 + 800 * ln} 356`} fill="none" stroke={C.coal} strokeWidth={6} />
          </g>
          {/* underground line */}
          <line x1={0} y1={GROUND + 440} x2={W * ln} y2={GROUND + 440} stroke={C.coal} strokeWidth={10} strokeDasharray="30 12" />
          {ln > 0.99 && [0, 1, 2, 3].map((i) => (
            <circle key={i} cx={((flow + i * 20) / 80) * W} cy={GROUND + 440} r={9} fill="#ffd38a" />
          ))}
          <g opacity={ln}>
            <text x={540} y={420} textAnchor="middle" fill={C.ink} fontFamily={MONO} fontSize={46}>OVERHEAD</text>
            <text x={120} y={GROUND + 505} textAnchor="start" fill={C.ink} fontFamily={MONO} fontSize={46}>UNDERGROUND</text>
          </g>
        </g>
      </svg>
    </div>
  );
};
export default V2Utilidor;
