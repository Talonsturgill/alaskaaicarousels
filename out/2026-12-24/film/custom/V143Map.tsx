// Cook Inlet from ak-cookinlet-dem in the akProject projection (APPLY-1). Opens on the terrain the locator
// card showed and pushes in. WEST FORELAND is on from the first frame (gazetteer point through akProject)
// and pulses on "Foreland". The ring is a true 2 mile (3.219 km) radius in map units, recomputed every frame
// from akProject, starting at the cut and closing on "miles" + 0.3; ABOUT / 2 MI lands on "miles". The
// notice gives a distance, not a bearing: an unlabelled steel platform mark lands on the ring as it closes,
// at the end of the 2 MI ruler, a schematic of the distance and not a plotted position.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {akProject} from '../../lib/akgeo';
import {Lbl} from './V143Room';
import {C, T, after, backOut, cl, easeInOut, easeOut, mix, toward, wordF, wordI} from './V143Common';
import {MAP_IMG, MAP_W, MAP_X, MAP_Y} from './V143MapData';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// lon, lat from assets/geo/ak-gazetteer.json (USGS GNIS 1414259)
const WF: [number, number] = [-151.7875, 60.7630556];
const R_KM = 3.21869; // 2 statute miles
const OX = 470;
const OY = 760;
export const mapZoom = (t: number) => mix(1.0, 1.35, easeInOut(t));

const V143Map: React.FC<Props> = ({film, shot, frame}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const z = mapZoom(t);
  // the map as drawn this frame: origin and width scale about the pivot, so akProject stays exact
  const fit = {x: OX + (MAP_X - OX) * z, y: OY + (MAP_Y - OY) * z, w: MAP_W * z};
  const [wx, wy] = akProject(WF[0], WF[1], fit);
  const dLat = R_KM / 111.41; // km per degree of latitude at 60.8 N
  const dLon = R_KM / (111.41 * Math.cos((WF[1] * Math.PI) / 180));
  const n = akProject(WF[0], WF[1] + dLat, fit);
  const e = akProject(WF[0] + dLon, WF[1], fit);
  const r = (Math.hypot(n[0] - wx, n[1] - wy) + Math.hypot(e[0] - wx, e[1] - wy)) / 2;
  const milesF = wordI(film, 'l3', 11); // "miles" by position (its caption text is rewritten)
  const ringF = milesF + 9;
  const ring = easeInOut(cl((frame - shot.from) / Math.max(1, ringF - shot.from)));
  const circ = 2 * Math.PI * r;
  const labP = backOut(cl((frame - (milesF + 4) + 5) / 6));
  const labOp = cl((frame - (milesF + 4) + 5) / 3);
  // "Foreland" by position: slot 14 keeps West's times, its end is Foreland's start (caption_override
  // moves the 'West Foreland.' card onto slot 15 and its start onto "West")
  const wfF = wordI(film, 'l3', 14, true) + 4;
  const pulse = Math.max(0, 1 - Math.abs(frame - wfF) / 8);
  // judge look-2 sound_off_ease: an unlabelled steel platform mark (C.steel, the film's built colour) pops
  // onto the 2 mile ring as it closes, at the end of the ABOUT 2 MI ruler. The notice gives no bearing, so
  // the mark sits at the ruler's end as a schematic of the distance, not a surveyed position.
  const platP = Math.pow(cl((frame - ringF + 5) / 5), 2); // strikes ON ringF, the tick's frame
  const platOp = cl((frame - ringF + 5) / 3);
  const px = wx + r;
  const py = wy;
  const imgX = OX + (0 - OX) * z;
  const imgY = OY + (0 - OY) * z;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v143mapfoot" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#0E1B26" />
          <stop offset="100%" stopColor={C.room} />
        </linearGradient>
        {/* cut 2 (judge polish 1): the terrain's foot fades into the ground instead of a hard edge */}
        <linearGradient id="v143mapfade" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#fff" />
          <stop offset="86%" stopColor="#fff" />
          <stop offset="100%" stopColor="#000" />
        </linearGradient>
        <mask id="v143mapmask" maskContentUnits="objectBoundingBox">
          <rect x={0} y={0} width={1} height={1} fill="url(#v143mapfade)" />
        </mask>
      </defs>
      <rect width={W} height={H} fill="url(#v143mapfoot)" />
      <image href={MAP_IMG} x={imgX} y={imgY} width={1080 * z} height={1300 * z} preserveAspectRatio="none" mask="url(#v143mapmask)" />
      {/* the 2 mile ring round the cape */}
      <circle cx={wx} cy={wy} r={r} fill={C.white} fillOpacity={0.1 * ring} stroke={C.snow} strokeWidth={5}
        strokeDasharray={`${circ * ring} ${circ}`} transform={`rotate(-90 ${wx} ${wy})`} />
      {ring > 0 && ring < 1 && (
        <circle cx={wx + r * Math.cos(-Math.PI / 2 + ring * 2 * Math.PI)} cy={wy + r * Math.sin(-Math.PI / 2 + ring * 2 * Math.PI)} r={9}
          fill={C.snow} />
      )}
      <circle cx={wx} cy={wy} r={11 + 6 * pulse} fill={C.snow} stroke={C.room} strokeWidth={4} />
      {/* WEST FORELAND from the first frame, below the ring */}
      <g transform={`translate(${wx},${wy + r + 76}) scale(${1 + 0.08 * pulse}) translate(${-wx},${-(wy + r + 76)})`}>
        <Lbl x={Math.max(150, wx - 120)} y={wy + r + 76} text="WEST FORELAND" />
      </g>
      {/* ABOUT / 2 MI to the right of the ring */}
      <g opacity={labOp} transform={`translate(0,${(1 - cl(labP)) * 14})`}>
        <line x1={wx} y1={wy} x2={wx + r} y2={wy} stroke={C.snow} strokeWidth={4} />
        <Lbl x={wx + r + 40} y={wy - 70} text="ABOUT" />
        <Lbl x={wx + r + 40} y={wy + 48} text="2 MI" size={T.key} />
      </g>
      {/* the platform: a steel deck on four legs, unlabelled */}
      <g opacity={platOp} transform={`translate(${px},${py}) scale(${mix(1.6, 1, cl(platP))})`}>
        {[[-9, -9], [9, -9], [-9, 9], [9, 9]].map(([x, y], i) => (
          <circle key={i} cx={x} cy={y} r={4} fill={C.steelDark} stroke={C.room} strokeWidth={2} />
        ))}
        <rect x={-11} y={-11} width={22} height={22} rx={2} fill={C.steel} stroke={C.room} strokeWidth={3} />
        <rect x={-5} y={-5} width={8} height={8} fill={C.steelDark} />
      </g>
    </svg>
  );
};
export default V143Map;
