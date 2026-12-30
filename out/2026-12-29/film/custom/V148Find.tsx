import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, lamp} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const ANS1 = 'ALEUTIAN ISLANDS';
const ANS2 = 'SUBAREA';

// s4-a, the turn, seen from overhead: the fee's own notice on the desk. One signal per word: on "Yet" the notice
// lands on the desk; on "only" a hand runs its pencil down past the price table to the footnote; on "AI" the pencil
// taps the letters and they light gold; on "Aleutian" the blank fills. The footnote echoes frame 0's AI = ?.
const V148Find: React.FC<Props> = ({film, shot, frame}) => {
  const yetF = wf(film, 'l4', 'Yet');
  const onlyF = wf(film, 'l4', 'only');
  const aiF = wf(film, 'l4', 'AI');
  const aleF = wf(film, 'l4', 'Aleutian');
  const drop = landK(frame, yetF, 0.45, EASE.decel); // the drop starts at the cut and lands on "Yet"
  const jump = landK(frame, onlyF, 0.35, EASE.inOut);
  const tap = landK(frame, aiF, 0.12);
  const hot = fromK(frame, aiF, 0.12);
  const n1 = Math.round(ANS1.length * clamp01((frame - (aleF - sec(0.05))) / sec(0.22)));
  const n2 = Math.round(ANS2.length * clamp01((frame - (aleF + sec(0.12))) / sec(0.12)));
  const scroll = -330 * jump;          // the page is pulled up the desk so its footnotes sit under the hand
  const ps = 1.08 - 0.08 * drop;       // the notice drops onto the desk
  // the pencil tip: resting by the table, then down to the footnote on "only", a small tap on "AI"
  // from "Yet" to "only" the pencil reads along the price table, a row at a time; on "only" it drops to the footnote;
  // after "Aleutian" the hand draws back so the whole answer shows
  const u = clamp01((frame - yetF) / Math.max(1, onlyF - sec(0.35) - yetF)) * 4;
  const row = Math.min(3, Math.floor(u)), fr = u >= 4 ? 1 : u - Math.floor(u);
  const px0 = 300 + 420 * EASE.inOut(fr), py0 = 520 + row * 40;
  // after the tap the pencil runs along the blank while the voice says "stands for the", ahead of the answer
  const along = clamp01((frame - (aiF + sec(0.25))) / Math.max(1, aleF - sec(0.1) - (aiF + sec(0.25))));
  const px1 = 300 + 430 * EASE.inOut(along), py1 = 700 + 8 * along;
  const away = fromK(frame, aleF + sec(0.3), 1.2, EASE.inOut);
  const tx = px0 + (px1 - px0) * jump + 420 * away, ty = py0 + (py1 - py0) * jump + 14 * Math.sin(Math.PI * tap) * (tap < 1 ? 1 : 0) + 380 * away;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: '#2A2016', overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        {/* the desk top, wood grain running across, light from the top left */}
        {Array.from({length: 40}).map((_, i) => (
          <line key={i} x1={-40} y1={i * 50 + 10} x2={1120} y2={i * 50 + 30} stroke="#3A2C1E" strokeWidth={6} opacity={0.5} />
        ))}
        <defs>
          <radialGradient id="dsk" cx={300} cy={300} r={1500} gradientUnits="userSpaceOnUse">
            <stop offset={0} stopColor="#FFE2A8" stopOpacity={0.16} />
            <stop offset={1} stopColor="#000" stopOpacity={0.45} />
          </radialGradient>
          <clipPath id="pg"><rect x={96} y={300} width={888} height={820} /></clipPath>
        </defs>
        <g opacity={drop} transform={`translate(540 760) rotate(-3) scale(${ps}) translate(-540 -760)`}>
          <rect x={110} y={314} width={888} height={820} fill="#000" opacity={0.35} />
          <rect x={96} y={300} width={888} height={820} fill={C.paper} />
          <g clipPath="url(#pg)">
            <g transform={`translate(0 ${scroll})`}>
              <text x={150} y={420} fontFamily={SANS} fontSize={72} fontWeight={800} fill={C.ink}>FEE NOTICE</text>
              <line x1={150} y1={450} x2={880} y2={450} stroke={C.ink} strokeWidth={3} />
              {Array.from({length: 10}).map((_, i) => (
                <g key={i}>
                  <rect x={150} y={490 + i * 40} width={200 + ((i * 53) % 110)} height={16} fill="#c3ccd2" />
                  <rect x={760} y={490 + i * 40} width={100} height={16} fill="#c3ccd2" />
                </g>
              ))}
              <line x1={150} y1={910} x2={880} y2={910} stroke={C.ink} strokeWidth={1.5} />
              {/* the footnote: the only place the letters appear */}
              <rect x={140} y={944} width={128} height={84} rx={6} fill={C.gold} opacity={hot} />
              <text x={154} y={1008} fontFamily={MONO} fontSize={72} fontWeight={800} fill={C.ink}>AI</text>
              <text x={290} y={1008} fontFamily={MONO} fontSize={72} fontWeight={800} fill={C.ink}>=</text>
              {n1 === 0 ? <line x1={350} y1={1014} x2={860} y2={1014} stroke={C.ink} strokeWidth={4} strokeDasharray="18 12" /> : null}
              <text x={350} y={1004} fontFamily={MONO} fontSize={56} fontWeight={800} fill={C.ink}>{ANS1.slice(0, n1)}</text>
              <text x={350} y={1074} fontFamily={MONO} fontSize={56} fontWeight={800} fill={C.ink}>{ANS2.slice(0, n2)}</text>
              <rect x={150} y={1110} width={520} height={14} fill="#d0d7dc" />
              <rect x={150} y={1142} width={420} height={14} fill="#d0d7dc" />
            </g>
          </g>
        </g>
        <rect x={0} y={0} width={1080} height={1920} fill="url(#dsk)" />
        {/* the reader's hand and pencil, the sleeve running out of the bottom right of the desk */}
        <g opacity={drop}>
          <path d={`M${tx + 150} ${ty + 210} L${tx + 420} ${ty + 520} L${tx + 1100} ${ty + 1300} L${tx + 1300} ${ty + 900} L${tx + 330} ${ty + 150} Z`} fill="#0E1A27" stroke={C.silver} strokeWidth={4} />
          <line x1={tx} y1={ty} x2={tx + 170} y2={ty + 190} stroke="#E0B23A" strokeWidth={18} strokeLinecap="round" />
          <line x1={tx} y1={ty} x2={tx + 22} y2={ty + 25} stroke="#3A2C1E" strokeWidth={14} strokeLinecap="round" />
          <ellipse cx={tx + 200} cy={ty + 200} rx={78} ry={56} transform={`rotate(42 ${tx + 200} ${ty + 200})`} fill="#5B4A36" stroke={C.silver} strokeWidth={4} />
          <ellipse cx={tx + 120} cy={ty + 150} rx={34} ry={20} transform={`rotate(48 ${tx + 120} ${ty + 150})`} fill="#5B4A36" stroke={C.silver} strokeWidth={3} />
        </g>
      </svg>
    </div>
  );
};
export default V148Find;
