import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, fromK, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const X0 = 160, PXD = 780 / 410, TY = 640;
const xd = (day: number) => X0 + day * PXD;

const Lbl: React.FC<{x: number; y: number; a: 'start' | 'end'; lines: string[]; o: number}> = ({x, y, a, lines, o}) => (
  <g opacity={o}>
    {lines.map((t, i) => (
      <text key={t} x={x} y={y + i * 52} textAnchor={a} fontFamily={MONO} fontSize={44} fontWeight={i === 0 ? 700 : 500}
        fill={i === 0 ? C.snow : C.silver} letterSpacing={1}>{t}</text>
    ))}
  </g>
);

const V148Lag: React.FC<Props> = ({film, shot, frame}) => {
  const u = EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const cx = -40 * u;
  const waitsF = wf(film, 'l3', 'waits');
  const janF = wf(film, 'l3', 'january');
  const walk = EASE.inOut(clamp01((frame - waitsF) / Math.max(1, janF - waitsF)));
  const ext = landK(frame, wf(film, 'l3', 'invoices'), 0.5);
  const j15 = fromK(frame, janF, 0.25);
  const f15 = fromK(frame, wf(film, 'l3', 'eight'), 0.25);
  const brk = fromK(frame, wf(film, 'l3', 'invoices'), 0.3);
  const enter = fromK(frame, shot.from, 0.3);
  const bx = xd(0) + walk * (xd(379) - xd(0));
  const trackEnd = xd(365) + ext * (1120 - xd(365));
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate}}>
      {plate('portmoller', frame, {cx: 380, cy: 800, dim: 0.15, key: 'l'})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${cx} 0)`}>
          <rect x={110} y={340} width={900} height={530} fill={C.sea} opacity={0.72} />
          <line x1={xd(0)} y1={TY} x2={xd(0) + (trackEnd - xd(0)) * enter} y2={TY} stroke={C.gold} strokeWidth={6} strokeLinecap="round" />
          <line x1={xd(0)} y1={TY} x2={xd(0)} y2={470} stroke={C.lip} strokeWidth={3} />
          <Lbl x={140} y={400} a="start" lines={['JANUARY 1ST, 2027', 'PRICES START']} o={enter} />
          <g opacity={brk}>
            <path d={`M${xd(0)} 672 V684 H${xd(365)} V672`} fill="none" stroke={C.silver} strokeWidth={2} />
            <text x={xd(0)} y={732} fontFamily={MONO} fontSize={42} fontWeight={600} fill={C.silver} letterSpacing={1}>2027 LANDINGS</text>
          </g>
          <g opacity={j15}>
            <line x1={xd(379)} y1={TY} x2={xd(379)} y2={606} stroke={C.lip} strokeWidth={3} />
            <Lbl x={960} y={540} a="end" lines={['JANUARY 15TH, 2028', 'INVOICES']} o={1} />
          </g>
          <g opacity={f15}>
            <line x1={xd(410)} y1={TY} x2={xd(410)} y2={750} stroke={C.lip} strokeWidth={3} />
            <Lbl x={960} y={794} a="end" lines={['FEBRUARY 15TH, 2028', 'FEES DUE']} o={1} />
          </g>
          {frame >= waitsF - sec(0.1) ? (
            <g transform={`translate(${bx} ${TY})`}>
              <rect x={-46} y={-30} width={92} height={60} rx={4} fill={C.paper} />
              <text x={0} y={13} textAnchor="middle" fontFamily={MONO} fontSize={34} fontWeight={800} fill={C.ink}>BILL</text>
            </g>
          ) : null}
        </g>
        <circle cx={380.5} cy={800.5} r={7} fill={C.snow} />
        <line x1={380.5} y1={800.5} x2={330} y2={880} stroke={C.lip} strokeWidth={2} />
        <text x={150} y={930} fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.snow} letterSpacing={3}>PORT MOLLER</text>
      </svg>
    </div>
  );
};
export default V148Lag;
