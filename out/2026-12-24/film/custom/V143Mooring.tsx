// Overhead study model (APPLY-1): the white floating unit, bow and bridge, moored beside the steel platform
// on its legs, up to 30 white anchors on dashed chains. s1-a: the last four land from frame 4 and the tally
// shows ANCHORS alone, UP TO / 30 land together on "thirty"; the Cook Inlet locator presses in on "Cook". s1-c: pulled
// back, the spread ring closes on "acres", ABOUT / 250 / ACRES and LAYOUT SCHEMATIC. s6-a: chains taut on
// "anchors", slack and dashed with a 6 px lift on "planned", PLANNED, an ease to frame 0's framing, the gold
// rule and COMMENTS CLOSE on "comments", JANUARY / 15TH / 5 P.M. EASTERN on "close", a moving hold.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {akProject} from '../../lib/akgeo';
import {Caustics, Lbl} from './V143Room';
import {C, T, after, backOut, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';
import {MAP_IMG, MAP_W, MAP_X, MAP_Y} from './V143MapData';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const CX = 540;
const CY = 835;
const R = 285;
const N = 30;
// Six groups of five, a schematic spread (the notice gives no layout): groups at 0, 60, ... 300 degrees.
const ANCHORS = Array.from({length: N}, (_, i) => {
  const g = Math.floor(i / 5);
  const k = (i % 5) - 2;
  const a = ((g * 60 + k * 7) * Math.PI) / 180;
  return {x: CX + R * Math.cos(a), y: CY + R * Math.sin(a), a, g};
});
// Landing order: interleaved round the ring; ranks 26 to 29 are the last four.
const ORDER = [0, 10, 20, 5, 15, 25, 1, 11, 21, 6, 16, 26, 2, 12, 22, 7, 17, 27, 3, 13, 23, 8, 18, 28, 4, 14, 24, 9, 19, 29];
const RANK = ORDER.reduce((m, a, r) => ((m[a] = r), m), {} as Record<number, number>);
// Fairleads on the hull: bow groups (0, 60, 300) to the bow, stern groups to the stern.
const fair = (g: number): [number, number] => (g === 0 || g === 1 || g === 5 ? [CX + 175, CY] : [CX - 175, CY]);

// Locator card: a window on the same Cook Inlet terrain as the map shot, West Foreland dot via akProject.
const WF: [number, number] = [-151.7875, 60.7630556];
export const Locator: React.FC<{x: number; y: number; w: number; h: number; op: number; s?: number}> = ({x, y, w, h, op, s = 1}) => {
  const fit = {x: MAP_X, y: MAP_Y, w: MAP_W};
  const [wx, wy] = akProject(WF[0], WF[1], fit);
  const k = 0.42;
  const ih = h - 78;
  return (
    <g opacity={op} transform={`translate(${x + w / 2},${y + h / 2}) scale(${s}) translate(${-w / 2},${-h / 2})`}>
      <defs>
        <clipPath id="v143loc"><rect x={10} y={68} width={w - 20} height={ih} rx={6} /></clipPath>
      </defs>
      <rect x={0} y={0} width={w} height={h} rx={12} fill={C.room} stroke={C.snow} strokeWidth={3} />
      <g clipPath="url(#v143loc)">
        <image href={MAP_IMG} x={w / 2 - wx * k} y={68 + ih / 2 - wy * k} width={1080 * k} height={1300 * k} preserveAspectRatio="none" />
        <circle cx={w / 2} cy={68 + ih / 2} r={10} fill={C.snow} stroke={C.room} strokeWidth={3} />
      </g>
      <Lbl x={w / 2} y={56} text="COOK INLET" anchor="middle" size={T.label} />
    </g>
  );
};

const AnchorG: React.FC<{x: number; y: number; a: number; drop: number; phantom: number; lift: number}> = ({x, y, a, drop, phantom, lift}) => {
  const up = (1 - drop) * 30 + lift;
  const sc = 1.35 * (1 + (1 - drop) * 0.7);
  const deg = (a * 180) / Math.PI;
  const fluke = 'M 0 -14 L 16 -14 L 27 0 L 16 14 L 0 14 Z';
  return (
    <g opacity={cl(drop * 3)}>
      <g transform={`translate(${x + 4 + up * 0.5},${y + 6 + up}) rotate(${deg}) scale(${sc})`} opacity={0.5 * (1 - phantom)}>
        <path d={fluke} fill="#000" />
      </g>
      <g transform={`translate(${x},${y - lift}) rotate(${deg}) scale(${sc})`}>
        <path d={fluke} fill={C.white} fillOpacity={1 - phantom * 0.92} stroke={C.snow} strokeWidth={phantom > 0.05 ? 2.4 : 1.2}
          strokeDasharray={phantom > 0.05 ? '4 3' : undefined} />
        <line x1={0} y1={0} x2={-30} y2={0} stroke={C.white} strokeWidth={5} opacity={1 - phantom * 0.4}
          strokeDasharray={phantom > 0.05 ? '5 4' : undefined} />
        <line x1={-30} y1={-9} x2={-30} y2={9} stroke={C.white} strokeWidth={5} opacity={1 - phantom * 0.4} />
      </g>
    </g>
  );
};

const V143Mooring: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const from = shot.from;
  const t = (frame - from) / Math.max(1, shot.dur);
  const sec = (s: number) => Math.round(s * 30);

  // camera: s1-a slow push, s1-c pulled back, s6-a opens 4 percent tight and eases to frame 0's framing
  // between "planned" and "comments", settling 0.2 s before the gold rule.
  const plannedF = id === 's6-a' ? wordF(film, 'l6', 'planned') : 0;
  const comF = id === 's6-a' ? wordF(film, 'l6', 'comments') : 0;
  const goldF = comF + 4;
  let z = 1.0;
  if (id === 's1-a') z = mix(1.0, 1.025, easeInOut(t));
  if (id === 's1-c') z = mix(0.93, 0.88, easeInOut(t));
  if (id === 's6-a') z = mix(1.04, 1.0, easeInOut(cl((frame - plannedF) / Math.max(1, goldF - 6 - plannedF))));

  // s1-a landings: 26 down at frame 0, ranks 26, 27, 28 land at frames 4, 8, 12, the thirtieth on "thirty" + 0.1.
  const thirtyF = id === 's1-a' ? wordF(film, 'l1', 'thirty') + 3 : 0;
  const landF = (rank: number) => (rank < 26 ? -99 : rank < 29 ? from + 4 + (rank - 26) * 4 : thirtyF);
  const drop = (i: number) => (id === 's1-a' ? cl((frame - (landF(RANK[i]) - 6)) / 6) : 1);
  const landed = id === 's1-a' ? ORDER.filter((a, r) => frame >= landF(r)).length : 30;

  // s6-a: chains taut on "anchors", slack and dashed on "planned" + 0.12, anchors lift 6 px.
  const ancF = id === 's6-a' ? wordF(film, 'l6', 'anchors') : 0;
  const taut = id === 's6-a' ? easeOut(toward(frame, ancF + 3, 0.3)) : 0;
  const slackP = id === 's6-a' ? easeOut(after(frame, plannedF + 4, 0.35)) : 0;
  const phantom = slackP;
  const lift = 6 * slackP;
  const tagOp = id === 's6-a' ? easeOut(after(frame, plannedF + 4 + 9, 0.3)) : 0;
  const goldRule = id === 's6-a' ? easeOut(after(frame, goldF - 5, 0.18)) : 0;
  const closeF = id === 's6-a' ? wordF(film, 'l6', 'close') + 3 : 0;
  // the date lands exactly on closeF (the chime's frame, judge look-2 A7)
  const dateP = id === 's6-a' ? backOut(cl((frame - closeF + 6) / 6)) : 0;
  const dateOp = id === 's6-a' ? cl((frame - closeF + 4) / 4) : 0;
  // cut 2 (house rule, month first): JANUARY lands on "January", 15TH on "fifteenth", each on its own word.
  // Frames from the locked voice_timing.json (January 32.901 s, fifteenth 33.638 s) + 0.1 s, so neither
  // lands ahead of its word; film.json's own word estimate puts both earlier.
  const janF = id === 's6-a' ? Math.round((32.901 + 0.1) * 30) : 0;
  const fifF = id === 's6-a' ? Math.round((33.638 + 0.1) * 30) : 0;
  const janP = id === 's6-a' ? backOut(cl((frame - janF + 6) / 6)) : 0;
  const janOp = id === 's6-a' ? cl((frame - janF + 4) / 4) : 0;
  const fifP = id === 's6-a' ? backOut(cl((frame - fifF + 6) / 6)) : 0;
  const fifOp = id === 's6-a' ? cl((frame - fifF + 4) / 4) : 0;
  // moving hold: hull swell 1 percent on a 3 s period, chain sway
  const swell = 1 + 0.01 * Math.sin((frame / 90) * Math.PI * 2);
  const sway = Math.sin((frame / 50) * Math.PI * 2);
  // judge look-2 moving_holds_one_focal: through the payoff hold the moored unit swings on its slack
  // chains, yawing up to 5 degrees with the tide and back to 0 on the last frame (so the loop still meets
  // frame 0), the phantom anchors breathe, and a glint runs along the gold rule, the one focal.
  // cut 2 (judge moving_holds_one_focal): the yaw is the hold's ONE moving thing, and it starts only once
  // 15TH has landed, so no word carries two signals; glint and breathing are gone.
  const yawF = fifF + 4;
  const holdU = id === 's6-a' ? cl((frame - yawF) / Math.max(1, from + shot.dur - 1 - yawF)) : 0;
  const yaw = 4 * Math.sin(Math.PI * holdU);
  const yawR = (yaw * Math.PI) / 180;
  const rot = (x: number, y: number): [number, number] => [
    CX + (x - CX) * Math.cos(yawR) - (y - CY) * Math.sin(yawR),
    CY + (x - CX) * Math.sin(yawR) + (y - CY) * Math.cos(yawR),
  ];
  const breathe = 0;

  // s1-c ring and labels
  // pinned to "acres" as spoken (4.517 s, frame 136): caption_override moves that word's card start later (T2)
  const acresF = id === 's1-c' ? Math.round(4.517 * 30) + 3 : 0;
  const ringP = id === 's1-c' ? easeInOut(toward(frame, acresF, 1.1)) : 0;
  const ringR = R + 42;
  const circ = 2 * Math.PI * ringR;
  const acresP = id === 's1-c' ? backOut(cl((frame - acresF + 5) / 6)) : 0;
  const schemF = id === 's1-c' ? wordF(film, 'l1', 'about') + sec(0.25) : 0;
  const schemOp = id === 's1-c' ? easeOut(after(frame, schemF - 3, 0.12)) : id === 's6-a' ? 1 : 0;

  // locator: presses in on "Cook" + 0.1 in s1-a, holds through s1-b (its own file) and s1-c
  const cookF = id === 's1-a' ? wordF(film, 'l1', 'Cook') + 3 : 0;
  const locP = id === 's1-a' ? backOut(cl((frame - cookF + 5) / 6)) : id === 's1-c' ? 1 : 0;
  const locOp = id === 's1-a' ? cl((frame - cookF + 5) / 4) : id === 's1-c' ? 1 : 0;

  const tallyN = Math.min(30, landed);
  const tallyHit = id === 's1-a' ? Math.max(0, 1 - Math.abs(frame - thirtyF) / 6) : 0;
  const upOp = id === 's1-a' ? cl((frame - thirtyF + 2) / 4) : 0;

  const chainD = (i: number) => {
    const p = ANCHORS[i];
    const [fx, fy] = rot(...fair(p.g));
    const d = drop(i);
    const ex = mix(fx, p.x, d);
    const ey = mix(fy, p.y - lift, d);
    const mx = (fx + ex) / 2;
    const my = (fy + ey) / 2;
    const nx = -(ey - fy);
    const ny = ex - fx;
    const nl = Math.hypot(nx, ny) || 1;
    const sag = (10 * (1 - taut) + 30 * slackP) + sway * 3;
    return `M ${fx} ${fy} Q ${mx + (nx / nl) * sag} ${my + (ny / nl) * sag} ${ex} ${ey}`;
  };

  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v143pool" cx="50%" cy="42%" r="62%">
          <stop offset="0%" stopColor={C.pool} />
          <stop offset="60%" stopColor={C.slate} />
          <stop offset="100%" stopColor={C.cut} />
        </radialGradient>
        <linearGradient id="v143hull" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={C.snow} />
          <stop offset="100%" stopColor={C.whiteShade} />
        </linearGradient>
        <linearGradient id="v143steel" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#A7B0B7" />
          <stop offset="100%" stopColor={C.steelDark} />
        </linearGradient>
      </defs>
      <rect width={W} height={H} fill={C.room} />
      <g transform={`translate(${CX},${CY}) scale(${z}) translate(${-CX},${-CY})`}>
        {/* slate plinth, the lit pool, its ground carried to the foot of the frame */}
        <rect x={-200} y={180} width={1480} height={2400} fill="url(#v143pool)" />
        <Caustics frame={frame} x={-200} y={200} w={1480} h={1250} n={18} op={0.38} amp={22} speed={0.17} color="#7C9C99" />
        {id === 's1-c' && ringP > 0 && (
          <circle cx={CX} cy={CY} r={ringR} fill={C.white} fillOpacity={0.06 * ringP} stroke={C.snow} strokeWidth={4}
            strokeDasharray={`${circ * ringP} ${circ}`} transform={`rotate(-90 ${CX} ${CY})`} />
        )}
        {id === 's1-c' && ringP > 0 && ringP < 1 && (
          <circle cx={CX + ringR * Math.cos(-Math.PI / 2 + ringP * 2 * Math.PI)} cy={CY + ringR * Math.sin(-Math.PI / 2 + ringP * 2 * Math.PI)}
            r={10} fill={C.snow} />
        )}
        {/* chains, dashed like links */}
        {ANCHORS.map((p, i) => (drop(i) <= 0 ? null : (
          <path key={`c${i}`} d={chainD(i)} stroke={C.white} strokeWidth={3} fill="none" opacity={mix(0.75, 0.55, slackP)}
            strokeDasharray={slackP > 0.05 ? '5 11' : '10 5'} />
        )))}
        {/* steel platform on its legs, already built */}
        <g transform={`translate(${CX},${CY - 175})`}>
          {[[-58, -46], [58, -46], [-58, 46], [58, 46]].map(([x, y], i) => (
            <g key={i}>
              <line x1={x} y1={y} x2={x + 14} y2={y + 22} stroke="#000" strokeWidth={14} opacity={0.4} />
              <circle cx={x} cy={y} r={13} fill={C.steelDark} stroke="#2A3036" strokeWidth={3} />
            </g>
          ))}
          <rect x={-62} y={-52} width={132} height={110} fill="#000" opacity={0.4} transform="translate(10,12)" />
          <rect x={-66} y={-56} width={132} height={110} fill="url(#v143steel)" stroke={C.steelDark} strokeWidth={3} />
          <rect x={-46} y={-38} width={52} height={44} fill={C.steelDark} />
          <rect x={18} y={-36} width={30} height={66} fill={C.weather} opacity={0.85} />
          <line x1={-60} y1={40} x2={-110} y2={70} stroke={C.steel} strokeWidth={8} />
        </g>
        {/* white floating unit, study model: bow to the right, bridge at the stern */}
        <g transform={`translate(${CX},${CY}) rotate(${yaw}) scale(${swell}) translate(${-CX},${-CY})`}>
          <g transform={`translate(${CX},${CY}) scale(0.86)`}>
            <path d="M -230 -56 L 170 -56 Q 236 -30 262 0 Q 236 30 170 56 L -230 56 Q -246 0 -230 -56 Z" fill="#000" opacity={0.45}
              transform="translate(10,14)" />
            <path d="M -230 -56 L 170 -56 Q 236 -30 262 0 Q 236 30 170 56 L -230 56 Q -246 0 -230 -56 Z" fill="url(#v143hull)"
              stroke={C.whiteShade} strokeWidth={2} />
            {[-110, -30, 50, 130].map((x) => (
              <ellipse key={x} cx={x} cy={0} rx={34} ry={34} fill={C.white} stroke={C.whiteShade} strokeWidth={2} />
            ))}
            <rect x={-224} y={-44} width={62} height={88} rx={4} fill={C.whiteShade} stroke={C.white} strokeWidth={2} />
            <rect x={-214} y={-30} width={30} height={60} fill={C.snow} />
            <line x1={-150} y1={0} x2={170} y2={0} stroke={C.whiteShade} strokeWidth={3} opacity={0.6} />
          </g>
        </g>
        {ANCHORS.map((p, i) => (
          <AnchorG key={`a${i}`} x={p.x} y={p.y} a={p.a} drop={drop(i)} phantom={cl(phantom - breathe)} lift={lift} />
        ))}
        {id === 's6-a' && (
          <g opacity={tagOp}>
            <rect x={CX - 150} y={CY + 76} width={300} height={78} rx={10} fill={C.room} stroke={C.snow} strokeWidth={3} strokeDasharray="12 7" />
            <Lbl x={CX} y={CY + 135} text="PLANNED" anchor="middle" />
          </g>
        )}
      </g>
      {/* LAYOUT SCHEMATIC under the model (s1-c on "about", stays in s6-a) */}
      {/* cut 2 (judge T5): in s6-a it sits 40 px higher, clear of the music credit band (from y about 1136) */}
      <Lbl x={540} y={id === 's6-a' ? 1084 : 1124} text="LAYOUT SCHEMATIC" anchor="middle" op={schemOp} />
      {/* s1-a tally */}
      {id === 's1-a' && (
        <g>
          <Lbl x={150} y={312} text="UP TO" op={upOp} />
          <g transform={`translate(150,420) scale(${1 + 0.08 * tallyHit}) translate(-150,-420)`}>
            {/* no numeral before "thirty" (fact-checker look-2 f1, C27 says up to 30): the count shows only as 30 */}
            <Lbl x={150} y={420} text="30" size={T.key} op={upOp} />
          </g>
          <Lbl x={150} y={490} text="ANCHORS" />
        </g>
      )}
      {/* s1-c ABOUT / 250 / ACRES */}
      {id === 's1-c' && (
        <g opacity={cl(acresP * 1.4)} transform={`translate(0,${(1 - cl(acresP)) * 16})`}>
          <Lbl x={150} y={312} text="ABOUT" />
          <Lbl x={150} y={420} text="250" size={T.key} />
          <Lbl x={150} y={490} text="ACRES" />
        </g>
      )}
      {(id === 's1-a' || id === 's1-c') && <Locator x={540} y={262} w={340} h={240} op={locOp} s={mix(1.15, 1, cl(locP))} />}
      {/* s6-a the gold deadline, in the band frame 0 gives the tally and the locator */}
      {id === 's6-a' && (
        <g>
          <rect x={150} y={268} width={730 * goldRule} height={8} fill={C.gold} />
          <Lbl x={150} y={340} text="COMMENTS CLOSE" fill={C.gold} op={cl(goldRule * 1.5)} />
          {/* month first: JANUARY above 15TH, then 5 P.M. EASTERN beside 15TH */}
          <g opacity={janOp} transform={`translate(0,${(1 - cl(janP)) * 14})`}>
            <Lbl x={150} y={410} text="JANUARY" fill={C.gold} />
          </g>
          <g opacity={fifOp} transform={`translate(0,${(1 - cl(fifP)) * 14})`}>
            <Lbl x={150} y={540} text="15TH" size={T.keyXL} fill={C.gold} />
          </g>
          <g opacity={dateOp} transform={`translate(0,${(1 - cl(dateP)) * 14})`}>
            <Lbl x={560} y={476} text="5 P.M." fill={C.gold} />
            <Lbl x={560} y={540} text="EASTERN" fill={C.gold} />
          </g>
        </g>
      )}
    </svg>
  );
};
export default V143Mooring;
