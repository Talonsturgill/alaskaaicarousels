import React from 'react';
import {W, H, FPS, clamp01, lerp, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {GOLD, PALE, HALO, MONOF, SERIFF, RT, fr, ez, bump, monoW, clampX, Captions, Tag, plateBox} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// World: the Interior ground near Fairbanks in cross-section. Surface y 700, active layer 700..880,
// permafrost below 880. The camera only scales and frames it; labels are drawn in screen space.
const SURF = 700, ACT = 880;
const CAMS: Record<string, {k: number; wx: number; wy: number; sx: number; sy: number}> = {
  s1a: {k: 1, wx: 540, wy: 640, sx: 540, sy: 790},
  s1b: {k: 1.25, wx: 470, wy: 640, sx: 540, sy: 770},
  s1c: {k: 1.6, wx: 560, wy: 725, sx: 540, sy: 770},
  s4a: {k: 1.3, wx: 540, wy: 760, sx: 540, sy: 750},
  s5a: {k: 2.1, wx: 600, wy: 1000, sx: 540, sy: 760},
  s5b: {k: 1, wx: 540, wy: 640, sx: 540, sy: 790},
};

// season: 0 frozen, 1 thawed. Thaw on "rose" (the reading climbs while the ground thaws), refreeze from "fell"
// through "refreeze", thaw again on "changes", refreeze again on "continuous", so the last frame is frozen like frame 0.
const thawAt = (f: number) =>
  ez(f, RT['l1:rose'] - 0.1, 0.6) - ez(f, RT['l1:fell'] - 0.05, 1.2) +
  ez(f, RT['l4:changes'] - 0.1, 0.7) - ez(f, RT['l5:continuous'] - 0.1, 1.0);

// the seasonal phase curve riding above the ground: baseline 650, peak 490
const sm = (u: number) => u * u * (3 - 2 * u);
const curveY = (x: number) => {
  if (x < 250) return 650;
  if (x < 420) return 650 - 160 * sm((x - 250) / 170);
  if (x < 560) return 490;
  if (x < 700) return 490 + 160 * sm((x - 560) / 140);
  return 650;
};
const CURVE: [number, number][] = [];
for (let x = 150; x <= 890; x += 5) CURVE.push([x, curveY(x)]);
let CLEN = 0;
for (let i = 1; i < CURVE.length; i++) CLEN += Math.hypot(CURVE[i][0] - CURVE[i - 1][0], CURVE[i][1] - CURVE[i - 1][1]);
const CPATH = CURVE.map(([x, y], i) => `${i ? 'L' : 'M'}${x},${y}`).join(' ');

// waves travel slower through thawed ground: integrate the speed so a packet never jumps
const POS: number[] = [0];
const posAt = (f: number) => {
  const n = Math.max(0, Math.floor(f));
  for (let i = POS.length; i <= n; i++) POS.push(POS[i - 1] + lerp(300, 165, clamp01(thawAt(i - 1))) / FPS);
  return POS[n];
};
const wavePath = (y: number, pos: number, lam: number, amp: number) => {
  let d = '';
  for (let x = -120; x <= 1200; x += 5) {
    let v = 0;
    for (let k = 0; k < 4; k++) {
      const c = ((pos + k * 400) % 1600) - 220;
      v += Math.exp(-(((x - c) / 95) ** 2));
    }
    const yy = y + Math.sin(((x - pos) * 2 * Math.PI) / lam) * amp * Math.min(1, v);
    d += `${x === -120 ? 'M' : 'L'}${x},${yy.toFixed(1)} `;
  }
  return d;
};
const tree = (x: number, h: number, sway: number) => {
  const w = h * 0.26;
  let d = `M${x},${SURF - h} `;
  for (let i = 1; i <= 5; i++) {
    const y = SURF - h + (h * i) / 5.4;
    const ww = (w * i) / 5;
    d += `L${x + ww + sway * (1 - i / 5)},${y} L${x + ww * 0.35},${y - 4} `;
  }
  d += `L${x + 4},${SURF} L${x - 4},${SURF} `;
  for (let i = 5; i >= 1; i--) {
    const y = SURF - h + (h * i) / 5.4;
    const ww = (w * i) / 5;
    d += `L${x - ww * 0.35},${y - 4} L${x - ww + sway * (1 - i / 5)},${y} `;
  }
  return d + 'Z';
};
const TREES: [number, number][] = [[-160, 120], [-60, 96], [40, 132], [118, 84], [205, 118], [330, 92], [395, 140], [540, 104],
  [625, 126], [720, 88], [812, 136], [905, 100], [985, 124], [1070, 92], [1160, 130], [1250, 100]];
const LENS: [number, number, number][] = [];
for (let i = 0; i < 34; i++) LENS.push([-300 + ((i * 263) % 1800), 905 + ((i * 97) % 520), 30 + ((i * 41) % 60)]);
// s1b's close framing puts the permafrost line at screen y 1070, so it gets its own lit lenses just below it (screen y 1080..1095, x 480..1040)
const LENS1B: [number, number, number][] = [[430, 892, 52], [545, 899, 40], [660, 893, 58], [770, 898, 44], [870, 892, 40]];
const SPECK: [number, number][] = [];
for (let i = 0; i < 40; i++) SPECK.push([-300 + ((i * 211) % 1800), 712 + ((i * 59) % 160)]);

const Label: React.FC<{x: number; y: number; t: string; size?: number; fill?: string; serif?: boolean; bold?: boolean; o?: number; anchor?: 'start' | 'middle' | 'end'}> =
  ({x, y, t, size = 48, fill = PALE, serif = false, bold = false, o = 1, anchor = 'start'}) => (
    <g opacity={o}><rect {...plateBox(x, y, t, size, anchor, serif)} rx={8} fill={HALO} opacity={0.94} />
    <text x={x} y={y} textAnchor={anchor} fill={fill} fontFamily={serif ? SERIFF : MONOF} fontSize={size}
      fontWeight={bold ? 700 : serif ? 600 : 500} stroke={HALO} strokeWidth={9} strokeLinejoin="round" paintOrder="stroke">{t}</text></g>
  );
const Tri: React.FC<{x: number; y: number; up: boolean}> = ({x, y, up}) => (
  <path d={up ? `M${x},${y} l14,-26 l14,26 Z` : `M${x},${y - 26} l28,0 l-14,26 Z`} fill={GOLD} stroke={HALO} strokeWidth={4} paintOrder="stroke" />
);

const V144Ground: React.FC<Props> = ({shot, frame}) => {
  const id = shot.shot_id;
  const c = CAMS[id] || CAMS.s1a;
  const sY = (y: number) => c.sy + (y - c.wy) * c.k;
  // nothing small is drawn within 30 px of the ILLUSTRATION tag (screen y 250..322)
  const nearTag = (y: number) => sY(y) > 215 && sY(y) < 360;
  const sX = (x: number) => c.sx + (x - c.wx) * c.k;
  const thaw = clamp01(thawAt(frame));
  const refreezing = thawAt(frame) < thawAt(frame - 1) - 1e-4;
  const t = frame / FPS;
  // curve: drawn on line 1, gone under lines 4 and 5, redrawn after the date so the loop closes on frame 0
  const curveOn = id === 's4a' || id === 's5a' ? 0 : id === 's5b' ? ez(frame, 32.68, 0.8) : 1;
  // the reading rides the curve: up on "rose", down on "fell"
  const dx = id === 's5b' ? 200 : lerp(lerp(200, 480, ez(frame, RT['l1:rose'] - 0.05, 0.42)), 720, ez(frame, RT['l1:fell'] - 0.15, 0.4));
  const dy = curveY(dx);
  const pulse = bump(frame, RT['l1:radians'] - 0.05, 0.45);
  // ground waves swell on "dominate" and hold through the network line, back to rest for the loop
  const swell = ez(frame, RT['l4:dominate'] - 0.12, 0.4) * (1 - ez(frame, 29.48, 0.6));
  const glint = ez(frame, RT['l1:permafrost'] - 0.15, 0.5);
  const glintX = lerp(-150, 1250, glint);
  const pos = posAt(frame);
  const pos2 = (frame / FPS) * 300 + 520;
  const lam = lerp(58, 34, thaw);
  const depth = thaw * (ACT - SURF);
  let front = `M-400,${SURF} L-400,${SURF + depth} `;
  for (let x = -400; x <= 1500; x += 24) {
    const j = refreezing ? ((x / 24) % 2 ? 7 : -7) : Math.sin(x * 0.03 + frame * 0.18) * 7;
    front += `L${x},${(SURF + depth + j * Math.min(1, depth / 20)).toFixed(1)} `;
  }
  front += `L1500,${SURF} Z`;
  const snow = 1 - thaw;
  // MAINLY THE GROUND lands on "ground", holds 3 s, and is gone before the network line
  const payoff = id === 's4a' ? settle(clamp01((frame - fr(RT['l4:ground']) + 2) / fr(0.35))) * (1 - ez(frame, 26.2, 0.25)) : 0;
  const net = id === 's5a' ? ez(frame, shot.from / FPS + 0.08, 0.35) : 0;
  const dateIn = id === 's5b' ? settle(clamp01((frame - fr(RT['l5:September']) + 2) / fr(0.35))) : 0;
  const dateOut = ez(frame, 32.3, 0.35);
  const sT = sY(SURF), pT = sY(ACT);
  const inY = (y: number) => y > 440 && y < 1110;
  const numW = monoW('+0.12 RAD', 96), subW = monoW('OF SEISMIC NOISE', 48);
  const numCx = Math.max(130 + numW / 2, Math.min(895 - numW / 2, sX(490)));
  const subCx = Math.max(140 + subW / 2, Math.min(885 - subW / 2, sX(490)));
  const thawX = Math.max(135, sX(130)), thawY = sY(545);
  const refX = sX(630), refY = sY(545);
  const triW = 36;
  const pOff = id === 's5a' ? 112 : id === 's4a' ? 92 : id === 's1b' ? 36 : 62;
  const sub = id !== 's4a'; // the band subtitles stay off the payoff shot so the swelled waves keep 30 px from every label
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v144sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0B141B" />
          <stop offset="1" stopColor="#2A4152" />
        </linearGradient>
        <linearGradient id="v144deep" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2E4753" />
          <stop offset="1" stopColor="#111C21" />
        </linearGradient>
      </defs>
      <rect width={W} height={H} fill="#0B141B" />
      <clipPath id="v144clip"><rect x={0} y={250} width={W} height={H - 250} /></clipPath>
      <g><g transform={`translate(${c.sx - c.wx * c.k} ${c.sy - c.wy * c.k}) scale(${c.k})`}>
        <rect x={-400} y={-200} width={1900} height={SURF + 200} fill="url(#v144sky)" />
        {/* snow falling while the ground is frozen, kept below the tag band (y 250 on screen) */}
        {Array.from({length: 84}, (_, i) => {
          const x = -120 + ((i * 197.3) % 1320) + 14 * Math.sin(frame * 0.035 + i);
          const y = 240 + ((i * 83 + frame * (1.8 + (i % 3) * 0.6)) % 470);
          if (sY(y) < 372) return null;
          return <circle key={i} cx={x} cy={y} r={4 + (i % 3) * 2} fill="#F4F7F6" opacity={0.75 * snow} />;
        })}
        {TREES.map(([x, h], i) => (
          <path key={i} d={tree(x, h, 3 * Math.sin(frame * 0.045 + i * 1.7))} fill="#0A1310" />
        ))}
        {/* the seasonal phase curve and the reading riding it */}
        <g opacity={curveOn > 0 ? 1 : 0}>
          <path d={`${CPATH} L890,650 L150,650 Z`} fill={GOLD} opacity={0.1 * curveOn} />
          <line x1={150} y1={650} x2={890} y2={650} stroke={PALE} strokeWidth={2} strokeDasharray="10 10" opacity={0.45 * curveOn} />
          <g opacity={curveOn} stroke={PALE} strokeWidth={3 + 2 * pulse} fill={PALE}>
            <line x1={490} y1={506} x2={490} y2={634} strokeDasharray="8 7" />
            <path d="M480,512 L490,496 L500,512 Z" strokeWidth={0} />
            <path d="M480,628 L490,644 L500,628 Z" strokeWidth={0} />
          </g>
          <path d={CPATH} stroke={GOLD} strokeWidth={8} fill="none" strokeLinecap="round" strokeLinejoin="round"
            strokeDasharray={CLEN} strokeDashoffset={CLEN * (1 - curveOn)} />
          <circle cx={dx} cy={dy} r={26} fill={GOLD} opacity={0.25 * curveOn} />
          <circle cx={dx} cy={dy} r={13} fill={GOLD} stroke={HALO} strokeWidth={4} opacity={curveOn} />
        </g>
        {/* tussocks and the snow on them */}
        {Array.from({length: 22}, (_, i) => {
          const x = -380 + i * 90 + ((i * 37) % 40);
          return (
            <g key={i}>
              <ellipse cx={x} cy={SURF - 6} rx={30} ry={16} fill="#3E4B34" />
              <ellipse cx={x} cy={SURF - 14} rx={22} ry={7} fill="#F4F7F6" opacity={snow} />
            </g>
          );
        })}
        <rect x={-400} y={SURF} width={1900} height={ACT - SURF} fill="#5C7581" />
        {SPECK.map(([x, y], i) => (
          <line key={i} x1={x} y1={y} x2={x + 16} y2={y - 6} stroke="#D6E6EE" strokeWidth={3} opacity={y > SURF + depth && !nearTag(y) && !(sX(x) < 820 && sY(y) > sT + 58 - 75 && sY(y) < sT + (sub ? 114 : 58) + 35) ? 0.7 : 0} />
        ))}
        <path d={front} fill="#6B5435" />
        {depth > 12 && Array.from({length: 18}, (_, i) => {
          const x = -300 + ((i * 113) % 1700);
          const y = SURF + 8 + ((i * 29 + frame * 2.2) % Math.max(1, depth - 14));
          return nearTag(y) ? null : <circle key={i} cx={x} cy={y} r={5} fill="#7FB7D6" opacity={0.85} />;
        })}
        {refreezing && Array.from({length: 22}, (_, i) => {
          const x = -300 + ((i * 89) % 1700);
          return nearTag(SURF + depth) ? null : <path key={i} d={`M${x},${SURF + depth - 10} l6,12 l-12,0 Z`} fill="#EAF6FF" opacity={0.9} />;
        })}
        <rect x={-400} y={SURF - 4} width={1900} height={12} fill="#F4F7F6" opacity={snow} />
        {[210, 470, 760, 1000, -60].map((x, i) => (
          <ellipse key={i} cx={x} cy={SURF + 2} rx={60 * thaw} ry={8 * thaw} fill="#7FB7D6" opacity={0.6 + 0.3 * Math.sin(frame * 0.2 + i)} />
        ))}
        <rect x={-400} y={ACT} width={1900} height={1100} fill="url(#v144deep)" />
        <line x1={-400} y1={ACT} x2={1500} y2={ACT} stroke="#A9C7D4" strokeWidth={3} opacity={0.6} />
        {LENS.map(([x, y, w], i) => {
          // no ice lens within 30 px of the band labels or the caption card
          const yy = sY(y);
          if (id === 's4a' || (yy > pT + pOff - 80 && yy < pT + pOff + (sub ? 92 : 32)) || yy > 1100 || (id === 's5a' && yy > 975)) return null;
          return (
          <line key={i} x1={x} y1={y} x2={x + w} y2={y} stroke="#BFE3F2" strokeLinecap="round"
            strokeWidth={6} opacity={Math.min(1, 0.3 + 0.5 * glint + 0.7 * Math.exp(-(((x - glintX) / 140) ** 2)) * (glint > 0 && glint < 1 ? 1 : 0))} />
          );
        })}
        {id === 's1b' && LENS1B.map(([x, y, w], i) => (
          <line key={`b${i}`} x1={x} y1={y} x2={x + w} y2={y} stroke="#BFE3F2" strokeLinecap="round" strokeWidth={5}
            opacity={Math.min(1, 0.3 + 0.5 * glint + 0.7 * Math.exp(-(((x - glintX) / 140) ** 2)) * (glint > 0 && glint < 1 ? 1 : 0))} />
        ))}
        {/* seismic noise travelling through both layers, kept above the caption card (screen y 1080, so a wave sits wholly above it or is not drawn, never as loose crests) */}
        <clipPath id="v144wclip"><rect x={-400} y={-400} width={1900} height={c.wy + ((id === 's4a' ? 1112 : 1080) - c.sy) / c.k + 400} /></clipPath>
        <g clipPath="url(#v144wclip)">
        <path d={wavePath(862, pos, lam, 18 * (1 + 0.8 * swell))} stroke={GOLD} strokeWidth={6 + 3 * swell} fill="none" opacity={0.75 + 0.25 * swell} />
        {id !== 's4a' && <path d={wavePath(1060, pos2, 60, 22 * (1 + 0.6 * swell))} stroke={GOLD} strokeWidth={6 + 3 * swell} fill="none" opacity={0.75 + 0.25 * swell} />}
        {/* s4a: the swell runs through both bands, so the permafrost band gets its own wave (screen y about 1065, between the label row and the caption) */}
        {id === 's4a' && <path d={wavePath(1002, pos2, 60, 10 * (1 + 0.8 * swell))} stroke={GOLD} strokeWidth={5 + 3 * swell} fill="none" opacity={0.75 + 0.25 * swell} />}
        </g>
      </g></g>
      {/* s4a: the noise source stays a small dim glow at the frame edge while the ground waves swell */}
      {id === 's4a' && (
        <g opacity={0.5 - 0.2 * swell}>
          <circle cx={1052} cy={610} r={46} fill={GOLD} opacity={0.18} />
          <circle cx={1052} cy={610} r={20} fill={GOLD} opacity={0.6} />
        </g>
      )}
      {/* labels, screen space, at least 48 px, inside x 130..895 */}
      {(id === 's1a' || id === 's5b') && <Label x={140} y={392} t="NEAR FAIRBANKS" size={52} bold />}
      {curveOn > 0 && (sY(490) - 186 > 376) && <Label x={subCx} y={sY(490) - 186} t="GEOMETRIC PHASE" o={curveOn} anchor="middle" bold />}
      {curveOn > 0 && (sY(490) - 186 > 376) && <Label x={subCx} y={sY(490) - 132} t="OF SEISMIC NOISE" o={curveOn} anchor="middle" bold />}
      {curveOn > 0 && (sY(490) - 186 > 376) && (
        <g transform={`translate(${numCx} ${sY(490) - 40}) scale(${1 + 0.12 * pulse})`} opacity={curveOn}>
          <Label x={0} y={0} t="+0.12 RAD" size={96} fill={GOLD} bold anchor="middle" />
        </g>
      )}
      {curveOn > 0 && id !== 's1c' && thawX >= 125 && thawX + triW + monoW('THAW', 48) <= 900 && inY(thawY) && (
        <g opacity={curveOn}><Tri x={thawX} y={thawY - 4} up /><Label x={thawX + triW} y={thawY} t="THAW" bold /></g>
      )}
      {curveOn > 0 && refX >= 125 && refX + triW + monoW('REFREEZE', 48) <= 900 && inY(refY) && (
        <g opacity={curveOn}><Tri x={refX} y={refY - 4} up={false} /><Label x={refX + triW} y={refY} t="REFREEZE" bold /></g>
      )}
      {id === 's1c' && <g><Tri x={632} y={441} up={false} /><Label x={668} y={445} t="REFREEZE" bold /></g>}
      {inY(sT + 58) && <Label x={140} y={sT + 58} t="ACTIVE LAYER" size={52} bold />}
      {sub && inY(sT + 114) && <Label x={140} y={sT + 114} t="thaws and refreezes yearly" serif />}
      {inY(pT + pOff) && <Label x={140} y={pT + pOff} t="PERMAFROST" size={id === 's1b' ? 48 : 52} bold />}
      {sub && inY(pT + pOff + 56) && <Label x={140} y={pT + pOff + 56} t="stays frozen" serif />}
      {inY(pT + pOff) && id === 's4a' && <Label x={895} y={pT + pOff} t="SEISMIC NOISE" fill={GOLD} anchor="end" />}
      {payoff > 0 && (
        <g opacity={Math.min(1, payoff)} transform={`translate(540 ${id === 's5a' ? 690 : 502}) scale(${lerp(0.85, 1, Math.min(1, payoff))})`}>
          <rect x={-350} y={-62} width={700} height={88} rx={14} fill={HALO} stroke={GOLD} strokeWidth={3} />
          <Label x={0} y={0} t="MAINLY THE GROUND" size={64} fill={GOLD} bold anchor="middle" />
        </g>
      )}
      {net > 0 && (
        <g opacity={net}>
          <Label x={140} y={1040} t="THE NETWORK" size={56} bold />
          <Label x={140} y={1100} t="KEEPS LISTENING" size={56} bold />
        </g>
      )}
      {dateIn > 0 && (
        <g opacity={Math.min(1, dateIn) * (1 - dateOut)} transform={`translate(512 ${580 - 40 * dateOut}) scale(${lerp(0.8, 1, Math.min(1, dateIn))})`}>
          {/* the date at 92 px (T5: 90 px or more) on two lines, chip x 132..892 */}
          <rect x={-380} y={-140} width={760} height={190} rx={16} fill={GOLD} />
          <text x={0} y={-76} textAnchor="middle" fill={HALO} fontFamily={MONOF} fontSize={52} fontWeight={700}>UNTIL</text>
          <text x={0} y={22} textAnchor="middle" fill={HALO} fontFamily={MONOF} fontSize={92} fontWeight={700} letterSpacing={-4}>SEPTEMBER 2027</text>
        </g>
      )}
    </svg>
    <Tag />
    <Captions frame={frame} />
    </>
  );
};
export default V144Ground;
