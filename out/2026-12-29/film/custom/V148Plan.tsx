import React from 'react';
import {EASE, clamp01, settle, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf} from './V148Kit';
import {Fig} from './V148Fig';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const Desk: React.FC<{tone?: string}> = ({tone = '#22384C'}) => (
  <g>
    <rect x={0} y={0} width={1080} height={1920} fill={tone} />
    {Array.from({length: 40}).map((_, i) => (
      <line key={i} x1={0} y1={250 + i * 22} x2={1080} y2={250 + i * 22 + 30} stroke={C.silver} strokeWidth={0.8} opacity={0.12} />
    ))}
  </g>
);

// s5-a: on "artificial" a stamp lands across the fee notice; the NMFS official walks in with the other
// document and sets it down on "project". s5-b: close on that plan's project row, "AI tools" lit on "AI".
const V148Plan: React.FC<Props> = ({film, shot, frame}) => {
  if (shot.shot_id === 's5-a') {
    const artF = wf(film, 'l5', 'artificial');
    const projF = wf(film, 'l5', 'project');
    const st = clamp01((frame - (artF - sec(0.12))) / sec(0.12));
    const stS = 1.5 - 0.5 * settle(st);
    const walkK = EASE.decel(clamp01((frame - shot.from) / Math.max(1, projF - sec(0.45) - shot.from)));
    const set = landK(frame, projF, 0.45);
    const fx = 1180 - 330 * walkK;
    const placed = frame >= projF;
    const pu = clamp01((frame - (projF - sec(0.25))) / sec(0.25));
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <Desk />
          {/* the fee notice, dimmed, and the stamp */}
          <g transform="rotate(-3 330 600)" opacity={0.92}>
            <rect x={130} y={330} width={400} height={560} fill="#C9D1D6" />
            <text x={156} y={384} fontFamily={MONO} fontSize={26} fontWeight={700} fill={C.ink}>FEDERAL REGISTER</text>
            <text x={156} y={430} fontFamily={SANS} fontSize={44} fontWeight={800} fill={C.ink}>FEE NOTICE</text>
            {Array.from({length: 12}).map((_, i) => <rect key={i} x={156} y={460 + i * 30} width={300 - ((i * 37) % 80)} height={12} fill="#a9b4bb" />)}
          </g>
          {st > 0 ? (
            <g transform={`translate(330 640) rotate(-9) scale(${stS}) translate(-330 -640)`} opacity={clamp01(st * 1.5)}>
              <rect x={150} y={556} width={364} height={170} fill="#0A1520" stroke={C.gold} strokeWidth={6} />
              <text x={332} y={610} textAnchor="middle" fontFamily={MONO} fontSize={32} fontWeight={800} fill={C.gold}>ARTIFICIAL</text>
              <text x={332} y={652} textAnchor="middle" fontFamily={MONO} fontSize={32} fontWeight={800} fill={C.gold}>INTELLIGENCE:</text>
              <text x={332} y={700} textAnchor="middle" fontFamily={MONO} fontSize={32} fontWeight={800} fill={C.gold}>NOT IN THE NOTICE</text>
            </g>
          ) : null}
          {/* the plan page, carried in and set down */}
          {placed || pu > 0 ? (
            <g transform={`translate(0 ${(1 - settle(pu)) * -60}) rotate(2 715 610)`}>
              <rect x={560} y={350} width={330} height={520} fill={C.paper} />
              <text x={584} y={404} fontFamily={MONO} fontSize={26} fontWeight={700} fill={C.ink}>NMFS</text>
              <text x={584} y={462} fontFamily={SANS} fontSize={46} fontWeight={800} fill={C.ink}>FINAL 2027</text>
              <text x={584} y={512} fontFamily={SANS} fontSize={46} fontWeight={800} fill={C.ink}>ANNUAL</text>
              <text x={584} y={562} fontFamily={SANS} fontSize={46} fontWeight={800} fill={C.ink}>DEPLOYMENT</text>
              <text x={584} y={612} fontFamily={SANS} fontSize={46} fontWeight={800} fill={C.ink}>PLAN</text>
              {Array.from({length: 6}).map((_, i) => <rect key={i} x={584} y={650 + i * 30} width={250 - ((i * 41) % 70)} height={12} fill="#c3ccd2" />)}
            </g>
          ) : null}
          <Fig id="nm" x={fx} y={1110} s={1.3} face={-1}
            pose={{tie: true, walk: walkK < 1 ? (frame - shot.from) * 0.35 : 0, head: -6, rS: 70 + 40 * set - (placed ? 50 * clamp01((frame - projF) / sec(0.4)) : 0), rE: 30, lS: -10, lE: 8,
              item: placed ? 'none' : 'page', coat: '#121E2B'}} />
        </svg>
      </div>
    );
  }
  // s5-b
  const aiF = wf(film, 'l5', 'AI');
  const monF = wf(film, 'l5', 'monitoring');
  const vidF = wf(film, 'l5', 'video');
  const hi = fromK(frame, aiF, 0.3);
  const br = fromK(frame, monF, 0.3);
  const tag = fromK(frame, vidF, 0.25);
  const tilt = EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const py = -36 * tilt;
  const L = ['Scaling AI tools to Modernize', 'Data Collections and Analytical', 'Practices of Electronic', 'Monitoring Videos'];
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Desk tone="#E2E7EA" />
        <g transform={`translate(0 ${py})`}>
          <rect x={126} y={300} width={768} height={790} fill={C.paper} />
          <text x={156} y={356} fontFamily={MONO} fontSize={28} fontWeight={700} fill="#4b5964">NMFS</text>
          <text x={156} y={420} fontFamily={SANS} fontSize={54} fontWeight={800} fill={C.ink}>FINAL 2027 ANNUAL</text>
          <text x={156} y={480} fontFamily={SANS} fontSize={54} fontWeight={800} fill={C.ink}>DEPLOYMENT PLAN</text>
          <line x1={156} y1={510} x2={864} y2={510} stroke={C.ink} strokeWidth={2} />
          <text x={156} y={560} fontFamily={MONO} fontSize={28} fontWeight={600} fill="#4b5964">EM PROJECTS NMFS INTENDS</text>
          <text x={156} y={598} fontFamily={MONO} fontSize={28} fontWeight={600} fill="#4b5964">TO SUPPORT IN 2027</text>
          <text x={156} y={656} fontFamily={MONO} fontSize={24} fontWeight={700} fill="#4b5964">PROJECT</text>
          <rect x={314} y={680} width={178 * hi} height={56} fill={C.gold} opacity={0.75} />
          {L.map((t, i) => (
            <text key={i} x={156} y={722 + i * 56} fontFamily={SANS} fontSize={44} fontWeight={700} fill={C.ink}>{t}</text>
          ))}
          {/* "Electronic Monitoring" spelled out as EM, on its words */}
          <g opacity={br}>
            <path d={`M435 846 L435 852 L642 852 L642 846`} fill="none" stroke="#1f5f8b" strokeWidth={4} />
            <path d={`M156 902 L156 908 L384 908 L384 902`} fill="none" stroke="#1f5f8b" strokeWidth={4} />
            <text x={664} y={836} fontFamily={MONO} fontSize={34} fontWeight={800} fill="#1f5f8b">= EM</text>
          </g>
          <g opacity={tag} transform={`translate(0 ${(1 - tag) * 14})`}>
            <rect x={150} y={968} width={720} height={70} fill={C.ink} />
            <text x={510} y={1015} textAnchor="middle" fontFamily={MONO} fontSize={34} fontWeight={800} fill={C.snow} letterSpacing={1}>EM IN THE PLAN: USUALLY VIDEO</text>
          </g>
        </g>
      </svg>
    </div>
  );
};
export default V148Plan;
