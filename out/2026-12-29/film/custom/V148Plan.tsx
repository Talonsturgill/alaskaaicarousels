import React from 'react';
import {EASE, clamp01, settle, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, lamp} from './V148Kit';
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

// s5-a: the NMFS official is already at the desk (E1), the plan held against her chest. On "artificial" a
// stamp lands across the fee notice; she does not move under it. On "project" she sets the plan down
// beside the notice. s5-b: close on that plan's project, "AI tools" lit on "AI"; the tilt is done first.
const V148Plan: React.FC<Props> = ({film, shot, frame}) => {
  if (shot.shot_id === 's5-a') {
    const artF = wf(film, 'l5', 'artificial');
    const projF = wf(film, 'l5', 'project');
    const st = clamp01((frame - (artF - sec(0.12))) / sec(0.12));
    const stS = 1.5 - 0.5 * settle(st);
    const set = landK(frame, projF, 0.4);
    const placed = frame >= projF;
    const back = fromK(frame, projF + sec(0.1), 0.4);
    const L = lamp(frame, {id: 'desk', px: 740, py: 240, len: 70, amp: 20, period: 3.4, r: 620, op: 0.24});
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <Desk />
        </svg>
        {L.glow}
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          {/* the fee notice and the stamp across it */}
          <g transform="translate(-16 0) rotate(-3 330 620)" opacity={0.95}>
            <rect x={130} y={350} width={400} height={560} fill="#C9D1D6" />
            <text x={156} y={420} fontFamily={SANS} fontSize={48} fontWeight={800} fill={C.ink}>FEE NOTICE</text>
            {Array.from({length: 12}).map((_, i) => <rect key={i} x={156} y={456 + i * 32} width={300 - ((i * 37) % 80)} height={13} fill="#a9b4bb" />)}
          </g>
          {st > 0 ? (
            <g transform={`translate(-16 0) translate(330 690) rotate(-8) scale(${stS}) translate(-330 -690)`} opacity={clamp01(st * 1.5)}>
              <rect x={140} y={556} width={380} height={258} fill="#0A1520" stroke={C.gold} strokeWidth={6} />
              {['ARTIFICIAL', 'INTELLIGENCE', 'NOT IN', 'THE NOTICE'].map((t, i) => (
                <text key={i} x={330} y={612 + i * 56} textAnchor="middle" fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.gold}>{t}</text>
              ))}
            </g>
          ) : null}
          {/* the plan page, set down on "project" */}
          {set > 0 ? (
            <g opacity={clamp01(set * 2.5)} transform={`translate(${(1 - settle(set)) * 120 - 14} ${(1 - settle(set)) * 140}) rotate(2 690 620)`}>
              <rect x={510} y={360} width={370} height={540} fill={C.paper} />
              <text x={530} y={420} fontFamily={MONO} fontSize={48} fontWeight={700} fill="#4b5964">NMFS</text>
              {['FINAL 2027', 'ANNUAL', 'DEPLOYMENT', 'PLAN'].map((t, i) => (
                <text key={i} x={530} y={490 + i * 56} fontFamily={SANS} fontSize={48} fontWeight={800} fill={C.ink}>{t}</text>
              ))}
              {Array.from({length: 5}).map((_, i) => <rect key={i} x={530} y={740 + i * 30} width={270 - ((i * 41) % 70)} height={12} fill="#c3ccd2" />)}
            </g>
          ) : null}
          <Fig id="nm" x={1084} y={1236} s={1.75} face={-1}
            pose={{tie: true, breath: frame, stance: 0.4, lean: 4 + 14 * set - 12 * back, head: -10 - 8 * set + 8 * back, turn: 0.5,
              rS: 64 + 30 * set - 70 * back, rE: 74 - 60 * set + 40 * back, lS: -6, lE: 12,
              item: placed ? 'none' : 'page', coat: '#121E2B'}} />
        </svg>
        {L.body}
      </div>
    );
  }
  // s5-b
  const aiF = wf(film, 'l5', 'AI');
  const monF = wf(film, 'l5', 'monitoring');
  const vidF = wf(film, 'l5', 'video');
  const hi = fromK(frame, aiF, 0.25);
  const br = fromK(frame, monF, 0.25);
  const tag = fromK(frame, vidF, 0.22);
  // the tilt runs from the cut and is finished well before "AI", so the highlight lands on a still page
  const tilt = EASE.standard(clamp01((frame - shot.from) / Math.max(1, aiF - sec(0.6) - shot.from)));
  const py = -56 * tilt;
  const LB = lamp(frame, {id: 'plan5b', px: 900, py: 0, len: 200, amp: 20, period: 3.4, r: 620, op: 0.7, page: true});
  const T = ['Scaling AI tools to', 'Modernize Data Collections', 'and Analytical Practices', 'of Electronic Monitoring', 'Videos'];
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Desk tone="#E2E7EA" />
        <g transform={`translate(0 ${py})`}>
          <rect x={126} y={310} width={768} height={860} fill={C.paper} />
          <text x={156} y={376} fontFamily={MONO} fontSize={48} fontWeight={700} fill="#4b5964">NMFS</text>
          <text x={156} y={444} fontFamily={SANS} fontSize={54} fontWeight={800} fill={C.ink}>FINAL 2027 ANNUAL</text>
          <text x={156} y={504} fontFamily={SANS} fontSize={54} fontWeight={800} fill={C.ink}>DEPLOYMENT PLAN</text>
          <line x1={156} y1={530} x2={864} y2={530} stroke={C.ink} strokeWidth={2} />
          <text x={156} y={618} fontFamily={MONO} fontSize={48} fontWeight={600} fill="#4b5964">EM PROJECTS, 2027</text>
          <rect x={156 + 186 - 6} y={694} width={(362 - 186 + 12) * hi} height={62} fill={C.gold} opacity={0.8} />
          {T.map((t, i) => (
            <text key={i} x={156} y={740 + i * 58} fontFamily={SANS} fontSize={48} fontWeight={700} fill={C.ink}>{t}</text>
          ))}
          {/* "Electronic Monitoring" spelled out as EM, on its words */}
          <g opacity={br}>
            <path d={`M${156 + 60} 924 L${156 + 60} 932 L${156 + 564} 932 L${156 + 564} 924`} fill="none" stroke="#1f5f8b" strokeWidth={4} />
            <text x={744} y={972} fontFamily={MONO} fontSize={48} fontWeight={800} fill="#1f5f8b">= EM</text>
          </g>
          <g opacity={tag} transform={`translate(0 ${(1 - tag) * 14})`}>
            <rect x={150} y={1010} width={720} height={140} fill={C.ink} />
            <text x={176} y={1066} fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.snow}>IN THE PLAN, EM IS</text>
            <text x={176} y={1124} fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.gold}>USUALLY VIDEO</text>
          </g>
        </g>
        {/* the reader's highlighter runs over "AI tools" on "AI", the sleeve out of the bottom right of frame */}
        {(() => {
          const arr = landK(frame, aiF - sec(0.04), 0.4) * (1 - fromK(frame, vidF + sec(0.2), 1.0, EASE.inOut));
          const hx = 940 + (336 - 940) * arr + 188 * hi + (frame >= monF ? 400 * br : 0), hy = 1260 + (742 - 1260) * arr + py + (frame >= monF ? 440 * br : 0);
          return (
            <g>
              <path d={`M${hx + 140} ${hy + 200} L${hx + 900} ${hy + 1100} L${hx + 1200} ${hy + 800} L${hx + 300} ${hy + 120} Z`} fill="#0E1A27" stroke={C.silver} strokeWidth={4} />
              <line x1={hx} y1={hy} x2={hx + 150} y2={hy + 170} stroke="#2B3A46" strokeWidth={26} strokeLinecap="round" />
              <line x1={hx} y1={hy} x2={hx + 20} y2={hy + 22} stroke={C.gold} strokeWidth={20} strokeLinecap="square" />
              <ellipse cx={hx + 190} cy={hy + 190} rx={80} ry={58} transform={`rotate(42 ${hx + 190} ${hy + 190})`} fill="#5B4A36" stroke={C.silver} strokeWidth={4} />
            </g>
          );
        })()}
      </svg>
      {LB.glow}
      {LB.body}
    </div>
  );
};
export default V148Plan;
