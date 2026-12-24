import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO} from '../props/props';
import {GULF_IMG, KODIAK_IMG, LATTICE, V141_META} from './V141Img';
import {ABYSS, ICE, LABEL, RUST, SNOW, plane, planeCss, ramp, wf} from './V141Util';
import {GoldPoint, Ink} from './V141Common';

// No.141 r2, scene "gulf" (s1-b, s1-c). The real Gulf of Alaska floor: ak-npacific-dem with the
// ak-kodiak-dem over the Kodiak shelf, projected through akProject's conicEqualArea at w = 3580
// (map-local px). P is the deck's point P (151.95 W, 57.551 N). GULF OF ALASKA is drawn at the
// map-local point declared in out/2026-12-23/reel/map.json (geo_check). No substrate fill on this map:
// only the coast, ice neatlines and lattice, the rust error haze and the gold point.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const [PX, PY] = V141_META.P as [number, number];
const G = V141_META.gulf as [number, number, number, number];
const KB = V141_META.kodiak as [number, number, number, number];
const D = LATTICE.dir as [number, number];
const STEP = LATTICE.step as number;
const CELLS = LATTICE.cells as [number, number, number, number, number][];
export const GULF_LABEL_LOCAL: [number, number] = [2380, 1440];

// screen px the lattice sinks at depth z (m): the shelf stays flat, the break falls away hard
const dropOf = (z: number) => 260 * Math.pow(Math.min(3000, Math.max(0, -z)) / 3000, 0.75);

const along = (i: number): [number, number] => [PX + D[0] * i * STEP, PY + D[1] * i * STEP];

type View = {fx: number; fy: number; s: number; tilt: number; sx: number; sy: number};

const view = (id: string, t: number): View => {
  if (id === 's1-b') {
    // the match cut: P sits where the bank's gold cell sat (520, 995), then the camera trucks along
    const k = EASE.inOut(t);
    const [ax, ay] = along(lerp(0, 14, k));
    return {fx: ax, fy: ay, s: lerp(3.0, 3.35, k), tilt: 0, sx: lerp(520, 540, k), sy: lerp(995, 700, k)};
  }
  const k = EASE.inOut(t);
  const [ax, ay] = along(lerp(14, 34, k));
  return {fx: ax, fy: ay, s: lerp(3.35, 2.5, k), tilt: lerp(0, 63, EASE.inOut(clamp01(t * 1.25))), sx: lerp(260, 470, k), sy: lerp(700, 820, k)};
};

const V141GulfRelief: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const t = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const v = view(id, t);
  const o = {ox: v.fx, oy: v.fy, sx: v.sx, sy: v.sy, s: v.s, tilt: v.tilt, persp: 3000};
  const fNoaa = wf(film, 'l1', 'NOAA');
  const fFish = wf(film, 'l1', "Fisheries'");
  const fAI = wf(film, 'l1', 'AI');
  const fAk = wf(film, 'l1', 'Alaska');
  const fFloor = wf(film, 'l1', 'floor');

  // lattice: races out along the track on "AI", drapes down the shelf break on "floor"
  const lat: React.ReactNode[] = [];
  const sag = Math.sin((v.tilt * Math.PI) / 180);
  for (const [x, y, z, i, j] of CELLS) {
    let on = 0;
    if (i <= 30) on = clamp01((frame - (fAI - 3) - Math.abs(i) * 0.75 - Math.abs(j) * 0.4) / 4);
    else on = clamp01((frame - (fFloor - 8) - (i - 30) * 0.45) / 4);
    if (on <= 0) continue;
    const h = 0.5;
    const a = plane(x - STEP * h + 0.15, y - STEP * h + 0.15, o);
    const b = plane(x + STEP * h - 0.15, y - STEP * h + 0.15, o);
    const c = plane(x + STEP * h - 0.15, y + STEP * h - 0.15, o);
    const d = plane(x - STEP * h + 0.15, y + STEP * h - 0.15, o);
    const drop = dropOf(z) * sag * (i > 30 ? clamp01((frame - (fFloor - 8) - (i - 30) * 0.45) / 10) : 1); // drape: the lattice follows the floor down the break
    const deep = clamp01(-z / 4000);
    const op = on * (0.85 - 0.45 * deep);
    lat.push(
      <polygon key={`${i}_${j}`} points={`${a.x},${a.y + drop * a.k} ${b.x},${b.y + drop * b.k} ${c.x},${c.y + drop * c.k} ${d.x},${d.y + drop * d.k}`}
        fill={ICE} fillOpacity={0.08 + 0.1 * (1 - deep)} stroke={ICE} strokeOpacity={op} strokeWidth={1.6} />,
    );
  }
  // the survey track line under the lattice
  const tA = plane(...along(-25), o);
  const tB = plane(...along(id === 's1-c' ? 70 : 30), o);
  const trackOn = ramp(frame, fAI - 6, 10);

  // the gold point: on P, and on "floor" it rides down the track onto the shelf break
  const ride = id === 's1-c' ? EASE.inOut(clamp01((frame - (fFloor - 4)) / 14)) : 0;
  const [gx, gy] = along(30 * ride);
  const p0 = plane(gx, gy, o);
  const p = {x: p0.x, y: p0.y + dropOf(-900) * sag * p0.k * ride, k: p0.k};
  // ping ring, still pulsing out of the point
  const period = 42;
  const ph = ((frame + 14) % period) / period;
  const ph2 = ((frame + 14 + period / 2) % period) / period;
  const lbl = plane(GULF_LABEL_LOCAL[0], GULF_LABEL_LOCAL[1], o);
  const titleOp = id === 's1-c' ? 1 - ramp(frame, shot.from + 4, 14) : 1;

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: ABYSS}}>
      <div style={{...planeCss(o), width: 4000, height: 2400}}>
        <img src={GULF_IMG} style={{position: 'absolute', left: G[0], top: G[1], width: G[2] - G[0], height: G[3] - G[1]}} />
        <img src={KODIAK_IMG} style={{position: 'absolute', left: KB[0], top: KB[1], width: KB[2] - KB[0], height: KB[3] - KB[1],
          WebkitMaskImage: 'radial-gradient(ellipse at 50% 50%, black 62%, transparent 72%)', opacity: clamp01((v.s - 1.4) / 1.0)}} />
</div>
      {/* depth fog toward the far edge when the camera tilts */}
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H,
        background: `linear-gradient(180deg, rgba(2,10,18,${Math.min(1, 1.4 * sag)}) 0%, rgba(2,10,18,${Math.min(1, 1.2 * sag)}) 22%, rgba(6,25,42,${0.5 * sag}) 40%, rgba(6,25,42,0) 58%)`}} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <line x1={tA.x} y1={tA.y} x2={tA.x + (tB.x - tA.x) * trackOn} y2={tA.y + (tB.y - tA.y) * trackOn}
          stroke={ICE} strokeWidth={2} strokeDasharray="10 8" opacity={0.75 * trackOn} />
        {lat}
        <circle cx={p.x} cy={p.y} r={30 + 190 * ph} fill="none" stroke={ICE} strokeWidth={3} opacity={0.75 * (1 - ph)} />
        <circle cx={p.x} cy={p.y} r={30 + 190 * ph2} fill="none" stroke={ICE} strokeWidth={2} opacity={0.45 * (1 - ph2)} />
        <GoldPoint x={p.x} y={p.y} />
        {id === 's1-b' && (
          <g>
            <Ink text="ABOUT 12%" x={510} y={462} f={frame} by={0} dur={0} size={96} anchor="middle" accent={RUST} />
            <Ink text="ERROR" x={510} y={576} f={frame} by={0} dur={0} size={96} anchor="middle" />
            <Ink text="WHOLE MAP" x={510} y={662} f={frame} by={0} dur={0} size={48} anchor="middle" color={LABEL} />
          </g>
        )}
        {/* NOAA FISHERIES in a padded title box, lower left, fully typed by "Fisheries" */}
        <g opacity={titleOp * ramp(frame, fNoaa - 2, 4)}>
          <rect x={120} y={1004} width={560} height={100} rx={10} fill={ABYSS} opacity={0.78} stroke={ICE} strokeOpacity={0.7} strokeWidth={2} />
        </g>
        <g opacity={titleOp}>
          <Ink text="NOAA FISHERIES" x={150} y={1074} f={frame} by={fFish} dur={Math.max(2, fFish - fNoaa)} size={56} plate={false} />
        </g>
        {id === 's1-c' && (
          <Ink text="GULF OF ALASKA" x={lbl.x} y={lbl.y} f={frame} by={fAk} size={50} anchor="middle" color={SNOW} />
        )}
      </svg>
    </div>
  );
};
export default V141GulfRelief;
