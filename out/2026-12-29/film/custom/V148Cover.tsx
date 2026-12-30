import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

export const CHAIN_DY = 80; // the chain plate sits 80 px lower on the cover and on the decode, same map origin

/** The search bar that carries the film's open question: what "AI" means in the fee notice (one meaning, no count). */
export const FindBar: React.FC<{frame: number; where?: string; query?: string; result?: string; y?: number; opacity?: number; hot?: number}> = (
  {frame, where = 'FEE NOTICE', query = 'AI', result = '1 MEANING', y = 252, opacity = 1, hot = 0}) => {
  const caret = Math.floor(frame / 15) % 2 === 0;
  // 48 px mono, 28.9 px a character: FEE NOTICE 289, the AI chip 96, 1 MEANING 260, all inside x 124 to 896
  const qx = 200 + where.length * 28.9 + 12;
  return (
    <g opacity={opacity}>
      <rect x={124} y={y} width={772} height={88} rx={44} fill="#0A1520" stroke={hot > 0 ? C.gold : C.furn} strokeWidth={2 + hot * 1.5} />
      <circle cx={160} cy={y + 41} r={13} fill="none" stroke={C.lip} strokeWidth={3.5} />
      <line x1={169} y1={y + 51} x2={180} y2={y + 62} stroke={C.lip} strokeWidth={4} strokeLinecap="round" />
      <text x={198} y={y + 60} fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.text2}>{where}</text>
      <rect x={qx} y={y + 14} width={18 + query.length * 30} height={60} rx={7} fill={hot > 0 ? C.gold : '#1B2A36'} />
      <text x={qx + 9} y={y + 61} fontFamily={MONO} fontSize={50} fontWeight={800} fill={hot > 0 ? C.ink : C.snow}>{query}</text>
      {caret ? <rect x={qx + 22 + query.length * 30} y={y + 20} width={3} height={48} fill={C.lip} /> : null}
      <text x={876} y={y + 60} textAnchor="end" fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.lip}>{result}</text>
    </g>
  );
};

/** Frame 0: the film's question in large type (in the fee notice, AI = ?), a magnifier sweeping in to rest on the
 *  letters, and the fee as a number drawn to scale against the value it is taken from. The chain lies unlabelled below. */
export const CoverLayer: React.FC<{film: FilmData; frame: number; fill: number; lens?: number; push?: number}> = ({film, frame, fill, lens = 1, push = 0}) => {
  const s = 1 + push;
  // the magnifier: frame 0 it hangs at the right edge of the question, by 0.8 s it rests over the letters AI
  const lx = 860 + (262 - 860) * lens, ly = 470 + (456 - 470) * lens;
  const qm = Math.floor(frame / 12) % 2 === 0 ? 1 : 0.55;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: CHAIN_DY, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: '540px 900px'}}>
        {plate('chain', frame, {cx: 700, cy: 840, key: 'cv'})}
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="cvfade" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={C.plate} stopOpacity={0.92} />
            <stop offset="0.5" stopColor={C.plate} stopOpacity={0.6} />
            <stop offset="0.66" stopColor={C.plate} stopOpacity={0} />
          </linearGradient>
        </defs>
        <rect x={0} y={0} width={1080} height={1920} fill="url(#cvfade)" />
        <text x={126} y={318} fontFamily={MONO} fontSize={52} fontWeight={700} fill={C.snow}>IN THE FEE NOTICE,</text>
        <text x={120} y={520} fontFamily={SANS} fontSize={210} fontWeight={800} fill={C.gold} letterSpacing={-4}>AI</text>
        <text x={430} y={520} fontFamily={SANS} fontSize={210} fontWeight={800} fill={C.snow}>=</text>
        <text x={630} y={520} fontFamily={SANS} fontSize={210} fontWeight={800} fill={C.snow} opacity={qm}>?</text>
        {/* the magnifier, large, moving in the first second */}
        <g opacity={0.98}>
          <line x1={lx + 84} y1={ly + 84} x2={lx + 170} y2={ly + 170} stroke="#5B4A36" strokeWidth={30} strokeLinecap="round" />
          <circle cx={lx} cy={ly} r={116} fill="#FFFFFF" fillOpacity={0.06} stroke={C.lip} strokeWidth={12} />
          <path d={`M${lx - 80} ${ly - 60} A100 100 0 0 1 ${lx - 30} ${ly - 100}`} stroke={C.snow} strokeWidth={6} fill="none" opacity={0.5} />
        </g>
        <text x={126} y={712} fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.text2}>OBSERVER FEE, 2027</text>
        <text x={118} y={880} fontFamily={SANS} fontSize={180} fontWeight={800} fill={C.text} letterSpacing={-5}>1.65</text>
        <text x={560} y={880} fontFamily={SANS} fontSize={64} fontWeight={800} fill={C.text}>PERCENT</text>
        {/* the value bar: the whole ex-vessel value, with the fee's 1.65 percent of it filled gold, to scale */}
        <rect x={126} y={910} width={764} height={44} fill="#0A1520" stroke={C.silver} strokeWidth={2} />
        {Array.from({length: 19}).map((_, i) => (
          <line key={i} x1={126 + (i + 1) * 38.2} y1={944} x2={126 + (i + 1) * 38.2} y2={954} stroke={C.furn} strokeWidth={1.5} />
        ))}
        <rect x={127} y={911} width={Math.max(0, 762 * 0.0165 * fill)} height={42} fill={C.gold} />
        {fill > 0.98 ? <line x1={127 + 12.6} y1={896} x2={127 + 12.6} y2={968} stroke={C.gold} strokeWidth={3} /> : null}
        <text x={126} y={1020} fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.silver}>OF EX-VESSEL VALUE</text>
      </svg>
    </div>
  );
};

const V148Cover: React.FC<Props> = ({film, shot, frame}) => {
  // the magnifier sweeps onto the letters AI in the first 0.8 s; the gold sliver fills to 1.65 percent on "percent"
  const lens = EASE.decel(clamp01((frame - shot.from) / 24));
  const fill = landK(frame, wf(film, 'l1', 'percent', -0.1), 0.45, EASE.decel);
  const push = 0.015 * EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  return <CoverLayer film={film} frame={frame} fill={fill} lens={lens} push={push} />;
};
export default V148Cover;
