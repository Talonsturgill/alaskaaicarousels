import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, swingLight} from './V148Kit';
import {FindBar} from './V148Cover';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4-a, insert: the search from frame 0 runs. On "AI" the bar goes gold and the notice jumps to its one match,
// a footnote under a price table; what the letters stand for is still blank. The camera creeps to the blank.
const V148Find: React.FC<Props> = ({film, shot, frame}) => {
  const aiF = wf(film, 'l4', 'AI');
  const standsF = wf(film, 'l4', 'stands');
  const hot = fromK(frame, aiF, 0.15);
  const jump = landK(frame, aiF, 0.3, EASE.decel);
  const creep = EASE.standard(clamp01((frame - standsF) / Math.max(1, shot.from + shot.dur - standsF)));
  const s = 1 + 0.06 * creep;
  const py = 420 + 14 * (1 - jump); // the page settles a touch as the match lands
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: '#D9DFE3', overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: '420px 860px'}}>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          {/* the notice page, a price table, then its footnotes */}
          <g transform={`translate(0 ${py - 420})`}>
            <rect x={-40} y={380} width={1160} height={1700} fill={C.paper} />
            <text x={160} y={478} fontFamily={MONO} fontSize={30} fontWeight={700} fill={C.ink}>FEE NOTICE, TABLE 1</text>
            <line x1={160} y1={500} x2={860} y2={500} stroke={C.ink} strokeWidth={2} />
            {Array.from({length: 7}).map((_, i) => (
              <g key={i}>
                <rect x={160} y={526 + i * 40} width={180 + ((i * 53) % 90)} height={14} fill="#c3ccd2" />
                <rect x={760} y={526 + i * 40} width={70} height={14} fill="#c3ccd2" />
              </g>
            ))}
            <line x1={160} y1={820} x2={860} y2={820} stroke={C.ink} strokeWidth={1.5} />
            <rect x={160} y={846} width={420} height={12} fill="#d0d7dc" />
            {/* the footnote: the match */}
            <rect x={186} y={880} width={96} height={64} fill={hot > 0 ? C.gold : 'none'} opacity={hot} />
            <text x={196} y={930} fontFamily={MONO} fontSize={52} fontWeight={800} fill={C.ink}>AI</text>
            <text x={300} y={930} fontFamily={MONO} fontSize={52} fontWeight={800} fill={C.ink}>=</text>
            <line x1={350} y1={936} x2={800} y2={936} stroke={C.ink} strokeWidth={4} strokeDasharray="18 12" />
            <rect x={160} y={980} width={520} height={12} fill="#d0d7dc" />
          </g>
        </svg>
      </div>
      {swingLight(frame, {id: 'find', cx: 540, cy: 760, amp: 320, op: 0.5, color: '#7A5A2A', period: 2.4, blend: 'multiply'})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={0} y={0} width={1080} height={340} fill="#1B2733" />
        <FindBar frame={frame} hot={hot} result={hot > 0 ? '1 MATCH, FOOTNOTE' : '1 MATCH'} />
      </svg>
    </div>
  );
};
export default V148Find;
