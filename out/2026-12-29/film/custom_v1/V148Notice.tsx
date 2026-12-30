import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V148Notice: React.FC<Props> = ({film, shot, frame}) => {
  const f0 = shot.from;
  const u = EASE.standard(clamp01((frame - f0) / Math.max(1, shot.dur)));
  const s = 1 + 0.07 * u;
  const enter = fromK(frame, f0, 0.3, EASE.decel);
  const under = landK(frame, wf(film, 'l1', 'buyers'), 0.3);
  const stampF = wf(film, 'l1', 'prices', 0.13);
  const st = clamp01((frame - (stampF - sec(0.12))) / sec(0.12));
  const stS = 1 + 0.35 * (1 - EASE.decel(st));
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate}}>
      {plate('unalaska', frame, {cx: 468, cy: 930, dim: 0.55, key: 'n'})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(540 640) scale(${s}) translate(-540 -640) translate(0 ${(1 - enter) * 120}) rotate(-1.2 540 640)`} opacity={enter}>
          <rect x={112} y={176} width={856} height={900} fill="#020509" opacity={0.5} transform="translate(10 14)" />
          <rect x={112} y={176} width={856} height={900} fill={C.paper} />
          <text x={160} y={250} fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.ink} letterSpacing={2}>FEDERAL REGISTER</text>
          <text x={160} y={296} fontFamily={MONO} fontSize={34} fontWeight={500} fill={C.ink} letterSpacing={2}>DECEMBER 29TH</text>
          <rect x={160} y={322} width={760} height={6} fill={C.gold} />
          <text x={160} y={400} fontFamily={SANS} fontSize={40} fontWeight={600} fill={C.ink} opacity={0.75}>North Pacific Observer Program</text>
          <text x={160} y={480} fontFamily={SANS} fontSize={36} fill={C.ink} opacity={0.8}>A fee equal to 1.65 percent of the</text>
          <text x={160} y={528} fontFamily={SANS} fontSize={36} fill={C.ink} opacity={0.8}>ex-vessel value is assessed on the</text>
          <text x={160} y={576} fontFamily={SANS} fontSize={36} fill={C.ink} opacity={0.8}>landings of groundfish and halibut.</text>
          <text x={160} y={660} fontFamily={MONO} fontSize={30} fontWeight={600} fill={C.ink} opacity={0.6} letterSpacing={2}>INVOICES GO TO</text>
          <text x={160} y={720} fontFamily={SANS} fontSize={50} fontWeight={800} fill={C.ink}>PROCESSORS AND</text>
          <text x={160} y={780} fontFamily={SANS} fontSize={50} fontWeight={800} fill={C.ink}>REGISTERED BUYERS</text>
          <rect x={160} y={796} width={560 * under} height={6} fill={C.ink} />
          {st > 0 ? (
            <g opacity={st} transform={`translate(540 950) scale(${stS}) translate(-540 -950)`}>
              <rect x={150} y={868} width={780} height={168} fill="none" stroke={C.ink} strokeWidth={5} />
              <text x={540} y={940} textAnchor="middle" fontFamily={SANS} fontSize={58} fontWeight={800} fill={C.ink}>2027 STANDARD</text>
              <text x={540} y={1006} textAnchor="middle" fontFamily={SANS} fontSize={58} fontWeight={800} fill={C.ink}>EX-VESSEL PRICES</text>
            </g>
          ) : null}
        </g>
      </svg>
    </div>
  );
};
export default V148Notice;
