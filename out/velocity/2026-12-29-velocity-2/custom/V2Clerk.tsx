import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, lerp, push, slam, wf} from './V2Kit';
import {CLERK, Illo, Person, Stamp, Tag} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4a: at the city counter the clerk brings her stamp down on a DATA CENTER PERMIT form on "pause"; PAUSED prints
//      inside its border; on "permit" she slides it right onto the tray.
// s4b: closer on her: the ELECTRIC SERVICE REQUEST form; her stamp comes down on "power"; behind her a twelve-part
//      ring fills, the last part on "twelve", and 12 MONTHS seats.

const Office: React.FC<{frame: number; counterY: number}> = ({frame, counterY}) => (
  <g>
    <rect x={0} y={0} width={1080} height={1920} fill="#55615F" />
    {Array.from({length: 12}).map((_, i) => <rect key={i} x={0} y={i * 90} width={1080} height={3} fill="#000" opacity={0.06} />)}
    <rect x={40} y={330} width={260} height={300} fill="#2E3560" stroke="#D8D2C4" strokeWidth={12} />
    <rect x={46} y={500} width={248} height={124} fill="#1E2A2C" />
    {Array.from({length: 4}).map((_, i) => <rect key={i} x={60 + i * 58} y={548 + (i % 2) * 18} width={40} height={30} fill="#C65F4A" />)}
    {Array.from({length: 4}).map((_, i) => <rect key={`w${i}`} x={72 + i * 58} y={556 + (i % 2) * 18} width={14} height={12} fill={C.warm} />)}
    <path d="M170 330 L170 630 M40 480 L300 480" stroke="#D8D2C4" strokeWidth={8} />
    <rect x={0} y={0} width={1080} height={1920} fill="#FFE2A8" opacity={0.05 + 0.01 * Math.sin(frame / 30)} />
    {/* counter */}
    <rect x={-20} y={counterY} width={1120} height={1920 - counterY} fill="#7B5A3E" />
    <rect x={-20} y={counterY - 14} width={1120} height={22} fill="#9C7552" stroke="#0B0F16" strokeWidth={2} />
    {Array.from({length: 8}).map((_, i) => <line key={i} x1={-20} y1={counterY + 80 + i * 120} x2={1100} y2={counterY + 80 + i * 120} stroke="#5E4330" strokeWidth={4} />)}
  </g>
);

const Form: React.FC<{x: number; y: number; w: number; h: number; lines: string[]; size: number; stamp: {o: number; s: number}; dx?: number; sx?: number; sy?: number}> = ({x, y, w, h, lines, size, stamp, dx = 0, sx = 0.64, sy = 72}) => (
  <g transform={`translate(${dx} 0)`}>
    <rect x={x + 8} y={y + 10} width={w} height={h} fill="#000" opacity={0.28} />
    <rect x={x} y={y} width={w} height={h} fill={C.paper} stroke="#B8AE98" strokeWidth={2} />
    {lines.map((t, i) => <text key={i} x={x + 30} y={y + h - 26 - (lines.length - 1 - i) * size * 1.08} fontFamily={SANS} fontSize={size} fontWeight={800} fill={C.paperInk}>{t}</text>)}
    {[0, 1].map((i) => <rect key={`r${i}`} x={x + 30} y={y + 22 + i * 20} width={w - 60 - i * 90} height={8} fill="#B8C0C8" opacity={0.7} />)}
    <Stamp cx={x + w * sx} cy={y + sy} rot={-5} w={Math.min(330, w - 70)} h={100} text="PAUSED" size={70} o={stamp.o} s={stamp.s} />
  </g>
);

const V2Clerk: React.FC<Props> = ({film, shot, frame}) => {
  const close = shot.shot_id === 's4b';
  const out: React.ReactNode[] = [];
  if (!close) {
    const PX = 600, PY = 1290, PS = 1.28;
    const toFig = (x: number, y: number) => ({x: (x - PX) / PS, y: (y - PY) / PS});
    const pF = wf(film, 'l4', 'pause');
    const mF = wf(film, 'l4', 'permit');
    const F = {x: 236, y: 800, w: 470, h: 242};
    const contact = {x: F.x + F.w * 0.64, y: F.y + 46};
    const down = landK(frame, pF, 0.22, EASE.accel);
    const up = fromK(frame, pF + 3, 0.35);
    const lift = Math.max(0, 1 - down + up * 0.9);
    const wrist = {x: contact.x - 26 * PS + lift * 190, y: contact.y - 62 * PS - lift * 60};
    const slide = landK(frame, mF, 0.35, EASE.inOut);
    const st = slam(frame, pF);
    const pose = {
      right: {to: toFig(wrist.x, wrist.y), hand: 'grip' as const, item: 'stamp' as const, elbow: 'low' as const},
      left: {to: toFig(F.x + 30 + slide * 130, F.y + 20), hand: 'flat' as const, elbow: 'low' as const},
      lookX: 0, lookY: 0.9, smile: 0.1, brow: down > 0.5 ? 0.5 : 0.1,
    };
    out.push(
      <rect key="a0" x={0} y={0} width={1080} height={1920} fill="#55615F" />,
      <g key="a" transform={`${push(frame, shot.from, shot.dur, 0.04, 480, 990)} translate(0 90)`}>
        <Office frame={frame} counterY={840} />
        <rect x={760} y={900} width={260} height={180} fill="#4A4F58" stroke="#0B0F16" strokeWidth={3} />
        <rect x={776} y={916} width={228} height={150} fill="#353A43" />
        <Person x={PX} y={PY} s={PS} look={CLERK} pose={pose} frame={frame} id="clerk-a" legs={false} />
        <rect x={-20} y={826} width={1120} height={22} fill="#9C7552" stroke="#0B0F16" strokeWidth={2} />
        <rect x={-20} y={848} width={1120} height={1100} fill="#7B5A3E" />
        {Array.from({length: 8}).map((_, i) => <line key={i} x1={-20} y1={930 + i * 120} x2={1100} y2={930 + i * 120} stroke="#5E4330" strokeWidth={4} />)}
        <rect x={720} y={1080} width={300} height={40} fill="#3E434C" stroke="#0B0F16" strokeWidth={3} />
        {[0, 1].map((i) => <g key={'dr' + i}><rect x={140 + i * 420} y={1360} width={380} height={190} rx={10} fill="#6A4C33" stroke="#0B0F16" strokeWidth={3} /><rect x={290 + i * 420} y={1440} width={80} height={18} rx={9} fill="#C9A56B" stroke="#0B0F16" strokeWidth={2} /></g>)}
        <Form x={F.x} y={F.y} w={F.w} h={F.h} lines={['DATA CENTER', 'PERMIT']} size={52} stamp={st} dx={slide * 130} sy={46} />
        <Person x={PX} y={PY} s={PS} look={CLERK} pose={pose} frame={frame} id="clerk-a2" handsOnly />
      </g>,
    );
  } else {
    const PX = 580, PY = 1560, PS = 1.5;
    const toFig = (x: number, y: number) => ({x: (x - PX) / PS, y: (y - PY) / PS});
    const wF = wf(film, 'l4', 'power');
    const tF = wf(film, 'l4', 'twelve');
    const F = {x: 156, y: 940, w: 724, h: 196};
    const enter = fromK(frame, shot.from, 0.45, EASE.decel); // the form is still sliding in under her hand at the cut
    const fx = lerp(-30, 0, enter);
    const contact = {x: F.x + F.w * 0.6 + fx, y: F.y + 60};
    const down = landK(frame, wF, 0.22, EASE.accel);
    const up = fromK(frame, wF + 3, 0.35);
    const lift = Math.max(0, 1 - down + up * 0.8);
    // before the stamp the hand rises over the form; after it she sets the stamp down low to the right of the print,
    // so the stamp never crosses the ring or the MONTHS tag
    const pre = Math.max(0, 1 - down);
    const wrist = {x: contact.x - 26 * PS + pre * 110 + up * 290, y: contact.y - 62 * PS - pre * 70 + up * 50};
    const st = slam(frame, wF);
    const ring = landK(frame, tF, 0.7, EASE.inOut);
    const lab = fromK(frame, tF, 0.3);
    const pose = {
      right: {to: toFig(wrist.x, wrist.y), hand: 'grip' as const, item: 'stamp' as const, elbow: 'hang' as const},
      left: {to: toFig(F.x + 90 + fx, F.y + 16), hand: 'flat' as const, elbow: 'low' as const},
      lookX: 0, lookY: 0.9, smile: 0.1, brow: 0.3,
    };
    const RC = {x: 800, y: 500, r: 84};
    out.push(
      <g key="b" transform={push(frame, shot.from, shot.dur, 0.012, 774, 560)}>
        <Office frame={frame} counterY={946} />
        {/* the twelve-part ring on the wall: one part a month */}
        <circle cx={RC.x} cy={RC.y} r={RC.r + 22} fill="#2C3436" stroke="#0B0F16" strokeWidth={3} />
        {Array.from({length: 12}).map((_, i) => {
          const a0 = -Math.PI / 2 + (i / 12) * Math.PI * 2 + 0.04, a1 = -Math.PI / 2 + ((i + 1) / 12) * Math.PI * 2 - 0.04;
          const on = ring * 12 > i + 0.5 || ring >= 1;
          const p = (a: number, r: number) => `${RC.x + r * Math.cos(a)} ${RC.y + r * Math.sin(a)}`;
          return <path key={i} d={`M${p(a0, RC.r)} A ${RC.r} ${RC.r} 0 0 1 ${p(a1, RC.r)} L${p(a1, RC.r - 30)} A ${RC.r - 30} ${RC.r - 30} 0 0 0 ${p(a0, RC.r - 30)} Z`} fill={on ? C.gold : '#4A5356'} />;
        })}
        <Person x={PX} y={PY} s={PS} look={CLERK} pose={pose} frame={frame} id="clerk-b" legs={false} />
        <rect x={-20} y={932} width={1120} height={22} fill="#9C7552" stroke="#0B0F16" strokeWidth={2} />
        <rect x={-20} y={954} width={1120} height={1100} fill="#7B5A3E" />
        <g>
          {[0, 1].map((i) => <g key={'dr' + i}><rect x={140 + i * 420} y={1440} width={380} height={190} rx={10} fill="#6A4C33" stroke="#0B0F16" strokeWidth={3} /><rect x={290 + i * 420} y={1520} width={80} height={18} rx={9} fill="#C9A56B" stroke="#0B0F16" strokeWidth={2} /></g>)}
          <rect x={140} y={1680} width={800} height={30} rx={6} fill="#5E4330" />
        </g>
        {Array.from({length: 8}).map((_, i) => <line key={i} x1={-20} y1={1036 + i * 120} x2={1100} y2={990 + i * 120} stroke="#5E4330" strokeWidth={4} />)}
        <Form x={F.x} y={F.y} w={F.w} h={F.h} lines={['ELECTRIC SERVICE REQUEST']} size={48} stamp={st} dx={fx} sx={0.6} sy={60} />
        <Person x={PX} y={PY} s={PS} look={CLERK} pose={pose} frame={frame} id="clerk-b2" handsOnly />
      </g>,
      <g key="lab" opacity={lab} transform={`translate(0 ${(1 - lab) * 14})`}>
        <text x={RC.x} y={RC.y + 30} textAnchor="middle" fontFamily={SANS} fontSize={84} fontWeight={900} fill={C.gold}>12</text>
        <Tag x={RC.x} y={RC.y + RC.r + 84} text="MONTHS" size={56} color={C.gold} anchor="middle" />
      </g>,
    );
  }
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      {out}
      <Illo />
    </svg>
  );
};
export default V2Clerk;
