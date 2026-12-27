import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, MONOF, Room, at, lin, rise, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// A generic safety controller on a DIN rail (no brand), its HMI strip, and the equipment it runs.
const Rack: React.FC<{f: number; on: number; sw: number}> = ({f, on, sw}) => (
  <g>
    <rect x={0} y={0} width={900} height={620} rx={10} fill={C.plate} />
    <rect x={0} y={0} width={900} height={620} rx={10} fill="none" stroke="#B5BEC5" strokeWidth={3} />
    {/* DIN rail */}
    <rect x={20} y={150} width={860} height={40} fill="#B5BEC5" />
    {/* modules */}
    {Array.from({length: 6}).map((_, i) => {
      const x = 40 + i * 140;
      const lit = clamp01(on * 6 - i);
      return (
        <g key={i}>
          <rect x={x} y={90} width={120} height={420} rx={8} fill={C.module} />
          <rect x={x} y={90} width={120} height={8} fill="#7F8C96" />
          {[0, 1, 2].map((j) => (
            <circle key={j} cx={x + 30 + j * 30} cy={130} r={9} fill={lit > 0 ? (i === 2 && j === 0 ? C.gold : '#BFE3C8') : '#2B353D'} opacity={lit > 0 ? 0.6 + 0.4 * Math.abs(Math.sin(f / (5 + i + j))) : 1} />
          ))}
          {/* terminal blocks with screws */}
          {Array.from({length: 8}).map((_, j) => (
            <g key={j}>
              <rect x={x + 10} y={230 + j * 32} width={100} height={26} rx={3} fill={C.terminal} />
              <circle cx={x + 30} cy={243 + j * 32} r={7} fill="#C9D1D6" />
              <circle cx={x + 90} cy={243 + j * 32} r={7} fill="#C9D1D6" />
            </g>
          ))}
        </g>
      );
    })}
    {/* slotted duct */}
    <rect x={20} y={530} width={860} height={60} rx={4} fill="#9AA3A9" />
    {Array.from({length: 28}).map((_, j) => <rect key={j} x={34 + j * 30.5} y={538} width={14} height={44} fill="#6E777D" />)}
    {/* HMI strip: ladder rungs draw on "software" */}
    <rect x={40} y={20} width={820} height={56} rx={6} fill="#0E1A22" stroke="#56636E" strokeWidth={2} />
    {Array.from({length: 4}).map((_, r) => (
      <g key={r}>
        <rect x={60} y={30 + r * 11} width={780 * clamp01(sw * 4 - r)} height={3} fill="#BFE3C8" opacity={0.85} />
        <rect x={160 + r * 150} y={27 + r * 11} width={12} height={9} fill="#BFE3C8" opacity={clamp01(sw * 4 - r)} />
      </g>
    ))}
  </g>
);

const Pump: React.FC<{x: number; y: number; spin: number}> = ({x, y, spin}) => (
  <g transform={`translate(${x} ${y})`}>
    <circle r={60} fill="none" stroke={C.snow} strokeWidth={6} />
    <g transform={`rotate(${spin})`}><path d="M-40 0 L40 0 M0 -40 L0 40" stroke={C.snow} strokeWidth={6} /></g>
  </g>
);
const Valve: React.FC<{x: number; y: number; open: number}> = ({x, y, open}) => (
  <g transform={`translate(${x} ${y})`}>
    <path d="M-60 -36 L60 36 L60 -36 L-60 36 Z" fill="none" stroke={C.snow} strokeWidth={6} />
    <line x1={0} y1={0} x2={0} y2={-70} stroke={C.snow} strokeWidth={6} />
    <rect x={-30} y={-90 - 8 * open} width={60} height={20} fill={C.snow} />
  </g>
);

const V145Chassis: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const id = String(shot.shot_id);
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const tH = at(film, 'l4', 'hardware');
  const tS = at(film, 'l4', 'software');
  const on = lin(f, tH - sec(0.25), 0.25);
  const sw = lin(f, tS - sec(0.3), 0.5);
  if (id === 's4a') {
    const tRun = at(film, 'l4', 'run');
    const lab = rise(f, tRun, 0.3);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
        <Defs />
        <Room floor="rack" f={f} />
        <g transform={`translate(540 600) scale(${1.32 + 0.08 * EASE.inOut(k)}) rotate(-2) translate(-450 -330)`}>
          <Rack f={f} on={on} sw={sw} />
        </g>
        <g opacity={lab} transform={`translate(0 ${16 * (1 - lab)})`}>
          <rect x={120} y={960} width={840} height={110} rx={12} fill="#0A141E" opacity={0.92} />
          <text x={540} y={1032} textAnchor="middle" fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={2} fill={C.snow}>MONITORS AND CONTROLS</text>
        </g>
      </svg>
    );
  }
  // s4b: wide. The controller wired to generic equipment; the dashed frame closes around all of it on "under"
  const tU = at(film, 'l4', 'under');
  const tI = at(film, 'l4', 'it');
  const br = EASE.inOut(clamp01((f - (tU - sec(0.45))) / sec(0.45)));
  const lab = rise(f, shot.from + sec(0.15), 0.3); // from the cut, so it reads muted before s4c
  const spin = f * 9;
  const pad = 140 * (1 - br);
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room floor="rack" f={f} />
      <g transform={`translate(540 700) scale(${0.86 - 0.03 * k}) translate(-540 -590)`}>
        <g transform="translate(300 260) scale(0.53)"><Rack f={f} on={1} sw={1} /></g>
        {/* wires out to the equipment */}
        {[[420, 590, 260, 860], [540, 590, 540, 860], [660, 590, 820, 860]].map(([x1, y1, x2, y2], i) => (
          <path key={i} d={`M${x1} ${y1} C${x1} ${y1 + 140} ${x2} ${y2 - 140} ${x2} ${y2 - 70}`} fill="none" stroke="#8C99A3" strokeWidth={4} strokeDasharray="14 10" strokeDashoffset={-f * 3} />
        ))}
        <Pump x={260} y={860} spin={spin} />
        <Valve x={540} y={880} open={Math.abs(Math.sin(f / 12))} />
        <Pump x={820} y={860} spin={-spin * 0.7} />
        <rect x={150 - pad} y={210 - pad} width={780 + pad * 2} height={760 + pad * 2} rx={26} fill="none" stroke={C.snow} strokeWidth={5} strokeDasharray="22 14" opacity={br} />
      </g>
      <g opacity={lab} transform={`translate(0 ${16 * (1 - lab)})`}>
        <rect x={120} y={248} width={800} height={140} rx={12} fill="#0A141E" opacity={0.92} />
        <text x={520} y={306} textAnchor="middle" fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} textLength={740} lengthAdjust="spacingAndGlyphs" fill={C.snow}>ALL ASSETS AND PROCESSES,</text>
        <text x={520} y={366} textAnchor="middle" fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} fill={C.snow}>INCLUDING OT</text>
      </g>
    </svg>
  );
};
export default V145Chassis;
