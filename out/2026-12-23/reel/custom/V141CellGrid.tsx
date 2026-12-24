import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {GULF_IMG, KODIAK_IMG, V141_META} from './V141Img';
import {PLAN_MIX, PLAN_ROCK, PLAN_SAND} from './V141Bank_img';
import {ABYSS, GOLD, ICE, RUST, SNOW, pick, ramp, wf} from './V141Util';
import {Ink, Tag} from './V141Common';

// No.141, scene "grid" (s2-c, s3-a, s4-b, s4-c, s5-a). s2-c dives from the real Kodiak shelf (DEM,
// no substrate on it) through nested ice neatlines, 100 km, 10 km, 1 km, to a 300 m patch of
// procedural seabed drawn to scale: ten by ten 30 m cells, the gold cell at tile (5, 5). Tiles are
// counted, never printed: 5 unmatched of 100 (95 agree), 6 of 100 sand calls flip to rock (94), 22 of
// 100 bedrock calls flip to sand (78).

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const [PX, PY] = V141_META.P as [number, number];
const G = V141_META.gulf as [number, number, number, number];
const KB = V141_META.kodiak as [number, number, number, number];
const M_PER_LOCAL = 1018.7; // metres per map-local px at w = 3580 (6371 km / K)

const UNMATCHED = pick(100, 5, 951);
const SAND_FLIP = pick(100, 6, 946);
const ROCK_FLIP = pick(100, 22, 978);

// one tile of a 1000 px, ten by ten texture, drawn at (x, y) size s, flipping by p (0..1) to `other`
const Tile: React.FC<{img: string; other: string; i: number; x: number; y: number; s: number; p: number}> = ({img, other, i, x, y, s, p}) => {
  const col = i % 10, row = Math.floor(i / 10);
  const sx = Math.abs(Math.cos(Math.PI * p));
  const src = p < 0.5 ? img : other;
  const cx = x + s / 2;
  return (
    <g transform={`translate(${cx} 0) scale(${Math.max(0.02, sx)} 1) translate(${-cx} 0)`}>
      <svg x={x} y={y} width={s} height={s} viewBox={`${col * 100} ${row * 100} 100 100`} preserveAspectRatio="none">
        <image href={src} x={0} y={0} width={1000} height={1000} />
      </svg>
      <rect x={x} y={y} width={s} height={s} fill="none" stroke={p >= 0.5 ? SNOW : ICE} strokeWidth={p >= 0.5 ? 3 : 1} opacity={p >= 0.5 ? 0.9 : 0.4} />
    </g>
  );
};

const GridLines: React.FC<{x: number; y: number; s: number; color?: string; op?: number; w?: number}> = ({x, y, s, color = ICE, op = 0.5, w = 1.5}) => (
  <g opacity={op}>
    {Array.from({length: 11}, (_, k) => (
      <g key={k}>
        <line x1={x + (k * s) / 10} y1={y} x2={x + (k * s) / 10} y2={y + s} stroke={color} strokeWidth={w} />
        <line x1={x} y1={y + (k * s) / 10} x2={x + s} y2={y + (k * s) / 10} stroke={color} strokeWidth={w} />
      </g>
    ))}
  </g>
);

const Descent: React.FC<{film: FilmData; shot: NShot; frame: number}> = ({film, shot, frame}) => {
  const f30 = wf(film, 'l2', '30');
  const end = f30 - 2;
  const tt = EASE.inOut(clamp01((frame - shot.from) / Math.max(6, end - shot.from)));
  const z0 = Math.log(7.2), z1 = Math.log(3.0 * M_PER_LOCAL);
  const drift = 1 + 0.04 * clamp01((frame - end) / 50);
  const Zm = Math.exp(lerp(z0, z1, tt)) * drift; // screen px per map-local px
  const ppm = Zm / M_PER_LOCAL; // screen px per metre
  const cx = 540, cy = 640;
  const mapOp = 1 - clamp01((Zm - 60) / 120);
  const texOp = clamp01((Zm - 170) / 260);
  const gs = 300 * ppm; // the 300 m patch
  const gx = cx - 0.55 * gs, gy = cy - 0.55 * gs; // gold cell (tile 5, 5) centred on P
  const boxes = [100000, 10000, 1000];
  const snap = ramp(frame, f30 - 1, 6, EASE.decel);
  const cell = 30 * ppm;
  return (
    <>
      {mapOp > 0 && (
        <div style={{position: 'absolute', left: 0, top: 0, transformOrigin: '0 0', opacity: mapOp,
          transform: `translate(${cx}px, ${cy}px) scale(${Zm}) translate(${-PX}px, ${-PY}px)`}}>
          <img src={GULF_IMG} style={{position: 'absolute', left: G[0], top: G[1], width: G[2] - G[0], height: G[3] - G[1]}} />
          <img src={KODIAK_IMG} style={{position: 'absolute', left: KB[0], top: KB[1], width: KB[2] - KB[0], height: KB[3] - KB[1]}} />
        </div>
      )}
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {texOp > 0 && (
          <g opacity={texOp}>
            <image href={PLAN_MIX} x={gx} y={gy} width={gs} height={gs} preserveAspectRatio="none" />
            <GridLines x={gx} y={gy} s={gs} op={0.55 * texOp} />
          </g>
        )}
        {boxes.map((m) => {
          const s = m * ppm;
          if (s < 14 || s > 4000) return null;
          const op = clamp01((2600 - s) / 1400) * clamp01((s - 14) / 30);
          return <rect key={m} x={cx - s / 2} y={cy - s / 2} width={s} height={s} fill="none" stroke={ICE} strokeWidth={3} opacity={op} />;
        })}
        {gs > 10 && <rect x={gx} y={gy} width={gs} height={gs} fill="none" stroke={ICE} strokeWidth={3} opacity={1 - texOp * 0.5} />}
        {mapOp > 0.02 && <circle cx={cx} cy={cy} r={5} fill={GOLD} opacity={mapOp} />}
        {snap > 0 && (
          <rect x={cx - (cell / 2) * lerp(2.4, 1, snap)} y={cy - (cell / 2) * lerp(2.4, 1, snap)} width={cell * lerp(2.4, 1, snap)} height={cell * lerp(2.4, 1, snap)}
            fill={GOLD} fillOpacity={0.12} stroke={GOLD} strokeWidth={6} opacity={snap} />
        )}
        <Ink text="FINER THAN 30 M" x={540} y={cy + cell / 2 + 92} f={frame} at={f30} size={54} anchor="middle" />
        {texOp > 0 && <Tag text="ILLUSTRATION, TO SCALE" opacity={texOp} />}
      </svg>
    </>
  );
};

const V141CellGrid: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const t = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  if (id === 's2-c') {
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: ABYSS}}>
        <Descent film={film} shot={shot} frame={frame} />
      </div>
    );
  }
  let body: React.ReactNode = null;
  let labels: React.ReactNode = null;
  let wrap: React.CSSProperties = {};
  if (id === 's3-a') {
    const f95 = wf(film, 'l3', '95');
    const k = EASE.standard(t);
    const s = lerp(900, 740, k);
    const x = 540 - 0.55 * s, y = lerp(640, 680, k) - 0.55 * s;
    const low = EASE.inOut(clamp01((frame - shot.from - 4) / Math.max(1, f95 - shot.from - 4)));
    const ls = lerp(1.3, 1, low);
    const locked = ramp(frame, f95, 5);
    const glow = Math.max(0, 1 - Math.abs(frame - f95 - 3) / 12);
    const ts = s / 10;
    body = (
      <g>
        <image href={PLAN_MIX} x={x} y={y} width={s} height={s} preserveAspectRatio="none" />
        <GridLines x={x} y={y} s={s} op={0.45} />
        {/* the second survey year, paler ice, lowering onto the first */}
        <g transform={`translate(${x + s / 2} ${y + s / 2}) scale(${ls}) translate(${-x - s / 2} ${-y - s / 2})`} opacity={lerp(0.25, 1, low)}>
          <rect x={x} y={y} width={s} height={s} fill="#DCEFF8" opacity={0.16 * (1 - locked)} />
          <GridLines x={x} y={y} s={s} color="#DCEFF8" op={0.8 * (1 - 0.5 * locked)} w={2.5} />
        </g>
        {locked > 0 && Array.from({length: 100}, (_, i) => {
          const c = i % 10, r = Math.floor(i / 10);
          if (UNMATCHED.has(i)) return <rect key={i} x={x + c * ts + 3} y={y + r * ts + 3} width={ts - 6} height={ts - 6} fill="none" stroke={RUST} strokeWidth={4} opacity={locked} />;
          return <rect key={i} x={x + c * ts + 2} y={y + r * ts + 2} width={ts - 4} height={ts - 4} fill={ICE} opacity={0.1 * locked + 0.3 * glow} />;
        })}
        <rect x={x + 5 * ts} y={y + 5 * ts} width={ts} height={ts} fill="none" stroke={GOLD} strokeWidth={5} />
      </g>
    );
    labels = <Ink text="95% AGREE" x={540} y={y - 56} f={frame} at={f95} size={64} anchor="middle" />;
  } else if (id === 's4-b' || id === 's4-c') {
    const fc = wf(film, 'l4', 'calls');
    const f94 = wf(film, 'l4', '94');
    const tight = id === 's4-b';
    const k = EASE.standard(t);
    const s = tight ? lerp(1250, 1300, k) : lerp(740, 780, k);
    const x = 540 - s / 2, y = tight ? 760 - s / 2 : 690 - s / 2;
    const ts = s / 10;
    // stamp ripple on "calls": a single ice wave across the tiles from the top-left corner
    const tiles: React.ReactNode[] = [];
    for (let i = 0; i < 100; i++) {
      const c = i % 10, r = Math.floor(i / 10);
      const flipAt = f94 - 3 + c * 0.8;
      const p = !tight && SAND_FLIP.has(i) ? clamp01((frame - flipAt) / 8) : 0;
      if (p > 0) tiles.push(<Tile key={i} img={PLAN_SAND} other={PLAN_ROCK} i={i} x={x + c * ts} y={y + r * ts} s={ts} p={p} />);
      const wave = (c + r) * 0.9;
      const st = Math.max(0, 1 - Math.abs(frame - (fc - 2) - wave) / 4);
      if (st > 0) tiles.push(<rect key={`w${i}`} x={x + c * ts + 2} y={y + r * ts + 2} width={ts - 4} height={ts - 4} fill={ICE} opacity={0.45 * st} />);
    }
    // check ping, an ice scan line crossing the stamped tiles
    const scan = clamp01((frame - (f94 - 14)) / 24);
    body = (
      <g>
        <image href={PLAN_SAND} x={x} y={y} width={s} height={s} preserveAspectRatio="none" />
        <GridLines x={x} y={y} s={s} op={0.5} />
        {tiles}
        {!tight && scan > 0 && scan < 1 && (
          <g>
            <rect x={x + s * scan - 30} y={y} width={30} height={s} fill={ICE} opacity={0.22} />
            <line x1={x + s * scan} y1={y} x2={x + s * scan} y2={y + s} stroke={ICE} strokeWidth={4} />
          </g>
        )}
      </g>
    );
    labels = (
      <g>
        <Ink text="SAND AND MUD" x={540} y={tight ? 200 : 196} f={frame} at={tight ? fc : shot.from - 30} size={60} anchor="middle" />
        {!tight && <Ink text="94%" x={540} y={278} f={frame} at={f94} size={74} anchor="middle" color={SNOW} />}
      </g>
    );
  } else {
    // s5-a, reverse across the boundary: the bedrock calls, tilted, seen from the rock side
    const f78 = wf(film, 'l5', '78');
    const s = 820;
    const x = 540 - s / 2, y = 0;
    const ts = s / 10;
    const tiles: React.ReactNode[] = [];
    for (let i = 0; i < 100; i++) {
      const c = i % 10;
      const flipAt = f78 - 4 + c * 0.9;
      const p = ROCK_FLIP.has(i) ? clamp01((frame - flipAt) / 8) : 0;
      if (p > 0) tiles.push(<Tile key={i} img={PLAN_ROCK} other={PLAN_SAND} i={i} x={x + c * ts} y={y + Math.floor(i / 10) * ts} s={ts} p={p} />);
    }
    const scan = clamp01((frame - (f78 - 16)) / 26);
    const rot = lerp(-6, 4, EASE.inOut(t));
    wrap = {transformOrigin: '540px 410px', transform: `translate(0px, 300px) perspective(1300px) rotateX(38deg) rotateZ(${rot}deg)`};
    body = (
      <g>
        <image href={PLAN_ROCK} x={x} y={y} width={s} height={s} preserveAspectRatio="none" />
        <GridLines x={x} y={y} s={s} op={0.5} />
        {tiles}
        {scan > 0 && scan < 1 && (
          <g>
            <rect x={x + s * scan - 36} y={y} width={36} height={s} fill={ICE} opacity={0.22} />
            <line x1={x + s * scan} y1={y} x2={x + s * scan} y2={y + s} stroke={ICE} strokeWidth={4} />
          </g>
        )}
      </g>
    );
    labels = (
      <g>
        <Ink text="BEDROCK" x={150} y={250} f={frame} at={shot.from - 30} size={66} />
        <Ink text="78%" x={470} y={250} f={frame} at={f78} size={66} />
      </g>
    );
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'radial-gradient(ellipse at 50% 40%, #0B2C40 0%, #06192A 45%, #020A12 100%)'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, ...wrap}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>{body}</svg>
      </div>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {labels}
        <Tag text="ILLUSTRATION, TO SCALE" />
      </svg>
    </div>
  );
};
export default V141CellGrid;
