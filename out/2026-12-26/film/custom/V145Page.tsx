import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, MONOF, Room, at, lin, rise, stamp, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#E9E6DC';
const TXT = '#22272B';

// One printed line of the rule, with an optional highlighter sweep (0..1).
const Quote: React.FC<{x: number; y: number; lines: string[]; size: number; sweep: number; color: string}> = ({x, y, lines, size, sweep, color}) => {
  const lh = size * 1.42;
  const n = lines.length;
  return (
    <g>
      {lines.map((ln, i) => {
        const part = clamp01(sweep * n - i);
        const w = ln.length * size * 0.53;
        return (
          <g key={i}>
            <rect x={x - 8} y={y + i * lh - size * 0.95} width={(w + 16) * part} height={size * 1.25} fill={color} opacity={0.75} />
            <text x={x} y={y + i * lh} fontFamily={BODY} fontWeight={600} fontSize={size} fill={TXT}>{ln}</text>
          </g>
        );
      })}
    </g>
  );
};

const Bars: React.FC<{x: number; y: number; w: number; n: number; gap: number; seed: number}> = ({x, y, w, n, gap, seed}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const ww = w * (0.72 + 0.28 * Math.abs(Math.sin(seed * 7.1 + i * 2.3)));
      return <rect key={i} x={x} y={y + i * gap} width={i === n - 1 ? ww * 0.5 : ww} height={gap * 0.32} rx={3} fill="#B9B6AC" />;
    })}
  </g>
);

const V145Page: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const id = String(shot.shot_id);
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  let body: React.ReactNode = null;
  let cam = '';
  let over: React.ReactNode = null;

  const Header = (
    <g>
      <text x={110} y={130} fontFamily={MONOF} fontSize={26} letterSpacing={3} fill="#5E646A">DEPARTMENT OF THE INTERIOR</text>
      <rect x={110} y={150} width={860} height={4} fill={TXT} />
      <text x={110} y={225} fontFamily={DISP} fontWeight={650} fontSize={58} fill={TXT}>PROPOSED RULE</text>
    </g>
  );

  if (id.startsWith('s1')) {
    // close on the page: the 27 percent sentence highlighted gold on "says"
    const tS = at(film, 'l1', 'says');
    const sw = EASE.inOut(clamp01((f - (tS - sec(0.55))) / sec(0.55)));
    cam = `translate(540 640) rotate(${-3 + 1.2 * k}) scale(${1.12 + 0.05 * k}) translate(-540 -640)`;
    body = (
      <g>
        {Header}
        <Bars x={110} y={360} w={860} n={4} gap={52} seed={1} />
        <Quote x={110} y={620} size={46} sweep={sw} color={C.gold}
          lines={['only 27% of active drilling rigs', 'had received a SEMS audit in', 'the past 3 years']} />
        <Bars x={110} y={860} w={860} n={6} gap={52} seed={2} />
      </g>
    );
  } else if (id.startsWith('s3')) {
    // overhead on the whole page: the PROPOSED RULE stamp drops on "proposed"; the agency line marks on "require"
    const tP = at(film, 'l3', 'proposed');
    const tR = at(film, 'l3', 'require');
    const st = stamp(f, tP);
    const ag = rise(f, tR, 0.3);
    cam = `translate(540 660) rotate(${4 - 1.5 * k}) scale(${0.86 + 0.06 * EASE.inOut(k)}) translate(-540 -660)`;
    body = (
      <g>
        {Header}
        <g>
          <rect x={102} y={318} width={(560 + 16) * ag} height={50} fill={C.snow} stroke="#9AA6AF" strokeWidth={2} />
          <text x={110} y={355} fontFamily={MONOF} fontSize={30} fill={TXT}>BSEE AND MMA, INTERIOR</text>
        </g>
        <Bars x={110} y={430} w={860} n={14} gap={50} seed={3} />
        <g opacity={st.o} transform={`translate(560 760) rotate(-9) scale(${st.s}) translate(-560 -760)`}>
          <rect x={250} y={670} width={620} height={170} rx={14} fill="none" stroke={C.ink} strokeWidth={10} />
          <text x={560} y={785} textAnchor="middle" fontFamily={DISP} fontWeight={750} fontSize={84} letterSpacing={6} fill={C.ink}>PROPOSED</text>
        </g>
      </g>
    );
  } else {
    // s5b: close on the Arctic OCS clause, highlighted gold on "clause"
    const tC = at(film, 'l5', 'clause');
    const tE = at(film, 'l5', 'exploratory');
    const sw = EASE.inOut(clamp01((f - (tC - sec(0.5))) / sec(0.5)));
    const lab = rise(f, tE, 0.3);
    cam = `translate(540 640) rotate(${2 - k}) scale(${1.18 + 0.06 * k}) translate(-540 -640)`;
    body = (
      <g>
        {Header}
        <Bars x={110} y={360} w={860} n={4} gap={52} seed={5} />
        <Quote x={110} y={620} size={46} sweep={sw} color={C.gold}
          lines={['For exploratory drilling', 'operations taking place on', 'the Arctic OCS']} />
        <Bars x={110} y={860} w={860} n={6} gap={52} seed={6} />
      </g>
    );
    over = (
      <g opacity={lab} transform={`translate(0 ${16 * (1 - lab)})`}>
        <rect x={120} y={960} width={840} height={110} rx={12} fill="#0A141E" opacity={0.92} />
        <circle cx={190} cy={1015} r={26} fill="url(#v145gold)" filter="url(#v145glow)" />
        <text x={240} y={1033} fontFamily={BODY} fontWeight={700} fontSize={46} letterSpacing={3} fill={C.gold}>A SEPARATE AUDIT PROVISION</text>
      </g>
    );
  }

  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room />
      <g transform={cam}>
        <rect x={60} y={60} width={960} height={1200} fill={PAPER} filter="url(#v145shadow)" />
        <rect x={60} y={60} width={960} height={1200} fill="none" stroke="#CFCBBF" strokeWidth={2} />
        {body}
      </g>
      {over}
    </svg>
  );
};
export default V145Page;
