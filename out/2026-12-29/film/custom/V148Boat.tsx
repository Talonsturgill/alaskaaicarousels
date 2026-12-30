import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, lamp} from './V148Kit';
import {Fig, Halibut, NightSea} from './V148Fig';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

/** The fee the buyer caught, carried as a card under the search bar: what the money pays for. */
const FeeCard: React.FC<{y?: number}> = ({y = 372}) => (
  <g>
    <rect x={124} y={y} width={330} height={84} fill="#0A1520" stroke={C.furn} strokeWidth={2} />
    <rect x={142} y={y + 20} width={62} height={44} fill={C.paper} />
    <path d={`M142 ${y + 20} L173 ${y + 44} L204 ${y + 20}`} fill="none" stroke="#8b979f" strokeWidth={2} />
    <text x={222} y={y + 60} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.gold}>2027 FEE</text>
  </g>
);

const Deck: React.FC<{frame: number; id: string; horizon: number; rail: number}> = ({frame, id, horizon, rail}) => (
  <>
    <NightSea frame={frame} horizon={horizon} id={id} top="#0B1A2C" low="#3E5F80" sea="#0E2234" line={0.4} />
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <path d={`M-40 ${rail} L1120 ${rail - 40} L1120 1920 L-40 1920 Z`} fill="#0C1620" />
      <path d={`M-40 ${rail} L1120 ${rail - 40}`} stroke={C.lip} strokeWidth={3} opacity={0.8} />
      <path d={`M-40 ${rail + 26} L1120 ${rail - 14}`} stroke={C.silver} strokeWidth={1.5} opacity={0.4} />
      {Array.from({length: 12}).map((_, i) => (
        <line key={i} x1={-40 + i * 110} y1={rail + 30 - i * 3.6} x2={-300 + i * 150} y2={1300} stroke={C.silver} strokeWidth={1} opacity={0.12} />
      ))}
    </svg>
  </>
);

const V148Boat: React.FC<Props> = ({film, shot, frame}) => {
  if (shot.shot_id === 's3-a') {
    // medium on the observer, kneeling at a measuring board on the deck with a halibut on it
    const paysF = wf(film, 'l3', 'pays');
    const obsF = wf(film, 'l3', 'observers');
    const line = EASE.inOut(clamp01((frame - (paysF - sec(0.3))) / sec(0.3)));
    const tag = landK(frame, paysF, 0.12);
    const act = landK(frame, obsF, 0.35);
    const creep = EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
    const L = lamp(frame, {id: 'obs', px: 300, py: 560, len: 130, amp: 20, period: 3.2, r: 560, op: 0.34});
    const tx = 124, ty = 644; // the OBSERVERS tag, under the fee card and clear of her
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
        <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${1.1 + 0.03 * creep}) rotate(${1.0 * Math.sin(frame / 24)}deg)`, transformOrigin: '520px 940px'}}>
          <Deck frame={frame} id="obs" horizon={820} rail={900} />
          <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
            {/* the mast and boom the deck light hangs from */}
            <rect x={150} y={440} width={22} height={480} fill="#13202B" stroke={C.lip} strokeWidth={1.5} />
          </svg>
          {L.glow}
          <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
            <g transform="translate(700 1080) scale(1.4) translate(-700 -1080)">
            {/* the measuring board on deck, with the fish laid along it */}
            <rect x={300} y={1004} width={470} height={46} fill="#C9B48E" stroke={C.lip} strokeWidth={2} />
            {Array.from({length: 24}).map((_, i) => (
              <line key={i} x1={312 + i * 19} y1={1004} x2={312 + i * 19} y2={i % 5 === 0 ? 1030 : 1018} stroke="#4A3A20" strokeWidth={2} />
            ))}
            <Halibut x={520} y={994 - 10 * act} s={0.5} rot={0} headed={false} />
            {/* the observer kneels at the board; on "observers" she slides the fish to the stop and reads its length */}
            <Fig id="obs1" x={820} y={1080} s={1.18} face={-1}
              pose={{hardhat: true, vest: '#C8A23A', breath: frame, kneel: 1, lean: 30 + 6 * act, head: -26 + 6 * act, turn: 0.5,
                rS: 70 + 14 * act + 5 * (1 - act) * Math.sin(frame / 3), rE: 10 - 6 * act, lS: 40 + 16 * act, lE: 40, item: 'tablet'}} />
            </g>
          </svg>
          {L.body}
        </div>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <FeeCard />
          {/* on "pays" the fee's gold line runs down to the observer, and her tag lands where it arrives */}
          {line > 0 ? (
            <path d={`M300 456 L300 ${456 + (ty - 80 - 456) * line}`} stroke={C.gold} strokeWidth={5} fill="none" />
          ) : null}
                    <g opacity={tag} transform={`translate(0 ${(1 - tag) * 10})`}>
            <rect x={tx} y={ty - 80} width={330} height={84} fill="#0A1520" stroke={C.gold} strokeWidth={3} />
            <text x={tx + 22} y={ty - 22} fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.snow}>OBSERVERS</text>
            <line x1={tx + 330} y1={ty - 40} x2={tx + 560} y2={ty + 40} stroke={C.gold} strokeWidth={3} />
          </g>
        </svg>
      </div>
    );
  }
  // s3-b, wide and high on the deck: the electronic monitoring camera on the wheelhouse goes live on "monitoring"
  const monF = wf(film, 'l3', 'monitoring');
  const live = landK(frame, monF, 0.3, EASE.decel);
  const blink = frame >= monF ? (Math.floor((frame - monF) / 15) % 2 === 0 ? 1 : 0.35) : 0;
  const drift = EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const part = landK(frame, wf(film, 'l3', 'partial'), 0.2);
  const L = lamp(frame, {id: 'em', px: 700, py: 640, len: 120, amp: 20, period: 3.0, r: 600, op: 0.3});
  const cx = 820, cy = 600; // the camera lens
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(1.1) translate(${-14 * drift}px, 0) rotate(${1.0 * Math.sin(frame / 24)}deg)`, transformOrigin: '540px 900px'}}>
        <Deck frame={frame} id="em" horizon={700} rail={820} />
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          {/* wheelhouse at the right, its boom out over the deck with the deck light and the camera */}
          <rect x={860} y={520} width={260} height={320} fill="#13202B" stroke={C.lip} strokeWidth={2} />
          <rect x={888} y={560} width={70} height={60} fill="#C9B48E" opacity={0.55} />
          <rect x={978} y={560} width={70} height={60} fill="#C9B48E" opacity={0.55} />
          <path d="M860 640 L760 640" stroke="#3A4A55" strokeWidth={8} />
          <path d="M860 590 L842 590" stroke="#3A4A55" strokeWidth={8} />
        </svg>
        {L.glow}
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          {/* the view cone: the camera's field over the sorting table */}
          <path d={`M${cx} ${cy} L${cx - 560 * live} ${cy + 470 * live} L${cx - 120 * live} ${cy + 490 * live} Z`} fill={C.snow} opacity={0.1 * live} />
          <path d={`M${cx} ${cy} L${cx - 560 * live} ${cy + 470 * live} M${cx} ${cy} L${cx - 120 * live} ${cy + 490 * live}`} stroke={C.lip} strokeWidth={2} opacity={0.6 * live} strokeDasharray="10 8" />
          {/* sorting table and the deckhand working the catch */}
          <rect x={250} y={1000} width={420} height={36} fill="#1A2731" stroke={C.lip} strokeWidth={2} />
          <rect x={270} y={1036} width={14} height={60} fill="#1A2731" />
          <rect x={636} y={1036} width={14} height={60} fill="#1A2731" />
          <Halibut x={390} y={990} s={0.32} rot={6} headed={false} />
          <Halibut x={540} y={994} s={0.3} rot={-8} headed={false} />
          <Halibut x={470} y={1012} s={0.28} rot={14} headed={false} />
          {/* the camera housing */}
          <g transform={`rotate(${-38} ${cx} ${cy})`}>
            <rect x={cx - 10} y={cy - 26} width={84} height={52} rx={8} fill="#1D2B36" stroke={C.lip} strokeWidth={3} />
            <rect x={cx - 26} y={cy - 18} width={18} height={36} rx={4} fill="#0A141F" stroke={C.lip} strokeWidth={2} />
          </g>
          <circle cx={cx + 30} cy={cy - 40} r={9} fill="#E03A2F" opacity={blink} />
        </svg>
        {L.body}
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <FeeCard />
        <path d="M454 414 L780 414 L780 560" stroke={C.gold} strokeWidth={5} fill="none" />
        <rect x={124} y={484} width={760} height={84} fill="#0A1520" opacity={0.92} />
        <text x={140} y={544} fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.snow}>ELECTRONIC MONITORING (EM)</text>
        <g opacity={part} transform={`translate(0 ${(1 - part) * 10})`}>
          <rect x={124} y={592} width={760} height={84} fill="#0A1520" stroke={C.gold} strokeWidth={3} opacity={0.94} />
          <text x={140} y={650} fontFamily={MONO} fontSize={42} fontWeight={800} fill={C.gold}>PARTIAL COVERAGE, FEE FUNDED</text>
        </g>
      </svg>
    </div>
  );
};
export default V148Boat;
