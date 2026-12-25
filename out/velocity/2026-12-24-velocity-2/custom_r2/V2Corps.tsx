// s3a: the Army Corps contracting officer (one figure, one job: issuing the call) holds up the bid call on
// "call", with the base's coal plant running in the same frame: the thing the new work has to run in step with.
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World} from '../World';
import type {RScene} from '../World';
import {C, MONO, SANS, at, pop, prog, tag} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V2Corps: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const fCall = at(film, 'l3', 'call');
  const card = pop(prog(frame, fCall, 0.3, -0.1));
  const puffs = Array.from({length: 5}, (_, i) => {
    const u = ((frame * 0.014) + i / 5) % 1;
    return {x: 230 + Math.sin(u * 5 + i) * 14, y: 760 - u * 150, r: 20 + u * 36, o: (1 - u) * 0.5};
  });
  return (
    <>
      <World sc={scene} f={frame} cam={cam} angle={shot.angle} film={film} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {/* the coal plant, in the officer's way */}
        <rect x={120} y={1060} width={780} height={0} />
        <rect x={130} y={820} width={200} height={230} fill="#4b3d31" stroke={C.coal} strokeWidth={5} />
        <rect x={215} y={760} width={30} height={70} fill="#3b2f26" stroke={C.coal} strokeWidth={4} />
        {[0, 1].map((i) => (
          <rect key={i} x={150 + i * 90} y={870} width={60} height={70} fill={C.coal}
            opacity={0.55 + 0.35 * Math.sin(frame * 0.3 + i)} />
        ))}
        {puffs.map((p, i) => <circle key={i} cx={p.x} cy={p.y} r={p.r} fill="#c8d0d8" opacity={p.o} />)}
        <rect x={120} y={1052} width={400} height={78} rx={8} fill="#0c1622" opacity={0.85} />
        <text x={136} y={1114} fill={C.coal} fontFamily={MONO} fontSize={64}>COAL PLANT</text>
        {/* the bid call the officer holds up */}
        <g opacity={clamp01(card * 1.5)} transform={`translate(${430} ${430 + (1 - card) * 60}) rotate(${-3 * card})`}>
          <rect x={0} y={0} width={420} height={250} rx={8} fill="#f3efe4" stroke="#2b2b2b" strokeWidth={4} />
          <text x={210} y={100} textAnchor="middle" fill="#1b1b1b" fontFamily={SANS} fontWeight={800} fontSize={80}>BID CALL</text>
          <text x={210} y={190} textAnchor="middle" fill="#8a2a1e" fontFamily={MONO} fontSize={64}>EIE490</text>
        </g>
        <rect x={110} y={254} width={470} height={84} rx={8} fill="#0c1622" opacity={0.85} />
        {tag()}
      </svg>
    </>
  );
};
export default V2Corps;
