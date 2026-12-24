import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {GULF_IMG, KODIAK_IMG, V141_META} from './V141Img';
import {PLAN_MIX, PLAN_ROCK, PLAN_SAND} from './V141Bank_img';
import {ABYSS, GOLD, ICE, LABEL, RUST, SNOW, ramp, wf} from './V141Util';
import {Block, Ink, Tag} from './V141Common';

// No.141 r2, scene "grid" (s2-c, s3-a, s3-c, s4-b, s4-c, s5-a, s5-b). s2-c dives from the real
// Kodiak shelf (DEM, no substrate on it) through nested ice neatlines, 100 km, 10 km, 1 km, to a
// 300 m patch of procedural seabed drawn to scale: ten by ten 30 m cells, the gold cell at tile (5, 5).
// Counts are drawn, never printed: 5 of 100 unmatched (95 agree), 6 of 100 sand calls hatched as wrong
// (about 94 percent precise), 22 of 100 bedrock calls hatched (about 78). A wrong call is hatched in
// place: no class flip, no stripe, no bar. The sand and rock grids share one framing and cell size.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const [PX, PY] = V141_META.P as [number, number];
const G = V141_META.gulf as [number, number, number, number];
const KB = V141_META.kodiak as [number, number, number, number];
const M_PER_LOCAL = 1018.7; // metres per map-local px at w = 3580 (6371 km / K)

const UNMATCHED = new Set([12, 37, 61, 84, 98]); // 37 sits at the edge of s3-c's frame
const SAND_WRONG = new Set([9, 23, 41, 66, 72, 89]); // tile 9 is the WRONG CALL tile
const ROCK_WRONG = new Set([9, 2, 5, 13, 18, 21, 26, 34, 39, 43, 47, 50, 58, 62, 64, 70, 76, 79, 83, 87, 91, 96]);

// the flat grid both precision shots share
const GS = 390, GX = 540 - GS / 2, GY = 720; // ends at y 1110, clear of the caption box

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

// a wrong call, hatched in place over its cell
const Hatch: React.FC<{x: number; y: number; s: number; k: number; id: string}> = ({x, y, s, k, id}) => {
  if (k <= 0) return null;
  const n = 5;
  return (
    <g opacity={k}>
      <defs><clipPath id={id}><rect x={x} y={y} width={s} height={s} /></clipPath></defs>
      <rect x={x} y={y} width={s} height={s} fill={ABYSS} opacity={0.25} />
      <g clipPath={`url(#${id})`}>
        {Array.from({length: n * 2}, (_, i) => {
          const o = ((i + 1) * s) / n - s;
          return <line key={i} x1={x + o} y1={y + s} x2={x + o + s} y2={y} stroke={RUST} strokeWidth={Math.max(2, s * 0.06)} />;
        })}
      </g>
      <rect x={x + 1.5} y={y + 1.5} width={s - 3} height={s - 3} fill="none" stroke={RUST} strokeWidth={Math.max(2, s * 0.05)} />
    </g>
  );
};

const Descent: React.FC<{film: FilmData; shot: NShot; frame: number}> = ({film, shot, frame}) => {
  const fThan = wf(film, 'l2', 'than');
  const f30 = wf(film, 'l2', '30');
  const fMet = wf(film, 'l2', 'meters');
  const end = fThan;
  const tt = EASE.inOut(clamp01((frame - shot.from) / Math.max(6, end - shot.from)));
  const z0 = Math.log(7.2), z1 = Math.log(3.0 * M_PER_LOCAL);
  const drift = 1 + 0.03 * clamp01((frame - end) / 50);
  const Zm = Math.exp(lerp(z0, z1, tt)) * drift; // screen px per map-local px
  const ppm = Zm / M_PER_LOCAL; // screen px per metre
  const cx = 540, cy = 700;
  const mapOp = 1 - clamp01((Zm - 60) / 120);
  const texOp = clamp01((Zm - 170) / 260);
  const gs = 300 * ppm; // the 300 m patch
  const gx = cx - 0.55 * gs, gy = cy - 0.55 * gs; // gold cell (tile 5, 5) centred on P
  const boxes = [100000, 10000, 1000];
  const snap = ramp(frame, f30 - 5, 6, EASE.decel); // lands on '30'
  const fOne = wf(film, 'l2', '30', 0.39); // ONE CELL set at 10.532 s, at least 6 frames after the snap
  const cell = 30 * ppm;
  const bar = ramp(frame, fMet - 8, 8);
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
        <Ink text="ONE CELL" x={510} y={cy - cell / 2 - 40} f={frame} by={fOne} dur={4} size={56} anchor="middle" />
        {bar > 0 && (
          <g>
            <line x1={cx - cell / 2} y1={cy + cell / 2 + 18} x2={cx - cell / 2 + cell * bar} y2={cy + cell / 2 + 18} stroke={ICE} strokeWidth={6} />
            <line x1={cx - cell / 2} y1={cy + cell / 2 + 6} x2={cx - cell / 2} y2={cy + cell / 2 + 30} stroke={ICE} strokeWidth={4} />
            {bar >= 1 && <line x1={cx + cell / 2} y1={cy + cell / 2 + 6} x2={cx + cell / 2} y2={cy + cell / 2 + 30} stroke={ICE} strokeWidth={4} />}
          </g>
        )}
        <Block lines={[{text: 'FINER THAN', size: 92}, {text: '30 M', size: 92}]} x={540} top={cy + cell / 2 + 46} f={frame} by={fMet} dur={8} anchor="middle" />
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

  if (id === 's3-a' || id === 's3-c') {
    const fDiff = wf(film, 'l3', 'Different');
    const fSurv = wf(film, 'l3', 'survey');
    const fYears = wf(film, 'l3', 'years');
    const f95 = wf(film, 'l3', '95');
    const fPct = wf(film, 'l3', 'percent');
    const fSim = wf(film, 'l3', 'similar');
    let s: number, x: number, y: number;
    if (id === 's3-a') {
      const k = EASE.standard(clamp01((frame - shot.from) / 24));
      s = lerp(900, 620, k);
      x = 540 - 0.55 * s; y = lerp(770, 830, k) - 0.55 * s;
    } else {
      const k = EASE.inOut(t);
      s = lerp(1900, 2050, k); // close on the gold cell, pushing in
      x = 540 - 0.55 * s; y = 780 - 0.55 * s;
    }
    const ts = s / 10;
    const passA = id === 's3-c' ? 1 : clamp01((frame - (fDiff - 2)) / Math.max(6, fSurv + 8 - fDiff));
    const passB = id === 's3-c' ? 1 : clamp01((frame - (fYears - 4)) / 12);
    const locked = id === 's3-c' ? 1 : ramp(frame, f95 - 2, 5);
    const glow = id === 's3-a' ? Math.max(0, 1 - Math.abs(frame - f95) / 12) : 0;
    const tiles: React.ReactNode[] = [];
    for (let i = 0; i < 100; i++) {
      const c = i % 10, r = Math.floor(i / 10);
      const cxp = x + c * ts, cyp = y + r * ts;
      if (cxp > W || cyp > H || cxp + ts < 0 || cyp + ts < 0) continue;
      const a = clamp01(passA * 10 - c); // year A sweeps left to right
      const b = clamp01(passB * 10 - c);
      if (a > 0 && locked < 1) tiles.push(<rect key={`a${i}`} x={cxp + 2} y={cyp + 2} width={ts - 4} height={ts - 4} fill={ICE} opacity={0.18 * a * (1 - locked)} />);
      if (b > 0 && locked < 1) tiles.push(<rect key={`b${i}`} x={cxp + 5} y={cyp + 5} width={ts - 10} height={ts - 10} fill="none" stroke="#DCEFF8" strokeWidth={3} opacity={0.7 * b * (1 - locked)} />);
      if (locked > 0) {
        if (UNMATCHED.has(i)) tiles.push(<rect key={`u${i}`} x={cxp + 4} y={cyp + 4} width={ts - 8} height={ts - 8} fill="none" stroke={RUST} strokeWidth={Math.max(4, ts * 0.04)} opacity={locked} />);
        else tiles.push(<rect key={`m${i}`} x={cxp + 2} y={cyp + 2} width={ts - 4} height={ts - 4} fill={ICE} opacity={(0.12 + 0.3 * glow) * locked} />);
      }
    }
    // the two survey sweeps in s3-a, the two years' tracks in s3-c
    const sweepA = id === 's3-a' && passA > 0 && passA < 1 ? x + s * passA : -1;
    const sweepB = id === 's3-a' && passB > 0 && passB < 1 ? x + s * passB : -1;
    const settle = id === 's3-c' ? EASE.decel(clamp01((frame - (fSim - 10)) / 12)) : 0;
    const trackA = x + 5.5 * ts;
    const trackB = x + lerp(9.5, 7.5, settle) * ts;
    body = (
      <g>
        <image href={PLAN_MIX} x={x} y={y} width={s} height={s} preserveAspectRatio="none" />
        <GridLines x={x} y={y} s={s} op={0.45} w={id === 's3-c' ? 3 : 1.5} />
        {tiles}
        {sweepA > 0 && <rect x={sweepA - 14} y={y} width={14} height={s} fill={ICE} opacity={0.6} />}
        {sweepB > 0 && <rect x={sweepB - 10} y={y} width={10} height={s} fill="#DCEFF8" opacity={0.5} />}
        {id === 's3-c' && (
          <g>
            <line x1={trackA} y1={0} x2={trackA} y2={H} stroke={ICE} strokeWidth={8} opacity={0.9} />
            <line x1={trackB} y1={0} x2={trackB} y2={H} stroke="#DCEFF8" strokeWidth={8} strokeDasharray="28 18" opacity={0.75 * settle + 0.2} />
          </g>
        )}
        <rect x={x + 5 * ts} y={y + 5 * ts} width={ts} height={ts} fill="none" stroke={GOLD} strokeWidth={id === 's3-c' ? 9 : 5} />
      </g>
    );
    if (id === 's3-a') labels = <Ink text="95% AGREE" x={540} y={Math.max(440, y - 40)} f={frame} by={fPct} dur={Math.max(4, fPct - f95)} size={94} anchor="middle" />;
  } else if (id === 's4-b' || id === 's4-c' || id === 's5-a') {
    const rock = id === 's5-a';
    const tight = id === 's4-b';
    const fc = wf(film, 'l4', 'calls');
    const fSand = wf(film, 'l4', 'sand');
    const fHit = rock ? wf(film, 'l5', '78') : wf(film, 'l4', '94');
    const fAbout = Math.max(rock ? wf(film, 'l5', 'about') : wf(film, 'l4', 'about'), shot.from + 6);
    const fPct = rock ? wf(film, 'l5', 'percent') : wf(film, 'l4', 'percent');
    // s4-b sits still from the cut; s4-c pushes slowly; s5-a holds with a breath
    const s = tight ? 600 : GS * (id === 's4-c' ? lerp(1, 1.025, EASE.inOut(t)) : lerp(1, 1.01, EASE.inOut(t)));
    const x = 540 - s / 2, y = tight ? 480 : GY - (s - GS) / 2;
    const ts = s / 10;
    const wrong = rock ? ROCK_WRONG : SAND_WRONG;
    const tiles: React.ReactNode[] = [];
    for (let i = 0; i < 100; i++) {
      const c = i % 10, r = Math.floor(i / 10);
      const cxp = x + c * ts, cyp = y + r * ts;
      if (tight) {
        const wave = (c + r) * 0.8; // one ice ripple of the model's stamp on "calls"
        const st = Math.max(0, 1 - Math.abs(frame - (fc - 6) - wave) / 4);
        if (st > 0) tiles.push(<rect key={`w${i}`} x={cxp + 2} y={cyp + 2} width={ts - 4} height={ts - 4} fill={ICE} opacity={0.5 * st} />);
        if (frame > fc - 6 + wave) tiles.push(<rect key={`d${i}`} x={cxp + ts * 0.38} y={cyp + ts * 0.38} width={ts * 0.24} height={ts * 0.24} fill={ICE} opacity={0.8} />);
      } else {
        tiles.push(<rect key={`d${i}`} x={cxp + ts * 0.38} y={cyp + ts * 0.38} width={ts * 0.24} height={ts * 0.24} fill={ICE} opacity={0.8} />);
        if (wrong.has(i)) tiles.push(<Hatch key={`h${i}`} id={`h${id}${i}`} x={cxp} y={cyp} s={ts} k={clamp01((frame - (fHit - 4 + c * 0.6)) / 6)} />);
      }
    }
    const scan = tight ? -1 : clamp01((frame - (fHit - 12)) / 16);
    const w7 = {x: x + 9 * ts + ts / 2, y: y + ts / 2};
    const wrongOn = rock ? ramp(frame, fHit, 6) : ramp(frame, fPct - 6, 6);
    body = (
      <g>
        <image href={rock ? PLAN_ROCK : PLAN_SAND} x={x} y={y} width={s} height={s} preserveAspectRatio="none" />
        <GridLines x={x} y={y} s={s} op={0.5} />
        {tiles}
        {scan > 0 && scan < 1 && (
          <g>
            <rect x={x + s * scan - 30} y={y} width={30} height={s} fill={ICE} opacity={0.22} />
            <line x1={x + s * scan} y1={y} x2={x + s * scan} y2={y + s} stroke={ICE} strokeWidth={4} />
          </g>
        )}
      </g>
    );
    labels = tight ? (
      <Ink text="SAND AND MUD" x={510} y={412} f={frame} by={fSand} dur={6} size={60} anchor="middle" />
    ) : (
      <g>
        <Ink text={rock ? 'BEDROCK' : 'SAND AND MUD'} x={137} y={392} f={frame} by={shot.from} dur={0} size={50} />
        <Block lines={[{text: rock ? 'ABOUT 78%' : 'ABOUT 94%', size: 94}, {text: 'PRECISE', size: 94}]} x={150} top={426} f={frame} by={fAbout} dur={6} />
        {wrongOn > 0 && <line x1={846} y1={420} x2={w7.x} y2={w7.y} stroke={SNOW} strokeWidth={3} opacity={0.9 * wrongOn} />}
        <Ink text="WRONG CALL" x={883} y={392} f={frame} by={rock ? fHit + 6 : fPct} dur={6} size={48} anchor="end" color={SNOW} />
      </g>
    );
  } else {
    // s5-b: pull back until the sand grid sits beside the rock grid at the same scale; on "rock" a
    // rust haze rises off the 22 hatched rock cells and a thin wisp off the 6 hatched sand cells
    const fRock = wf(film, 'l5', 'rock');
    const k = EASE.inOut(clamp01((frame - shot.from) / Math.max(6, fRock - 8 - shot.from)));
    const s = lerp(GS, 360, k);
    const rx = lerp(540 - GS / 2, 1040 - 360, k), ry = lerp(GY, 700, k);
    const sx = lerp(-360 - 20, 40, k), sy = ry;
    const rise = ramp(frame, fRock - 6, 18, EASE.decel);
    const grid = (gx: number, gy: number, img: string, wrong: Set<number>, heavy: boolean) => {
      const ts = s / 10;
      return (
        <g>
          <image href={img} x={gx} y={gy} width={s} height={s} preserveAspectRatio="none" />
          <GridLines x={gx} y={gy} s={s} op={0.5} />
          {Array.from({length: 100}, (_, i) => {
            const c = i % 10, r = Math.floor(i / 10);
            return wrong.has(i) ? <Hatch key={i} id={`b${heavy ? 'r' : 's'}${i}`} x={gx + c * ts} y={gy + r * ts} s={ts} k={1} /> : null;
          })}
          {rise > 0 && Array.from({length: 100}, (_, i) => {
            if (!wrong.has(i)) return null;
            const c = i % 10, r = Math.floor(i / 10);
            const cx = gx + c * ts + ts / 2, cy = gy + r * ts + ts / 2 - rise * (heavy ? 70 : 40);
            const rr = ts * (heavy ? 1.2 : 0.7) * (0.6 + 0.6 * rise);
            return <circle key={`z${i}`} cx={cx} cy={cy} r={rr} fill="url(#v141haze)" opacity={rise * (heavy ? 0.9 : 0.35)} />;
          })}
        </g>
      );
    };
    body = (
      <g>
        <defs>
          <radialGradient id="v141haze" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor={RUST} stopOpacity="0.85" />
            <stop offset="1" stopColor={RUST} stopOpacity="0" />
          </radialGradient>
        </defs>
        {grid(sx, sy, PLAN_SAND, SAND_WRONG, false)}
        {grid(rx, ry, PLAN_ROCK, ROCK_WRONG, true)}
      </g>
    );
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'radial-gradient(ellipse at 50% 40%, #0B2C40 0%, #06192A 45%, #020A12 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>{body}</svg>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {labels}
        <Tag text="ILLUSTRATION, TO SCALE" />
      </svg>
    </div>
  );
};
export default V141CellGrid;
