import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V148Abbrev: React.FC<Props> = ({film, shot, frame}) => {
  const aiF = wf(film, 'l4', 'AI');
  const scan = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, aiF - shot.from)));
  const ry = 420 + scan * (776 - 420);
  const lit = landK(frame, aiF, 0.12);
  const tag = fromK(frame, wf(film, 'l4', 'notice'), 0.25);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate}}>
      {plate('chain', frame, {cx: 540, cy: 930, dim: 0.6, key: 'ab'})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={80} y={190} width={920} height={880} fill="#020509" opacity={0.5} transform="translate(10 14)" />
        <rect x={80} y={190} width={920} height={880} fill={C.paper} />
        <text x={130} y={266} fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.ink} letterSpacing={2}>FEDERAL REGISTER</text>
        <text x={130} y={312} fontFamily={MONO} fontSize={34} fill={C.ink} letterSpacing={2}>DECEMBER 29TH</text>
        <text x={130} y={400} fontFamily={SANS} fontSize={38} fontWeight={600} fill={C.ink} opacity={0.7}>2027 standard ex-vessel prices</text>
        <line x1={130} y1={ry} x2={950} y2={ry} stroke={C.ink} strokeWidth={2} opacity={0.55 * (1 - lit * 0.7)} />
        <rect x={122} y={620} width={102 * lit + 0.01} height={84} fill={C.ink} />
        <text x={130} y={684} fontFamily={MONO} fontSize={66} fontWeight={800} fill={lit > 0.5 ? C.paper : C.ink}>AI</text>
        <text x={240} y={684} fontFamily={MONO} fontSize={52} fontWeight={500} fill={C.ink}>= Aleutian Islands</text>
        <text x={240} y={746} fontFamily={MONO} fontSize={52} fontWeight={500} fill={C.ink}>  subarea</text>
        <line x1={130} y1={830} x2={950} y2={830} stroke={C.ink} strokeWidth={1.5} opacity={0.4} />
        <text x={130} y={910} fontFamily={MONO} fontSize={44} fontWeight={700} fill={C.ink} opacity={0.85}>ARTIFICIAL INTELLIGENCE:</text>
        <text x={130} y={966} fontFamily={MONO} fontSize={44} fontWeight={500} fill={C.ink} opacity={0.85}>NOT IN THE NOTICE</text>
        {tag > 0 ? (
          <g opacity={tag} transform={`translate(${(1 - tag) * 40} 0)`}>
            <rect x={640} y={226} width={380} height={86} fill={C.sea} />
            <text x={830} y={286} textAnchor="middle" fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.snow} letterSpacing={3}>FEE NOTICE</text>
          </g>
        ) : null}
      </svg>
    </div>
  );
};
export default V148Abbrev;
