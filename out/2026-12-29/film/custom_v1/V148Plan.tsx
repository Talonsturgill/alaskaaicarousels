import React from 'react';
import {EASE, clamp01, settle, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const TITLE = ['Scaling AI tools to Modernize', 'Data Collections and', 'Analytical Practices of', 'Electronic Monitoring Videos'];

const V148Plan: React.FC<Props> = ({film, shot, frame}) => {
  const kindF = wf(film, 'l5', 'kind');
  const du = clamp01((frame - (kindF - sec(0.35))) / sec(0.35));
  const dy = (1 - settle(du)) * -700;
  const dimN = 0.35 + 0.65 * (1 - landK(frame, kindF, 0.35));
  const close = shot.shot_id === 's5-b';
  const u = close ? EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur))) : 0;
  const s = close ? 1.42 : 1;
  const oy = close ? 600 - 80 * u : 640;
  const diff = fromK(frame, wf(film, 'l5', 'different', 0.14), 0.25);
  const row = fromK(frame, wf(film, 'l5', 'NMFS'), 0.3);
  const em = fromK(frame, wf(film, 'l5', 'video'), 0.25);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate}}>
      {plate('kodiak', frame, {cx: 300, cy: 330, dim: 0.5, key: 'pl'})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${close ? 560 : 720} ${oy}) scale(${s}) translate(-720 -640)`}>
          <g opacity={dimN} transform="rotate(-3 260 600)">
            <rect x={50} y={300} width={400} height={600} fill={C.paper} />
            <text x={80} y={360} fontFamily={MONO} fontSize={28} fontWeight={700} fill={C.ink} letterSpacing={1}>FEDERAL REGISTER</text>
            <rect x={80} y={380} width={340} height={5} fill={C.gold} />
            <text x={80} y={450} fontFamily={SANS} fontSize={50} fontWeight={800} fill={C.ink}>FEE NOTICE</text>
            <text x={80} y={520} fontFamily={SANS} fontSize={30} fill={C.ink} opacity={0.6}>2027 standard</text>
            <text x={80} y={558} fontFamily={SANS} fontSize={30} fill={C.ink} opacity={0.6}>ex-vessel prices</text>
          </g>
          {du > 0 ? (
            <g transform={`translate(0 ${dy})`}>
              <rect x={420} y={228} width={600} height={840} fill="#020509" opacity={0.5} transform="translate(10 14)" />
              <rect x={420} y={228} width={600} height={840} fill={C.paper} />
              <text x={460} y={290} fontFamily={MONO} fontSize={32} fontWeight={700} fill={C.ink} letterSpacing={3}>NMFS</text>
              {['FINAL 2027', 'ANNUAL', 'DEPLOYMENT', 'PLAN'].map((t, i) => (
                <text key={t} x={460} y={368 + i * 62} fontFamily={SANS} fontSize={56} fontWeight={800} fill={C.ink}>{t}</text>
              ))}
              <line x1={460} y1={600} x2={980} y2={600} stroke={C.ink} strokeWidth={2} opacity={0.5} />
              <text x={460} y={652} fontFamily={MONO} fontSize={26} fontWeight={700} fill={C.ink} opacity={0.6}>EM PROJECTS NMFS INTENDS</text>
              <text x={460} y={688} fontFamily={MONO} fontSize={26} fontWeight={700} fill={C.ink} opacity={0.6}>TO SUPPORT IN 2027</text>
              <rect x={448} y={722} width={548 * row + 0.01} height={210} fill={C.silver} opacity={0.75} />
              <text x={460} y={762} fontFamily={MONO} fontSize={24} fontWeight={800} fill={C.ink} opacity={0.7} letterSpacing={2}>PROJECT</text>
              {TITLE.map((t, i) => (
                <text key={t} x={460} y={808 + i * 36} fontFamily={SANS} fontSize={31} fontWeight={row > 0.5 ? 700 : 500} fill={C.ink}>{t}</text>
              ))}
            </g>
          ) : null}
        </g>
        {close && diff > 0 ? (
          <g opacity={diff}>
            <rect x={96} y={1150} width={620} height={90} fill={C.sea} />
            <text x={126} y={1212} fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.snow} letterSpacing={2}>DIFFERENT DOCUMENT</text>
          </g>
        ) : null}
        {close && em > 0 ? (
          <g opacity={em} transform={`translate(0 ${(1 - em) * 16})`}>
            <rect x={96} y={980} width={720} height={96} fill={C.sea} />
            <text x={126} y={1045} fontFamily={MONO} fontSize={50} fontWeight={800} fill={C.snow} letterSpacing={2}>EM IN THE PLAN: VIDEO</text>
          </g>
        ) : null}
      </svg>
    </div>
  );
};
export default V148Plan;
