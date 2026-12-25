// Cook Inlet from ak-cookinlet-dem in the akProject projection. Every label is a gazetteer point through
// akProject. The 2-mile ring round the West Foreland closes on "miles" (the notice gives a distance,
// not a bearing, so the platform is not plotted), and the West Foreland label lands on "Foreland".
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {RoomLight} from './V143Room';
import {akProject} from '../../lib/akgeo';
import {C, MONO_F, after, backOut, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';
import {MAP_IMG, MAP_W, MAP_X, MAP_Y} from './V143MapData';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// lon, lat from assets/geo/ak-gazetteer.json (USGS GNIS)
const WF: [number, number] = [-151.7875, 60.7630556];
const PLACES: {name: string; lon: number; lat: number; dx: number; dy: number; anchor: 'start' | 'end'}[] = [
  {name: 'EAST FORELAND', lon: -151.4061111, lat: 60.7202778, dx: 20, dy: -18, anchor: 'start'},
  {name: 'NIKISKI', lon: -151.2888889, lat: 60.6902778, dx: 20, dy: 44, anchor: 'start'},
  {name: 'TYONEK', lon: -151.1369444, lat: 61.0680556, dx: -20, dy: -16, anchor: 'end'},
  {name: 'KENAI', lon: -151.2583333, lat: 60.5544444, dx: -20, dy: 16, anchor: 'end'},
];
const fit = {x: MAP_X, y: MAP_Y, w: MAP_W};
const P = (lon: number, lat: number) => akProject(lon, lat, fit);

const V143Map: React.FC<Props> = ({film, shot, frame}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const z = mix(1.0, 1.28, easeInOut(t));
  const [wx, wy] = P(WF[0], WF[1]);
  const north = P(WF[0], WF[1] + (2 * 1.609344) / 111.2);
  const r2 = Math.hypot(north[0] - wx, north[1] - wy);
  const ox = 470;
  const oy = 760;
  const S = (x: number, y: number): [number, number] => [ox + (x - ox) * z, oy + (y - oy) * z];
  const ringF = wordF(film, 'l3', 'miles') + 3;
  const ring = easeInOut(toward(frame, ringF, 0.5));
  const wfF = wordF(film, 'l3', 'Foreland') + 4;
  const wfLab = backOut(toward(frame, wfF, 0.25));
  const wfOp = cl((frame - (wfF - 7)) / 5);
  const [swx, swy] = S(wx, wy);
  const circ = 2 * Math.PI * r2 * z;
  const [cix, ciy] = S(...P(-151.62, 60.86));
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <rect width={W} height={H} fill={C.room} />
      <g transform={`translate(${ox},${oy}) scale(${z}) translate(${-ox},${-oy})`}>
        <image href={MAP_IMG} x={0} y={0} width={1080} height={1300} preserveAspectRatio="none" />
      </g>
      <rect x={0} y={1290} width={W} height={H - 1290} fill={C.room} />
      <text x={cix} y={ciy} fill={C.label} fontFamily={MONO_F} fontSize={44} fontStyle="italic" opacity={0.7} textAnchor="middle" letterSpacing={6}>COOK INLET</text>
      {PLACES.map((p) => {
        const [x, y] = S(...P(p.lon, p.lat));
        return (
          <g key={p.name}>
            <circle cx={x} cy={y} r={8} fill={C.snow} stroke={C.room} strokeWidth={3} />
            <text x={x + p.dx} y={y + p.dy} fill={C.snow} fontFamily={MONO_F} fontSize={44} fontWeight={600} textAnchor={p.anchor}
              stroke={C.room} strokeWidth={6} paintOrder="stroke">{p.name}</text>
          </g>
        );
      })}
      {/* 2-mile ring round the cape: the platform sits about this far out */}
      {ring > 0 && (
        <circle cx={swx} cy={swy} r={r2 * z} fill={C.white} fillOpacity={0.08 * ring} stroke={C.white} strokeWidth={4}
          strokeDasharray={`${circ * ring} ${circ}`} transform={`rotate(-90 ${swx} ${swy})`} />
      )}
      <g opacity={easeOut(after(frame, ringF, 0.25))}>
        <line x1={swx} y1={swy} x2={swx} y2={swy - r2 * z} stroke={C.white} strokeWidth={3} />
        <text x={swx} y={swy - r2 * z - 18} fill={C.white} fontFamily={MONO_F} fontSize={44} fontWeight={600} textAnchor="middle"
          stroke={C.room} strokeWidth={6} paintOrder="stroke">ABOUT 2 MI</text>
      </g>
      <circle cx={swx} cy={swy} r={10} fill={C.snow} stroke={C.room} strokeWidth={3} />
      <g opacity={wfOp} transform={`translate(${swx - 70},${swy + r2 * z + 66}) scale(${mix(0.6, 1, cl(wfLab))})`}>
        <text x={0} y={0} fill={C.snow} fontFamily={MONO_F} fontSize={48} fontWeight={700} textAnchor="start"
          stroke={C.room} strokeWidth={7} paintOrder="stroke">WEST FORELAND</text>
      </g>
    </svg>
    <RoomLight frame={frame} top={1290} />
    </>
  );
};
export default V143Map;
