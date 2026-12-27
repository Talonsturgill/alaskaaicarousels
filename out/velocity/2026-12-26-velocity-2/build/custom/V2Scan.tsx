import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Chip, Frame, at, camT, lerp, ramp, rnd, GOLD, INK, PAPER, TEAL, MONO} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3-b: what the category covers, drawn as an illustration (not an Alaska farm). Overhead crop rows; a
// teal AI grid reads the rows cell by cell, landing on "AI"; a satellite pass sweeps a sensing band.
const GX = 132, GY = 470, COLS = 6, ROWS = 4, CS = 136;
const V2Scan: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const zoom = lerp(1.14, 1.0, EASE.inOut(t));
  const ai = at(film, 'l3', 'AI');
  const takes = at(film, 'l3', 'takes');
  const read = clamp01((f - takes) / Math.max(1, ai - takes));
  const gridOn = ramp(f, shot.from, 0.4);
  const sens = at(film, 'l3', 'sensing');
  const remote = at(film, 'l3', 'remote');
  const sat = clamp01((f - (remote - sec(0.2))) / sec(1.1));
  const satLbl = ramp(f, sens - sec(0.12), 0.3);
  const rows = [];
  for (let i = -4; i < 22; i++) {
    const x = GX - 200 + i * 58;
    rows.push(<line key={i} x1={x} y1={GY - 300} x2={x + 420} y2={GY + ROWS * CS + 300} stroke={i % 2 ? '#3f6b3a' : '#4f7d44'} strokeWidth={30} />);
  }
  const cells = [];
  const n = COLS * ROWS;
  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
      const i = r * COLS + c;
      const on = clamp01(read * n - i);
      const healthy = rnd(i + 5) > 0.28;
      const x = GX + c * CS, y = GY + r * CS;
      cells.push(
        <g key={i}>
          <rect x={x + 4} y={y + 4} width={CS - 8} height={CS - 8} rx={6} fill="none" stroke={TEAL} strokeOpacity={0.45 * gridOn} strokeWidth={2} />
          {on > 0 && <rect x={x + 10} y={y + 10} width={CS - 20} height={CS - 20} rx={6} fill={healthy ? TEAL : GOLD} opacity={0.38 * on} />}
        </g>,
      );
    }
  }
  const cur = Math.min(n - 1, Math.floor(read * n));
  const cc = cur % COLS, cr = Math.floor(cur / COLS);
  const scanning = read > 0 && read < 1;
  // satellite: crosses the top, its sensing band sweeping down the field
  const sx = lerp(-160, 1240, sat);
  const bandY = lerp(GY - 100, GY + ROWS * CS, EASE.inOut(sat));
  return (
    <Frame>
      <rect x={0} y={0} width={1080} height={1920} fill="#26361f" />
      <g transform={camT(zoom, 540, 900)}>
        {rows}
        <rect x={0} y={0} width={1080} height={1920} fill="#000" opacity={0.18} />
        {cells}
        {scanning && (
          <rect x={GX + cc * CS} y={GY + cr * CS} width={CS} height={CS} rx={8} fill="none" stroke={PAPER} strokeWidth={6} />
        )}
        {sat > 0 && sat < 1 && (
          <rect x={GX - 40} y={bandY - 30} width={COLS * CS + 80} height={60} fill={PAPER} opacity={0.22} />
        )}
      </g>
      {sat > 0 && sat < 1 && (
        <g transform={`translate(${sx}, 300)`}>
          <rect x={-70} y={-12} width={44} height={24} fill="#7aa7c7" />
          <rect x={26} y={-12} width={44} height={24} fill="#7aa7c7" />
          <rect x={-22} y={-22} width={44} height={44} rx={6} fill={PAPER} />
          <line x1={0} y1={22} x2={0} y2={40} stroke={PAPER} strokeWidth={4} />
        </g>
      )}
      <g>
        <rect x={GX + COLS * CS - 104} y={GY - 86} width={104} height={62} rx={10} fill={TEAL} opacity={gridOn} />
        <text x={GX + COLS * CS - 52} y={GY - 41} fontFamily={MONO} fontSize={38} fontWeight={800} fill={INK} textAnchor="middle" opacity={gridOn}>AI</text>
      </g>
      <Chip x={GX} y={GY - 86} text="SATELLITE PASS" k={satLbl} color={PAPER} size={32} />
      <text x={GX} y={GY + ROWS * CS + 66} fontFamily={MONO} fontSize={30} fill={PAPER} opacity={0.8} letterSpacing={2}>THE CATEGORY, ILLUSTRATED</text>
    </Frame>
  );
};
export default V2Scan;
