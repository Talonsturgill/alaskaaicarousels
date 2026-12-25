// s2b: the base's existing coal-fired, steam-driven heat and power plant. Its furnace fires on "coal-fired",
// the steam header and the power line light on "power".
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, at, prog, push} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V2Plant: React.FC<Props> = ({film, shot, frame}) => {
  const fFire = at(film, shot.line_id, 'coal-fired');
  const fHeat = at(film, shot.line_id, 'heat');
  const fPower = at(film, shot.line_id, 'power');
  const fire = prog(frame, fFire, 0.35, -0.05);
  const heat = prog(frame, fHeat, 0.4, 0);
  const power = prog(frame, fPower, 0.5, 0);
  const s = push(frame, shot.from, shot.dur, 0.05);
  const ox = 540, oy = 760;
  const puffs = Array.from({length: 9}, (_, i) => {
    const life = ((frame - fFire) / 30 + i * 0.33) % 3;
    const ok = frame > fFire - 4 && life >= 0;
    const u = clamp01(life / 3);
    return {ok, x: 330 + Math.sin(i * 1.7 + frame * 0.02) * 20 + u * 140, y: 470 - u * 230, r: 26 + u * 70, o: (1 - u) * 0.75 * fire};
  });
  const flow = (frame * 6) % 60;
  return (
    <div style={{position: 'absolute', inset: 0, background: `linear-gradient(180deg, #1b2a40 0%, #2c3d55 45%, #3b4a5e 62%, #1a2230 100%)`}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* winter ground */}
          <rect x={0} y={900} width={W} height={260} fill="#dfe6ee" />
          <rect x={0} y={900} width={W} height={10} fill="#b8c4d0" />
          {/* smoke */}
          {puffs.map((p, i) => p.ok ? <circle key={i} cx={p.x} cy={p.y} r={p.r} fill="#c9d1db" opacity={p.o} /> : null)}
          {/* stack */}
          <rect x={300} y={470} width={64} height={430} fill="#5d6873" />
          <rect x={300} y={500} width={64} height={18} fill="#a8b3bd" />
          <rect x={300} y={560} width={64} height={18} fill="#a8b3bd" />
          {/* boiler house */}
          <rect x={150} y={680} width={440} height={220} fill="#6f7b88" />
          <polygon points="150,680 370,620 590,680" fill="#5a6571" />
          {[0, 1, 2, 3, 4].map((i) => (
            <rect key={i} x={180 + i * 82} y={740} width={52} height={70} fill={fire > 0 ? C.coal : '#2a3440'}
              opacity={0.35 + 0.65 * fire * (0.85 + 0.15 * Math.sin(frame * 0.6 + i))} />
          ))}
          {/* coal pile and conveyor */}
          <path d="M 40 900 Q 120 790 210 900 Z" fill="#1c1c1f" />
          <line x1={120} y1={850} x2={200} y2={720} stroke="#3a4450" strokeWidth={14} />
          {/* turbine hall */}
          <rect x={590} y={740} width={250} height={160} fill="#7d8996" />
          <circle cx={715} cy={820} r={44} fill="#2a3440" stroke={heat > 0 ? C.steam : '#3a4450'} strokeWidth={6} />
          <g transform={`translate(715 820) rotate(${frame * 9 * (0.2 + heat)})`}>
            {[0, 1, 2, 3, 4, 5].map((i) => (
              <rect key={i} x={-4} y={-40} width={8} height={40} fill={C.steam} opacity={0.4 + 0.6 * heat}
                transform={`rotate(${i * 60})`} />
            ))}
          </g>
          {/* steam header pipe from boiler to turbine */}
          <line x1={520} y1={720} x2={660} y2={720} stroke={C.steam} strokeWidth={12} opacity={0.25 + 0.75 * heat} />
          {/* power line out to the base */}
          <line x1={840} y1={760} x2={1080} y2={600} stroke="#9aa7b4" strokeWidth={5} />
          <line x1={840} y1={760} x2={840 + 240 * power} y2={760 - 160 * power} stroke={C.coal} strokeWidth={9} />
          {power > 0.99 && [0, 1, 2].map((i) => {
            const u = ((flow + i * 20) % 60) / 60;
            return <circle key={i} cx={840 + 240 * u} cy={760 - 160 * u} r={10} fill="#ffd38a" />;
          })}
        </g>
        {/* label added on "plant": steam driven, combined heat and power */}
        <g opacity={prog(frame, at(film, shot.line_id, 'plant'), 0.25)}>
          <rect x={120} y={330} width={600} height={78} rx={8} fill="#0c1622" opacity={0.85} />
          <text x={146} y={386} fill={C.coal} fontFamily={MONO} fontSize={48}>STEAM DRIVEN CHPP</text>
        </g>
      </svg>
    </div>
  );
};
export default V2Plant;
