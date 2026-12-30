import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';
import {C, SANS, fromK, landK, lerp, rnd, wf} from './V2Kit';
import {Illo, Tag} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3a: Alaska in code (akgeo). The pin drops on Sitka (gazetteer gnis 1414736: 57.0530556 N, 135.33 W) on
//      "Sitka's"; a closed ring draws around it on "island" with no line leaving it; ISLANDED MICROGRID seats.
const MX = -260, MY = 560, MW = 1200;
const SITKA: [number, number] = [-135.33, 57.0530556];

const V2Map: React.FC<Props> = ({film, shot, frame}) => {
  const sF = wf(film, 'l3', "Sitka's");
  const iF = wf(film, 'l3', 'island');
  const [px, py] = akProject(SITKA[0], SITKA[1], {x: MX, y: MY, w: MW});
  const pin = landK(frame, sF, 0.3, EASE.accel);
  const bounce = frame >= sF ? Math.exp(-(frame - sF) / 5) * Math.sin((frame - sF) / 2) * 10 : 0;
  const ring = landK(frame, iF, 0.5, EASE.inOut);
  const lbl = fromK(frame, wf(film, 'l3', 'grid'), 0.35);
  const k = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const zs = lerp(1, 1.22, k);
  const s = MW / 1000;
  const R = 74;
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v2m-sea" cx={px} cy={py} r="1300" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#1B3550" />
          <stop offset="1" stopColor="#0A1422" />
        </radialGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={1920} fill="url(#v2m-sea)" />
      {Array.from({length: 34}).map((_, i) => {
        const y = 180 + i * 52;
        const x = ((rnd(i) * 1200 + frame * 0.8) % 1200) - 100;
        return <path key={i} d={`M${x} ${y} q 30 -8 60 0 t 60 0`} stroke="#4C7194" strokeWidth={2} fill="none" opacity={0.18} />;
      })}
      <g transform={`translate(${px} ${py}) scale(${zs}) translate(${-px} ${-py})`}>
        <path d={AK_GEO_PATH} transform={`translate(${MX} ${MY}) scale(${s})`} fill="#2C4A5E" stroke={C.ice} strokeWidth={2 / s} strokeOpacity={0.7} />
        {/* the islanded ring: one closed line around Sitka, nothing leaving it */}
        <circle cx={px} cy={py} r={R} fill={C.gold} opacity={0.12 * ring} />
        <circle cx={px} cy={py} r={R} fill="none" stroke={C.gold} strokeWidth={6} strokeDasharray={`${ring * 2 * Math.PI * R} 1000`} transform={`rotate(-90 ${px} ${py})`} />
        {ring >= 1 ? <circle cx={px} cy={py} r={R + 10 * ((frame - iF) % 30) / 30 + 4} fill="none" stroke={C.gold} strokeWidth={3} opacity={0.6 * (1 - ((frame - iF) % 30) / 30)} /> : null}
        {/* the pin and its gazetteer label */}
        <g transform={`translate(0 ${-(1 - pin) * 260 - bounce})`} opacity={pin > 0 ? 1 : 0}>
          <path d={`M${px} ${py} C ${px - 22} ${py - 30} ${px - 26} ${py - 50} ${px - 26} ${py - 60} A 26 26 0 1 1 ${px + 26} ${py - 60} C ${px + 26} ${py - 50} ${px + 22} ${py - 30} ${px} ${py} Z`} fill={C.red} stroke="#0B0F16" strokeWidth={3} />
          <circle cx={px} cy={py - 60} r={10} fill="#fff" />
        </g>
        <g opacity={pin}>
          <rect x={px - 40 - 3.2 * 60 - 18} y={py - 128} width={3.2 * 60 + 36} height={78} rx={10} fill="#0A111C" opacity={0.86} />
          <text x={px - 40} y={py - 68} textAnchor="end" fontFamily={SANS} fontSize={60} fontWeight={800} fill={C.snow}>SITKA</text>
        </g>
      </g>
      <Illo />
      <g opacity={lbl} transform={`translate(0 ${(1 - lbl) * 14})`}>
        <Tag x={150} y={560} text="ISLANDED MICROGRID" size={58} color={C.gold} />
      </g>
    </svg>
  );
};
export default V2Map;
