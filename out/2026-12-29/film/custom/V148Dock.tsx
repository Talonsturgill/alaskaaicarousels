import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, swingLight} from './V148Kit';
import {Fig, NightSea} from './V148Fig';
import {FindBar} from './V148Cover';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1-b, low angle on the dock: the two buyers the fee is invoiced to. The near one lifts the clipboard on
// "buyers"; the far one pins the 2027 price sheet to the post on "prices".
const V148Dock: React.FC<Props> = ({film, shot, frame}) => {
  const billedF = wf(film, 'l1', 'billed');
  const buyersF = wf(film, 'l1', 'buyers');
  const pricesF = wf(film, 'l1', 'prices');
  const lab = fromK(frame, billedF, 0.25);
  const lift = landK(frame, buyersF, 0.35);
  const reach = landK(frame, pricesF, 0.4);
  const pinned = frame >= pricesF;
  const push = EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const s = 1 + 0.05 * push;
  const H = 760; // horizon, low: the buyers stand tall against the sky
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: '540px 900px'}}>
        <NightSea frame={frame} horizon={H} id="dock" top="#0A1A30" low="#4A6F92" sea="#10263A" line={0.45} />
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          {/* dock deck in low perspective */}
          <path d={`M-40 1130 L1120 1130 L1120 1920 L-40 1920 Z`} fill="#0B141D" />
          <path d="M-40 1000 L1120 1000 L1120 1012 L-40 1012 Z" fill="#16222D" stroke={C.lip} strokeWidth={1.5} />
          <path d="M-40 1000 L1120 1000 L1120 1130 L-40 1130 Z" fill="#0E1822" opacity={0.9} />
          {/* piling and post with the price board */}
          <rect x={846} y={560} width={34} height={460} fill="#101C27" stroke={C.lip} strokeWidth={2} />
          <rect x={612} y={520} width={300} height={200} fill="#13202B" stroke={C.furn} strokeWidth={2} />
          {/* the far buyer pins the sheet */}
          <Fig id="b2" x={760} y={1040} s={1.28} face={-1}
            pose={{cap: true, head: 6 + 10 * reach, rS: 20 + 130 * reach, rE: 30 - 30 * reach, lS: -4, lE: 8, item: pinned ? 'none' : 'page'}} />
          {pinned ? (
            <g>
              <rect x={628} y={536} width={268} height={168} fill={C.paper} />
              <text x={648} y={586} fontFamily={MONO} fontSize={34} fontWeight={800} fill={C.ink}>2027</text>
              <text x={648} y={630} fontFamily={MONO} fontSize={30} fontWeight={700} fill={C.ink}>STANDARD</text>
              <text x={648} y={670} fontFamily={MONO} fontSize={30} fontWeight={700} fill={C.ink}>PRICES</text>
              <circle cx={762} cy={548} r={7} fill={C.gold} />
            </g>
          ) : null}
          {/* the near buyer: clipboard down, then lifted on "buyers" */}
          <Fig id="b1" x={300} y={1080} s={1.42} face={1}
            pose={{cap: true, head: -14 + 22 * lift, rS: 30 + 52 * lift, rE: 70 - 20 * lift, lS: -8, lE: 6, item: 'clipboard', lean: -3 + 3 * lift}} />
        </svg>
      </div>
      {swingLight(frame, {id: 'dock', cx: 540, cy: 900, amp: 300, op: 0.3})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <FindBar frame={frame} opacity={0.9} />
        <g opacity={lab} transform={`translate(0 ${(1 - lab) * 16})`}>
          <rect x={124} y={350} width={600} height={124} fill="#0A1520" opacity={0.92} />
          <text x={146} y={400} fontFamily={MONO} fontSize={34} fontWeight={600} fill={C.text2} letterSpacing={2}>INVOICED TO PROCESSORS</text>
          <text x={146} y={450} fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.snow} letterSpacing={2}>AND REGISTERED BUYERS</text>
        </g>
      </svg>
    </div>
  );
};
export default V148Dock;
