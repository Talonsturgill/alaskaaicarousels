import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO} from '../props/props';
import {GULF_IMG, HAZE_IMG, KODIAK_IMG, LATTICE, V141_META} from './V141Img';
import {ABYSS, ICE, LABEL, RUST, SNOW, plane, planeCss, ramp, wf} from './V141Util';
import {GoldPoint, Ink} from './V141Common';

// No.141, scene "gulf" (s1-a, s1-b, s1-c). The real Gulf of Alaska floor: ak-npacific-dem with the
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

const along = (i: number): [number, number] => [PX + D[0] * i * STEP, PY + D[1] * i * STEP];

type View = {fx: number; fy: number; s: number; tilt: number; sx: number; sy: number};

const view = (id: string, t: number): View => {
  if (id === 's1-a') {
    const k = EASE.standard(t);
    return {fx: lerp(2300, 2252, k), fy: lerp(1440, 1492, k), s: lerp(0.98, 1.22, k), tilt: 0, sx: 540, sy: 700};
  }
  if (id === 's1-b') {
    const k = EASE.inOut(t);
    const [ax, ay] = along(lerp(-6, 16, k));
    return {fx: ax, fy: ay, s: lerp(3.0, 3.35, k), tilt: 0, sx: 540, sy: 640};
  }
  const k = EASE.inOut(t);
  const [ax, ay] = along(lerp(16, 34, k));
  return {fx: ax, fy: ay, s: lerp(3.35, 1.9, k), tilt: lerp(0, 54, k), sx: 540, sy: lerp(640, 760, k)};
};

const V141GulfRelief: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const t = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const v = view(id, t);
  const o = {ox: v.fx, oy: v.fy, sx: v.sx, sy: v.sy, s: v.s, tilt: v.tilt, persp: 4000};
  const f12 = wf(film, 'l1', '12');
  const fNoaa = wf(film, 'l1', 'NOAA', 0.2);
  const fAI = wf(film, 'l1', 'AI');
  const fAk = wf(film, 'l1', 'Alaska');
  const fFloor = wf(film, 'l1', 'floor');

  // rust haze: spreads from P on "12"
  const hz = ramp(frame, f12 - 2, 20);
  const hzR = 40 + 1100 * hz;
  const hazeOp = id === 's1-a' ? 0.85 : 0.55;
  const pmx = PX - G[0];
  const pmy = PY - G[1];
  const mask = `radial-gradient(circle at ${pmx}px ${pmy}px, black ${hzR * 0.75}px, transparent ${hzR}px)`;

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
    const drop = Math.min(5200, Math.max(0, -z)) / 5200 * 70 * sag; // drape: the lattice follows the floor down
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

  const p = plane(PX, PY, o);
  // ping ring, already expanding at frame 0
  const period = 42;
  const ph = ((frame + 14) % period) / period;
  const ph2 = ((frame + 14 + period / 2) % period) / period;
  const lbl = plane(GULF_LABEL_LOCAL[0], GULF_LABEL_LOCAL[1], o);
  const titleOp = id === 's1-c' ? 1 - ramp(frame, shot.from + 6, 18) : 1;

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: ABYSS}}>
      <div style={{...planeCss(o), width: 4000, height: 3000}}>
        <img src={GULF_IMG} style={{position: 'absolute', left: G[0], top: G[1], width: G[2] - G[0], height: G[3] - G[1]}} />
        <img src={KODIAK_IMG} style={{position: 'absolute', left: KB[0], top: KB[1], width: KB[2] - KB[0], height: KB[3] - KB[1],
          WebkitMaskImage: 'radial-gradient(ellipse at 50% 50%, black 62%, transparent 72%)', opacity: clamp01((v.s - 1.4) / 1.0)}} />
        <img src={HAZE_IMG} style={{position: 'absolute', left: G[0], top: G[1], width: G[2] - G[0], height: G[3] - G[1],
          WebkitMaskImage: mask, opacity: hz > 0 ? hazeOp : 0}} />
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
        {id === 's1-a' && (
          <g>
            <line x1={p.x} y1={p.y + 26} x2={p.x} y2={p.y + 26 + 120 * ramp(frame, f12, 8)} stroke={SNOW} strokeWidth={2} opacity={0.8} />
            <Ink text="ABOUT 12% ERROR" x={540} y={p.y + 222} f={frame} at={f12} size={64} anchor="middle" accent={RUST} />
          </g>
        )}
        <g opacity={titleOp}>
          {frame >= fNoaa - 1 && (
            <g opacity={ramp(frame, fNoaa - 1, 6)}>
              <rect x={64} y={176} width={560} height={2} fill={ICE} opacity={0.8} />
              <rect x={64} y={300} width={560 * ramp(frame, fNoaa - 1, 10)} height={2} fill={ICE} opacity={0.8} />
            </g>
          )}
          <Ink text="NOAA FISHERIES" x={84} y={272} f={frame} at={fNoaa - 1} size={56} plate={false} />
        </g>
        {id === 's1-c' && (
          <Ink text="GULF OF ALASKA" x={lbl.x} y={lbl.y} f={frame} at={fAk} size={50} anchor="middle" color={SNOW} />
        )}
      </svg>
    </div>
  );
};
export default V141GulfRelief;
