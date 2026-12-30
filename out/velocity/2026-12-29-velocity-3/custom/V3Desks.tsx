import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, push, wf} from './V3Kit';
import {Ground, Holder, Illo, PlaceName, Room, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2a: the six carry their raised cards across the cut and lower them onto their desks on California ground;
//      the paper's baseline sits the same test at the front desk. The wall calendar flips from 2018 to
//      2019 TO 2026 on "later"; the pencils write on "quakes".
const Desk: React.FC<{x: number; y: number; s: number; write: number; id: string}> = ({x, y, s, write, id}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-58} y={-64} width={116} height={14} fill="#6B5233" />
    <line x1={-48} y1={-50} x2={-48} y2={6} stroke="#4A3922" strokeWidth={8} />
    <line x1={48} y1={-50} x2={48} y2={6} stroke="#4A3922" strokeWidth={8} />
    <rect x={-32} y={-72} width={64} height={10} fill={C.paper} />
    <clipPath id={`sc-${id}`}><rect x={-30} y={-74} width={60 * write} height={14} /></clipPath>
    <path d="M-28 -67 L-20 -70 L-12 -65 L-4 -70 L4 -65 L12 -70 L20 -65 L28 -69" stroke={C.ink} strokeWidth={2.5} fill="none" clipPath={`url(#sc-${id})`} />
    <line x1={-30 + 60 * write} y1={-70} x2={-18 + 60 * write} y2={-96} stroke="#E8C14A" strokeWidth={5} strokeLinecap="round" opacity={write > 0 && write < 1 ? 1 : 0.7} />
  </g>
);

const BACK = [{x: 220, nn: false}, {x: 390, nn: false}, {x: 560, nn: false}, {x: 730, nn: false}];
const FRONT = [{x: 230, nn: true}, {x: 470, nn: true}];
const BASEX = 770;

const V3Desks: React.FC<Props> = ({film, shot, frame}) => {
  const lF = wf(film, 'l2', 'later');
  const qF = wf(film, 'l2', 'quakes');
  const flip = landK(frame, lF, 0.35, EASE.inOut);
  const write = fromK(frame, qF, 0.6);
  const lower = EASE.inOut(clamp01((frame - shot.from) / 12));
  const tagK = fromK(frame, shot.from + 14, 0.3);
  const person = (x: number, y: number, s: number, nn: boolean, i: number) => (
    <g key={`p${i}`}>
      <Holder id={`d${i}`} x={x - 6 * s} y={y} s={s} nn={nn} seated up={0.95 * (1 - lower)} sign={lower < 1 ? 'card' : 'none'} fill={1}
        head={10 * write} bob={Math.sin(frame / 8 + i) * 1.5} />
      <Desk x={x} y={y} s={s} write={write * (0.75 + 0.04 * i)} id={`k${i}`} />
    </g>
  );
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id="s2a" warm />
        <g transform={push(frame, shot.from, shot.dur, 0.03, 510, 900)}>
          <Ground ak={false} frame={frame} id="s2a" top={820} depth={235} label={false} />
          {BACK.map((p, i) => person(p.x, 870, 1.15, p.nn, i))}
          {FRONT.map((p, i) => person(p.x, 1040, 1.75, p.nn, i + 4))}
          <Holder id="base" x={BASEX - 10} y={1040} s={1.75} seated tone="#8C969E" sign="none" head={6 * write} bob={Math.sin(frame / 10) * 1.5} />
          <Desk x={BASEX} y={1040} s={1.75} write={write * 0.9} id="kb" />
        </g>
        {/* wall calendar */}
        <g transform="translate(510 440)">
          <rect x={-330} y={-100} width={660} height={190} rx={12} fill={C.paper} stroke={C.ink} strokeWidth={4} />
          <rect x={-330} y={-100} width={660} height={44} rx={12} fill={C.red} />
          <circle cx={-200} cy={-100} r={10} fill={C.ink} />
          <circle cx={200} cy={-100} r={10} fill={C.ink} />
          <g transform={`translate(0 20) scale(1 ${Math.abs(1 - 2 * flip)}) translate(0 -20)`}>
            {flip < 0.5 ? (
              <text x={-150} y={50} textLength={300} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={100} fontWeight={800} fill={C.ink}>2018</text>
            ) : (
              <text x={-290} y={48} textLength={580} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={88} fontWeight={800} fill={C.ink}>2019 TO 2026</text>
            )}
          </g>
        </g>
        <g opacity={tagK}>
          <line x1={BASEX + 60} y1={622} x2={BASEX + 30} y2={745} stroke="#DDE3E8" strokeWidth={5} />
          <Tag x={BASEX} y={604} text="PAPER'S BASELINE" size={48} anchor="middle" color="#DDE3E8" />
        </g>
        <PlaceName ak={false} />
        <Illo />
      </svg>
    </div>
  );
};
export default V3Desks;
