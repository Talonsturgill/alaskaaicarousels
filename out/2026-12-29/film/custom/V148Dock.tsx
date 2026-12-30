import React from 'react';
import {EASE, clamp01, sec, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, lamp} from './V148Kit';
import {Fig, NightSea} from './V148Fig';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1-b, low angle on a dusk dock: the buyers the fee is charged to. On "charged" the card lands; on "buyers"
// the near buyer turns from the rail and lifts his clipboard; on "twenty" the far buyer pins the fee's 2027
// notice to the post. A work lamp hangs from the davit on the piling and is the only light.
const V148Dock: React.FC<Props> = ({film, shot, frame}) => {
  const chF = wf(film, 'l1', 'charged');
  const buyersF = wf(film, 'l1', 'buyers');
  const twF = resolveAt({line: 'l1', word: 'twenty', occurrence: 1} as any, film.timing);
  const lab = landK(frame, chF, 0.22);
  const lift = landK(frame, buyersF, 0.4);
  const reach = landK(frame, twF, 0.45);
  const pinned = frame >= twF;
  // plan 5: on "fee" the near buyer lowers his clipboard and turns to the pinned notice, and the far buyer steps his arm
  // back down from the post: real motion in the hold, no camera shake
  const feeF = wf(film, 'l1', 'fee');
  const turn = landK(frame, feeF, 0.6);
  const back = fromK(frame, feeF, 0.7);
  const push = EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const s = 1 + 0.04 * push;
  const H = 780;
  const L = lamp(frame, {id: 'dock', px: 540, py: 400, len: 150, amp: 20, period: 3.0, r: 640, op: 0.34});
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: '540px 900px'}}>
        <NightSea frame={frame} horizon={H} id="dock" top="#0A1A30" low="#4A6F92" sea="#10263A" line={0.45} />
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <path d="M-40 1000 L1120 1000 L1120 1920 L-40 1920 Z" fill="#0B141D" />
          <path d="M-40 1000 L1120 1000" stroke={C.lip} strokeWidth={1.5} opacity={0.7} />
          {Array.from({length: 9}).map((_, i) => <line key={i} x1={-40 + i * 150} y1={1000} x2={-200 + i * 190} y2={1110} stroke={C.silver} strokeWidth={1} opacity={0.18} />)}
          {/* piling, davit arm for the lamp, and the notice board */}
          <rect x={846} y={440} width={34} height={580} fill="#101C27" stroke={C.lip} strokeWidth={2} />
          <rect x={600} y={560} width={290} height={230} fill="#13202B" stroke={C.furn} strokeWidth={2} />
          {/* a rail and bollard so the near buyer has something to lean on */}
          <rect x={60} y={900} width={22} height={100} fill="#13202B" stroke={C.lip} strokeWidth={1.5} />
          <line x1={20} y1={900} x2={520} y2={900} stroke={C.lip} strokeWidth={3} opacity={0.7} />
        </svg>
        {L.glow}
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          {/* the far buyer pins the notice on "twenty" */}
          <Fig id="b2" x={760} y={1050} s={1.24} face={-1}
            pose={{cap: true, breath: frame, stance: 0.5, lean: 4 - 10 * reach + 6 * back, head: 4 + 16 * reach - 12 * back, turn: 0.4,
              rS: 25 + 125 * reach - 145 * back, rE: 40 - 34 * reach + 14 * back, lS: -10 + 8 * reach, lE: 20, item: pinned ? 'none' : 'page'}} />
          {pinned ? (
            <g>
              <rect x={616} y={576} width={258} height={198} fill={C.paper} />
              <text x={630} y={640} fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.ink}>OBSERVER</text>
              <text x={630} y={692} fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.ink}>FEE</text>
              <text x={636} y={752} fontFamily={SANS} fontSize={56} fontWeight={800} fill="#7A5A10">2027</text>
              <circle cx={745} cy={590} r={8} fill={C.gold} />
            </g>
          ) : null}
          {/* the near buyer, leaning on the rail, turns and lifts his clipboard on "buyers" */}
          <Fig id="b1" x={300} y={1236} s={1.72} face={1}
            pose={{cap: true, breath: frame + 30, stance: 0.6, lean: 10 - 12 * lift + 8 * turn, head: -16 + 26 * lift - 18 * turn, turn: 0.7 * lift - 0.5 * turn,
              rS: 40 + 20 * lift - 30 * turn, rE: 70 + 30 * lift - 60 * turn, lS: 30 - 36 * lift, lE: 50 - 40 * lift, item: 'clipboard'}} />
        </svg>
        {L.body}
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <g opacity={lab} transform={`translate(0 ${(1 - lab) * -24})`}>
          <rect x={124} y={248} width={590} height={150} fill="#0A1520" opacity={0.94} />
          <text x={148} y={310} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.snow}>INVOICED TO BUYERS</text>
          <text x={148} y={370} fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.text2}>AND PROCESSORS</text>
        </g>
      </svg>
    </div>
  );
};
export default V148Dock;
