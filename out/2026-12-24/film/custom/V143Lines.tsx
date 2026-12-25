// The six existing steel lines (APPLY-1). s4-a: a section that tilts down on "So" from the s3-a topsides
// along the legs to the seabed; BUILT on "existing"; three subsea strokes brighten in sequence, peaking on
// "pipelines" + 0.25; THREE SUBSEA / ABOUT / 2 MI on "under". s4-b: an overhead plan of the landfall, the
// three lit subsea strokes meet a tie in block, and on "ashore" + 0.07 three separate onshore strokes
// brighten inland past a 24 px break; THREE / ONSHORE / ABOUT / 1.7 MI inside x 520 to 860.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Caustics, Lbl, Motes} from './V143Room';
import {Sea, Topsides, WL} from './V143Platform';
import {C, T, after, backOut, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const BED = 1660; // seabed in section coordinates
// Built lines are steel, the film's own code (judge look-2 sound_off_ease): they light from unlit to the
// C.steel token #8C969E, never to white, which means planned.
const UNLIT = '#2A3239';
const LIT = C.steel;
const strokeCol = (k: number) => {
  const a = [0x2a, 0x32, 0x39];
  const b = [0x8c, 0x96, 0x9e];
  return `rgb(${a.map((v, i) => Math.round(v + (b[i] - v) * k)).join(',')})`;
};

const Section: React.FC<{film: FilmData; shot: NShot; frame: number}> = ({film, shot, frame}) => {
  const soF = wordF(film, 'l4', 'So');
  const peakF = wordF(film, 'l4', 'pipelines') + 8;
  const exF = wordF(film, 'l4', 'existing') + 4;
  const underF = wordF(film, 'l4', 'under') + 4;
  const tilt = easeInOut(cl((frame - shot.from) / Math.max(1, peakF - 6 - shot.from)));
  const oy = mix(0, 820, tilt);
  const lit = (k: number) => easeOut(cl((frame - (peakF - (2 - k) * 6 - 5)) / 5));
  const builtP = backOut(cl((frame - exF + 5) / 6));
  const subP = backOut(cl((frame - underF + 5) / 6));
  return (
    <g>
      <g transform={`translate(0,${-oy})`}>
        <Sea frame={frame} top={WL} />
        <Motes frame={frame} x={0} y={WL + 60} w={W} h={BED - WL - 80} n={30} op={0.2} />
        {/* legs to the seabed, steel */}
        {[250, 330, 470, 550].map((x) => (
          <line key={x} x1={x} y1={WL} x2={x + (x < 400 ? -60 : 60)} y2={BED} stroke={C.steel} strokeWidth={14} />
        ))}
        {[0, 1, 2, 3].map((i) => (
          <line key={`x${i}`} x1={240 - i * 12} y1={WL + 120 + i * 200} x2={560 + i * 12} y2={WL + 300 + i * 200} stroke={C.steelDark} strokeWidth={6} />
        ))}
        <Topsides />
        {/* seabed and sediment to the foot of the frame */}
        <rect x={-100} y={BED} width={1280} height={1400} fill={C.sed} />
        {Array.from({length: 40}, (_, i) => (
          <line key={`h${i}`} x1={-100 + i * 34} y1={BED + 20} x2={-60 + i * 34} y2={BED + 1400} stroke={C.hatch} strokeWidth={3} opacity={0.6} />
        ))}
        <line x1={-100} y1={BED} x2={1280} y2={BED} stroke={C.label} strokeWidth={4} />
        {/* three subsea lines from the legs toward shore, off the right edge */}
        {[0, 1, 2].map((k) => {
          const y = BED - 14 - k * 22;
          const l = lit(k);
          return (
            <g key={k}>
              <path d={`M ${530 + k * 20} ${BED - 40} Q ${600 + k * 20} ${y} ${700} ${y} L 1200 ${y}`} stroke="#11171C" strokeWidth={18} fill="none" />
              <path d={`M ${530 + k * 20} ${BED - 40} Q ${600 + k * 20} ${y} ${700} ${y} L 1200 ${y}`} stroke={strokeCol(l)} strokeWidth={12} fill="none" />
            </g>
          );
        })}
      </g>
      <g opacity={cl((frame - exF + 5) / 3)} transform={`translate(160,840) scale(${mix(0.7, 1, cl(builtP))}) translate(-160,-840)`}>
        <rect x={600} y={790} width={230} height={78} rx={8} fill={C.room} stroke={C.steel} strokeWidth={4} />
        <Lbl x={715} y={849} text="BUILT" anchor="middle" />
      </g>
      <g opacity={cl((frame - underF + 5) / 3)} transform={`translate(0,${(1 - cl(subP)) * 14})`}>
        <Lbl x={160} y={330} text="THREE SUBSEA" />
        <Lbl x={160} y={400} text="ABOUT" />
        <Lbl x={160} y={520} text="2 MI" size={T.key} />
      </g>
    </g>
  );
};

const Landfall: React.FC<{film: FilmData; shot: NShot; frame: number}> = ({film, shot, frame}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const ashF = wordF(film, 'l4', 'ashore') + 2;
  const on = (k: number) => easeOut(cl((frame - (ashF - (2 - k) * 2 - 6)) / 6));
  const labF = ashF + 7;
  const labP = backOut(cl((frame - labF + 5) / 6));
  const z = mix(1.0, 1.04, easeInOut(t));
  const SHORE = 470;
  const BLOCK = {x: 400, y: 640, w: 70, h: 190};
  return (
    <g transform={`translate(540,760) scale(${z}) translate(-540,-760)`}>
      {/* water to the left, land to the right, both to the foot of the frame */}
      <rect x={-100} y={-100} width={SHORE + 100} height={2200} fill={C.cut} />
      <Caustics frame={frame} x={-100} y={0} w={SHORE + 80} h={1920} n={20} op={0.3} amp={14} color="#5E7F86" speed={0.14} />
      <path d={`M ${SHORE} -100 Q ${SHORE + 30} 400 ${SHORE - 10} 760 T ${SHORE + 10} 2100 L 1300 2100 L 1300 -100 Z`} fill={C.soil2} />
      {Array.from({length: 70}, (_, i) => (
        <circle key={i} cx={SHORE + 40 + ((i * 97) % 640)} cy={(i * 173) % 1900} r={4 + (i % 3)} fill={C.soil1} />
      ))}
      <path d={`M ${SHORE} -100 Q ${SHORE + 30} 400 ${SHORE - 10} 760 T ${SHORE + 10} 2100`} stroke={C.label} strokeWidth={4} fill="none" />
      {/* three lit subsea strokes into the tie in block */}
      {[0, 1, 2].map((k) => (
        <line key={`s${k}`} x1={-100} y1={BLOCK.y + 40 + k * 55} x2={BLOCK.x} y2={BLOCK.y + 40 + k * 55} stroke={LIT} strokeWidth={14} />
      ))}
      <rect x={BLOCK.x} y={BLOCK.y} width={BLOCK.w} height={BLOCK.h} rx={6} fill={C.steel} stroke={C.steelDark} strokeWidth={4} />
      {/* three separate onshore strokes, a 24 px break past the block */}
      {[0, 1, 2].map((k) => {
        const y = BLOCK.y + 40 + k * 55;
        const x0 = BLOCK.x + BLOCK.w + 24;
        const l = on(k);
        const ey = 880 + k * 110;
        const d = `M ${x0} ${y} L ${x0 + 90} ${y} Q ${x0 + 200} ${y} ${x0 + 240} ${mix(y, ey, 0.5)} T ${1200} ${ey + (y - ey) * 0.1}`;
        return (
          <g key={`o${k}`}>
            <path d={d} stroke="#11171C" strokeWidth={20} fill="none" />
            <path d={d} stroke={strokeCol(l)} strokeWidth={14} fill="none" />
          </g>
        );
      })}
      <g opacity={cl((frame - labF + 5) / 3)} transform={`translate(0,${(1 - cl(labP)) * 14})`}>
        <Lbl x={560} y={330} text="THREE" />
        <Lbl x={560} y={396} text="ONSHORE" />
        <Lbl x={560} y={462} text="ABOUT" />
        <Lbl x={560} y={528} text="1.7 MI" />
      </g>
    </g>
  );
};

const V143Lines: React.FC<Props> = ({film, shot, frame}) => (
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    <rect width={W} height={H} fill={C.room} />
    {shot.shot_id === 's4-a' ? <Section film={film} shot={shot} frame={frame} /> : <Landfall film={film} shot={shot} frame={frame} />}
  </svg>
);
export default V143Lines;
