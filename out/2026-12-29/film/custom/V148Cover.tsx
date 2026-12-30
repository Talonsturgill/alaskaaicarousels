import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

export const CHAIN_DY = 80; // the chain plate sits 80 px lower on the cover and on the decode, same map origin

/** The search bar that carries the film's open question: one "AI" in the fee notice. */
export const FindBar: React.FC<{frame: number; where?: string; query?: string; result?: string; y?: number; opacity?: number; hot?: number}> = (
  {frame, where = 'FEE NOTICE', query = 'AI', result = '1 MATCH', y = 252, opacity = 1, hot = 0}) => {
  const caret = Math.floor(frame / 15) % 2 === 0;
  return (
    <g opacity={opacity}>
      <rect x={124} y={y} width={772} height={70} rx={35} fill="#0A1520" stroke={hot > 0 ? C.gold : C.furn} strokeWidth={2 + hot * 1.5} />
      <circle cx={166} cy={y + 33} r={13} fill="none" stroke={C.lip} strokeWidth={3.5} />
      <line x1={175} y1={y + 43} x2={186} y2={y + 54} stroke={C.lip} strokeWidth={4} strokeLinecap="round" />
      <text x={206} y={y + 46} fontFamily={MONO} fontSize={30} fontWeight={600} fill={C.text2} letterSpacing={1}>{where}</text>
      <rect x={206 + where.length * 18.4 + 14} y={y + 14} width={20 + query.length * 22} height={42} rx={6} fill={hot > 0 ? C.gold : '#1B2A36'} />
      <text x={206 + where.length * 18.4 + 24} y={y + 46} fontFamily={MONO} fontSize={32} fontWeight={800} fill={hot > 0 ? C.ink : C.snow}>{query}</text>
      {caret ? <rect x={206 + where.length * 18.4 + 38 + query.length * 22} y={y + 17} width={3} height={36} fill={C.lip} /> : null}
      <text x={870} y={y + 46} textAnchor="end" fontFamily={MONO} fontSize={30} fontWeight={700} fill={hot > 0 ? C.gold : C.lip} letterSpacing={1}>{result}</text>
    </g>
  );
};

/** Frame 0: the fee, its scale against the value, the chain under it unlabelled, the search bar above. */
export const CoverLayer: React.FC<{film: FilmData; frame: number; fill: number; push?: number}> = ({film, frame, fill, push = 0}) => {
  const s = 1 + push;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: CHAIN_DY, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: '540px 900px'}}>
        {plate('chain', frame, {cx: 700, cy: 840, key: 'cv'})}
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={0} y={0} width={1080} height={1920} fill="url(#cvfade)" />
        <defs>
          <linearGradient id="cvfade" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={C.plate} stopOpacity={0.85} />
            <stop offset="0.42" stopColor={C.plate} stopOpacity={0.35} />
            <stop offset="0.6" stopColor={C.plate} stopOpacity={0} />
          </linearGradient>
        </defs>
        <FindBar frame={frame} />
        <text x={126} y={410} fontFamily={MONO} fontSize={34} fontWeight={600} fill={C.text2} letterSpacing={3}>OBSERVER FEE, 2027</text>
        <text x={118} y={612} fontFamily={SANS} fontSize={232} fontWeight={800} fill={C.text} letterSpacing={-6}>1.65</text>
        <text x={124} y={716} fontFamily={SANS} fontSize={96} fontWeight={700} fill={C.text} letterSpacing={2}>PERCENT</text>
        {/* the value bar: the whole ex-vessel value, with the fee's 1.65 percent of it filled gold, to scale */}
        <rect x={126} y={756} width={764} height={44} fill="#0A1520" stroke={C.silver} strokeWidth={2} />
        {Array.from({length: 19}).map((_, i) => (
          <line key={i} x1={126 + (i + 1) * 38.2} y1={790} x2={126 + (i + 1) * 38.2} y2={800} stroke={C.furn} strokeWidth={1.5} />
        ))}
        <rect x={127} y={757} width={Math.max(0, 762 * 0.0165 * fill)} height={42} fill={C.gold} />
        {fill > 0.98 ? <line x1={127 + 12.6} y1={744} x2={127 + 12.6} y2={812} stroke={C.gold} strokeWidth={2} /> : null}
        <text x={126} y={856} fontFamily={MONO} fontSize={34} fontWeight={600} fill={C.silver} letterSpacing={2}>OF EX-VESSEL VALUE</text>
      </svg>
    </div>
  );
};

const V148Cover: React.FC<Props> = ({film, shot, frame}) => {
  // the gold sliver fills to exactly 1.65 percent of the bar as "percent" is said
  const fill = landK(frame, wf(film, 'l1', 'percent', -0.1), 0.45, EASE.decel);
  const push = 0.015 * EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  return <CoverLayer film={film} frame={frame} fill={fill} push={push} />;
};
export default V148Cover;
