import React from 'react';
import {EASE, W, H, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const ORANGE = '#E2563E';
const NAVY = '#0F1C2E';
const CREAM = '#F3EEDF';
const INKC = '#1B1A22';
const ROCK = '#8A6A55';
const ROCK2 = '#6E5444';
const SNOW = '#DDE6EF';
const RIVER = '#5B8FC2';
const GLOW = '#F6C552';

const prog = (f: number, at: number, d: number, ease = EASE.standard) => ease(clamp01((f - at) / Math.max(1, sec(d))));
const pulse = (f: number, at: number, d: number) => Math.max(0, 1 - Math.abs(f - at) / Math.max(1, sec(d)));

/* ---------- shared pieces ---------- */

const Sky: React.FC<{f: number; top?: string; bot?: string}> = ({f, top = '#13233A', bot = '#3A5578'}) => (
  <g>
    <defs>
      <linearGradient id="v3sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={top} />
        <stop offset="1" stopColor={bot} />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={W} height={H} fill="url(#v3sky)" />
    {[0, 1, 2].map((i) => {
      const x = ((f * (1.2 + i * 0.5) + i * 420) % 1500) - 300;
      return <ellipse key={i} cx={x} cy={360 + i * 130} rx={260} ry={34} fill="#FFFFFF" opacity={0.07} />;
    })}
  </g>
);

const Snowfall: React.FC<{f: number; n?: number; big?: boolean}> = ({f, n = 70, big = false}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const sp = 2.2 + (i % 5) * 0.7;
      const x0 = (i * 137.5) % W;
      const y = ((f * sp + i * 97) % 1300) + 40;
      const x = x0 + Math.sin((f + i * 11) / 18) * 22;
      const r = (big ? 6 : 3.5) + (i % 3) * 2;
      return <circle key={i} cx={x} cy={y} r={r} fill="#FFFFFF" opacity={0.75} />;
    })}
  </g>
);

const House: React.FC<{x: number; y: number; s?: number; lit: number; c?: string}> = ({x, y, s = 1, lit, c = '#5C4A3E'}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-34} y={-44} width={68} height={44} fill={c} />
    <path d="M -42 -42 L 0 -78 L 42 -42 Z" fill="#E9EEF3" />
    <rect x={-20} y={-32} width={16} height={16} fill={lit > 0 ? GLOW : '#2A2F3A'} opacity={0.35 + 0.65 * lit} />
    <rect x={6} y={-32} width={16} height={16} fill={lit > 0 ? GLOW : '#2A2F3A'} opacity={0.35 + 0.65 * lit} />
  </g>
);

const Town: React.FC<{x: number; y: number; s?: number; lit: number; f: number}> = ({x, y, s = 1, lit, f}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {[[-120, 0, '#5C4A3E'], [-30, 12, '#4D5A6E'], [60, -4, '#6B3E36'], [150, 10, '#4F5B48'], [-80, 52, '#4D5A6E'], [20, 60, '#5C4A3E'], [118, 56, '#6B3E36']].map(([hx, hy, c], i) => (
      <House key={i} x={hx as number} y={hy as number} lit={clamp01(lit * 1.4 - i * 0.06)} c={c as string} />
    ))}
    {lit > 0.2 && [0, 1, 2].map((i) => (
      <circle key={i} cx={-120 + 6 + i * 4} cy={-96 - ((f * 1.5 + i * 22) % 70)} r={10 + i * 3} fill="#C9D3DE" opacity={0.25} />
    ))}
  </g>
);

const Drone: React.FC<{x: number; y: number; s?: number; f: number; spin?: boolean}> = ({x, y, s = 1, f, spin = true}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M -70 -6 L 70 -6" stroke="#2A2C34" strokeWidth={10} strokeLinecap="round" />
    <rect x={-30} y={-20} width={60} height={30} rx={10} fill="#E3E7EC" />
    <rect x={-30} y={-6} width={60} height={6} fill={ORANGE} />
    <circle cx={0} cy={16} r={9} fill="#2A2C34" />
    {[-70, 70].map((cx) => (
      <g key={cx}>
        <rect x={cx - 4} y={-22} width={8} height={18} fill="#2A2C34" />
        <ellipse cx={cx} cy={-24} rx={spin ? 46 * Math.abs(Math.cos(f * 1.7 + cx)) + 6 : 40} ry={5} fill="#8A909C" opacity={0.85} />
      </g>
    ))}
  </g>
);

const Dock: React.FC<{x: number; y: number; s?: number; open: number; f: number; drone?: boolean; lights?: number}> = ({x, y, s = 1, open, f, drone = true, lights = 0}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={6} rx={150} ry={14} fill="#000" opacity={0.22} />
    <rect x={-120} y={-90} width={240} height={92} rx={10} fill="#C9CFD6" />
    <rect x={-120} y={-30} width={240} height={10} fill={ORANGE} />
    <circle cx={92} cy={-58} r={8} fill={lights > 0 ? '#7FE0B0' : '#55606C'} />
    {drone && open > 0.3 && <Drone x={0} y={-100 - 10 * open} s={0.9} f={f} spin={false} />}
    <g transform={`rotate(${-80 * open} -120 -90)`}>
      <rect x={-124} y={-104} width={124} height={18} rx={6} fill="#9AA3AD" />
    </g>
    <g transform={`rotate(${80 * open} 120 -90)`}>
      <rect x={0} y={-104} width={124} height={18} rx={6} fill="#9AA3AD" />
    </g>
  </g>
);

const Label: React.FC<{x: number; y: number; text: string; k: number; size?: number; color?: string; bg?: string; anchor?: 'start' | 'middle' | 'end'}> = ({x, y, text, k, size = 52, color = '#FFFFFF', bg = 'rgba(15,28,46,0.82)', anchor = 'middle'}) => {
  if (k <= 0) return null;
  const wdt = text.length * size * 0.62 + 44;
  const bx = anchor === 'middle' ? x - wdt / 2 : anchor === 'end' ? x - wdt : x - 22;
  return (
    <g opacity={Math.min(1, k * 1.5)} transform={`translate(0 ${(1 - k) * 18})`}>
      <rect x={bx} y={y - size * 0.98} width={wdt} height={size * 1.4} rx={10} fill={bg} />
      <text x={x} y={y} textAnchor={anchor} fontFamily={MONO} fontWeight={700} fontSize={size} fill={color} letterSpacing={1}>{text}</text>
    </g>
  );
};

const Stamp: React.FC<{x: number; y: number; text: string; k: number; size?: number; color?: string; rot?: number}> = ({x, y, text, k, size = 64, color = '#C9302C', rot = -7}) => {
  if (k <= 0) return null;
  const sc = lerp(1.7, 1, k);
  const wdt = text.length * size * 0.66 + 60;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sc})`} opacity={Math.min(1, k * 1.6)}>
      <rect x={-wdt / 2} y={-size * 0.95} width={wdt} height={size * 1.5} rx={12} fill="rgba(243,238,223,0.85)" stroke={color} strokeWidth={8} />
      <text x={0} y={size * 0.18} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={size} fill={color} letterSpacing={2}>{text}</text>
    </g>
  );
};

/* a person, drawn flat for this story, no face detail */
const Person: React.FC<{x: number; y: number; s?: number; coat?: string; hat?: string; step?: number; arm?: number; kneel?: number; look?: number; children?: React.ReactNode}> = ({x, y, s = 1, coat = '#2E4A78', hat = '#C9302C', step = 0, arm = 0, kneel = 0, look = 0, children}) => {
  const sw = Math.sin(step) * 16;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={4} rx={60} ry={9} fill="#000" opacity={0.2} />
      {kneel > 0.5 ? (
        <g>
          <path d="M -18 -70 L -40 -20 L -10 -4 L 30 -4" stroke="#1F2F4D" strokeWidth={22} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        </g>
      ) : (
        <g>
          <path d={`M -10 -90 L ${-16 + sw} -2`} stroke="#1F2F4D" strokeWidth={22} strokeLinecap="round" />
          <path d={`M 10 -90 L ${16 - sw} -2`} stroke="#1F2F4D" strokeWidth={22} strokeLinecap="round" />
        </g>
      )}
      <g transform={`translate(0 ${kneel > 0.5 ? 26 : 0})`}>
        <path d="M -34 -96 Q -40 -170 -20 -196 L 20 -196 Q 40 -170 34 -96 Z" fill={coat} />
        <path d={`M 24 -180 Q ${50 + arm * 10} ${-150 - arm * 60} ${56 + arm * 6} ${-120 - arm * 90}`} stroke={coat} strokeWidth={20} fill="none" strokeLinecap="round" />
        <circle cx={56 + arm * 6} cy={-120 - arm * 90} r={10} fill="#C99B7A" />
        <path d={`M -24 -180 Q -44 -150 -40 -116`} stroke={coat} strokeWidth={20} fill="none" strokeLinecap="round" />
        <g transform={`rotate(${look} 0 -222)`}>
          <circle cx={0} cy={-222} r={28} fill="#C99B7A" />
          <path d="M -30 -230 Q 0 -268 30 -230 L 34 -224 L -34 -224 Z" fill={hat} />
        </g>
        {children}
      </g>
    </g>
  );
};

/* ---------- the slope, frame 0 and the payoff ---------- */

const MASS = 'M 600 470 Q 700 430 820 470 Q 900 540 880 640 Q 790 700 690 680 Q 610 620 600 470 Z';

const SlopeScene: React.FC<{f: number; lit: number; mass: number; count: number; droneT: number; sight: number; stamp: number; dockOpen: number}> = ({f, lit, mass, count, droneT, sight, stamp, dockOpen}) => {
  // drone path from the dock up past the sight line toward the rock mass
  const dx = lerp(470, 760, EASE.inOut(droneT));
  const dy = lerp(838, 560, EASE.inOut(droneT)) - Math.sin(droneT * Math.PI) * 60;
  const creep = (f % 60) / 60;
  return (
    <g>
      <Sky f={f} />
      <path d="M 0 1010 L 180 960 L 380 900 L 520 820 L 640 600 L 760 380 L 880 330 L 1080 420 L 1080 1010 Z" fill="#4A607E" />
      <path d="M 760 380 L 880 330 L 960 370 L 900 400 L 820 390 Z" fill={SNOW} opacity={0.9} />
      <path d="M 520 820 L 640 600 L 760 380 L 1080 420 L 1080 1010 L 380 1010 Z" fill="#56677F" opacity={0.6} />
      <path d={MASS} fill={ORANGE} opacity={0.25 + 0.35 * mass} stroke={ORANGE} strokeWidth={6} strokeDasharray="18 10" strokeDashoffset={-f * 1.5} />
      {[0, 1, 2].map((i) => {
        const t = (creep + i / 3) % 1;
        return <path key={i} d={`M ${660 + i * 60} ${500 + t * 120} l -24 34 m 0 0 l 30 4`} stroke="#FFD3C7" strokeWidth={5} fill="none" opacity={(0.3 + 0.5 * mass) * Math.sin(t * Math.PI)} />;
      })}
      <rect x={0} y={1000} width={W} height={H - 1000} fill="#2B3A4F" />
      <path d="M 0 1060 Q 400 1040 1080 1080 L 1080 1110 Q 400 1072 0 1092 Z" fill={RIVER} opacity={0.85} />
      <rect x={0} y={1020} width={W} height={12} fill="#7D8794" />
      <Town x={250} y={1000} s={0.95} lit={lit} f={f} />
      {sight > 0 && (
        <g opacity={sight}>
          <circle cx={470} cy={900} r={16} fill="none" stroke="#FFFFFF" strokeWidth={4} />
          <path d={`M 470 900 L ${lerp(470, 640, sight)} ${lerp(900, 690, sight)}`} stroke="#FFFFFF" strokeWidth={5} strokeDasharray="14 10" />
          <path d="M 600 640 L 680 740" stroke="#FFFFFF" strokeWidth={4} opacity={0.6} />
        </g>
      )}
      <Dock x={470} y={900} s={0.42} open={dockOpen} f={f} drone={false} lights={dockOpen} />
      <Drone x={dx} y={dy} s={0.55} f={f} spin={droneT > 0} />
      {count > 0 && (
        <g opacity={Math.min(1, count * 1.4)} transform={`translate(540 420) scale(${lerp(1.25, 1, count)}) translate(-540 -420)`}>
          <text x={540} y={410} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={104} fill={ORANGE}>130 MILLION</text>
          <text x={540} y={478} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={54} fill="#E7EEF5" letterSpacing={4}>CUBIC YARDS</text>
        </g>
      )}
      <Stamp x={540} y={300} text="PROPOSED PART 108" k={stamp} size={44} rot={-5} />
    </g>
  );
};

/* ---------- the component ---------- */

const V3Slope: React.FC<Props> = ({film, shot, frame: f}) => {
  const at = (line: string, word: string, occurrence = 1) => resolveAt({line, word, occurrence}, film.timing);
  const id = shot.shot_id;
  const s0 = shot.from;
  const s1 = shot.from + shot.dur;
  const life = clamp01((f - s0) / Math.max(1, s1 - s0));
  const mv = String(shot.move || '');
  let push = 1;
  let truck = 0;
  if (/push|creep/.test(mv)) push = lerp(1, 1.06, EASE.inOut(life));
  if (/truck/.test(mv)) truck = lerp(0, -36, EASE.inOut(life));
  let body: React.ReactNode = null;
  let snow = true;

  if (id === 's1a' || id === 's6b') {
    const first = id === 's1a';
    if (first) {
      const tV = at('l1', 'View');
      const tM = at('l1', 'million');
      body = <SlopeScene f={f} lit={prog(f, tV - sec(0.15), 0.3)} mass={prog(f, sec(0.4), 1.6, EASE.inOut)} count={prog(f, tM - sec(0.08), 0.25, EASE.decel)} droneT={0} sight={0} stamp={0} dockOpen={0} />;
    } else {
      const tO = at('l6', 'open');
      const tB = at('l6', 'beyond');
      const tL = at('l6', 'line');
      const lift = prog(f, tO - sec(0.25), 0.4);
      // the drone crosses the sight line on beyond
      const droneT = clamp01((f - (tO - sec(0.1))) / Math.max(1, (tB - (tO - sec(0.1))) * 1.55));
      body = <SlopeScene f={f} lit={1} mass={0.6} count={0} droneT={droneT * lift} sight={prog(f, s0, 0.5)} stamp={prog(f, tL - sec(0.1), 0.15, EASE.decel)} dockOpen={lift} />;
    }
  } else if (id === 's1b') {
    const tU = at('l1', 'unstable');
    const tE = at('l1', 'estimate');
    const crack = prog(f, tU - sec(0.2), 0.5, EASE.inOut);
    const shift = prog(f, tU, 2.2, EASE.inOut);
    const cols = 6;
    const rows = 6;
    const sz = 150;
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#2B2420" />
        {Array.from({length: cols * rows}).map((_, i) => {
          const c = i % cols;
          const r = Math.floor(i / cols);
          const jx = (crack * (8 + ((i * 37) % 13)) + shift * (10 + r * 6)) * (c % 2 ? 1 : 0.7);
          const jy = crack * ((i * 53) % 9) + shift * (14 + c * 4);
          const x = 90 + c * sz + jx;
          const y = 330 + r * sz * 0.8 + jy;
          return (
            <g key={i}>
              <path d={`M ${x} ${y + 26} L ${x + 26} ${y} L ${x + sz} ${y} L ${x + sz - 26} ${y + 26} Z`} fill="#A98468" />
              <rect x={x} y={y + 26} width={sz - 26} height={sz * 0.8 - 26} fill={(c + r) % 2 ? ROCK : ROCK2} />
              <path d={`M ${x + sz - 26} ${y + 26} L ${x + sz} ${y} L ${x + sz} ${y + sz * 0.8 - 26} L ${x + sz - 26} ${y + sz * 0.8}`} fill="#5A4436" />
            </g>
          );
        })}
        {[[160, 330, 300, 1150], [520, 330, 470, 1150], [820, 330, 900, 1150], [90, 640, 1000, 700]].map(([x1, y1, x2, y2], i) => (
          <path key={i} d={`M ${x1} ${y1} L ${lerp(x1, x2, crack)} ${lerp(y1, y2, crack)}`} stroke="#120E0C" strokeWidth={14} strokeLinecap="round" />
        ))}
        {Array.from({length: 18}).map((_, i) => {
          const t = ((f - tU) / sec(1.4) + i / 18) % 1;
          return f > tU ? <circle key={i} cx={120 + ((i * 151) % 860)} cy={700 + t * 420} r={8 + (i % 4) * 3} fill="#C9B8A6" opacity={0.5 * (1 - t)} /> : null;
        })}
        <Label x={540} y={400} text="HIGMAN'S ESTIMATE" k={prog(f, tE - sec(0.05), 0.3)} size={54} />
      </g>
    );
    snow = false;
  } else if (id === 's2a') {
    const tC = at('l2', 'collapse');
    const slide = prog(f, tC - sec(0.25), 1.2, EASE.inOut);
    const dust = prog(f, tC, 1.0);
    const sx = lerp(0, -330, slide);
    const sy = lerp(0, 380, slide);
    body = (
      <g>
        <Sky f={f} />
        <path d="M 1080 330 L 1080 1270 L 0 1270 L 0 1040 L 160 1030 Z" fill="#4A607E" />
        <rect x={0} y={1040} width={W} height={H - 1040} fill="#2B3A4F" />
        <rect x={0} y={1058} width={W} height={12} fill="#7D8794" />
        <path d="M 0 1100 L 1080 1120 L 1080 1150 L 0 1130 Z" fill={RIVER} />
        <g transform={`translate(${sx} ${sy}) rotate(${-8 * slide} 760 560)`}>
          <path d="M 620 560 L 900 420 L 990 470 L 960 600 L 700 690 Z" fill={ORANGE} />
          <path d="M 700 690 L 960 600 L 960 640 L 720 720 Z" fill="#A8402C" />
          {[0, 1, 2, 3].map((i) => <rect key={i} x={690 + i * 60} y={560 + (i % 2) * 30} width={36} height={30} fill="#C24A33" />)}
        </g>
        {dust > 0 && [0, 1, 2, 3, 4, 5].map((i) => (
          <circle key={i} cx={360 + i * 90 + sx * 0.2} cy={980 - (i % 3) * 50} r={40 + dust * (90 + i * 20)} fill="#B9A897" opacity={0.55 * (1 - dust * 0.6)} />
        ))}
      </g>
    );
  } else if (id === 's2b') {
    const tA = at('l2', 'access');
    const tAnd = at('l2', 'and');
    const tCut = at('l2', 'cut');
    const tU = at('l2', 'utilities');
    const fan = prog(f, tA - sec(0.35), 0.5, EASE.decel);
    const river = prog(f, tAnd - sec(0.2), 0.35);
    const snap = prog(f, tCut - sec(0.08), 0.25);
    const dark = prog(f, tU - sec(0.1), 0.3);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#24303F" />
        {Array.from({length: 9}).map((_, i) => (
          <path key={i} d={`M ${700 + i * 40} 300 Q ${760 + i * 40} 700 ${700 + i * 44} 1270`} stroke="#3B4A5E" strokeWidth={4} fill="none" />
        ))}
        <path d="M 520 300 Q 440 640 600 900 Q 700 1080 560 1270" stroke={RIVER} strokeWidth={46} fill="none" />
        <path d="M 120 1270 L 300 980 L 420 760 L 380 520 L 240 380" stroke="#8C95A2" strokeWidth={30} fill="none" strokeLinecap="round" />
        <path d="M 120 1270 L 300 980 L 420 760 L 380 520 L 240 380" stroke="#E9C232" strokeWidth={4} strokeDasharray="20 18" fill="none" />
        {[[160, 1200], [260, 1030], [350, 870], [420, 700], [380, 540], [300, 430]].map(([px, py], i) => {
          const broken = i === 3 ? snap : 0;
          return (
            <g key={i}>
              <rect x={px + 60 - 6} y={py - 10} width={12} height={20} fill="#C9CFD6" />
              {i < 5 && (
                <path d={`M ${px + 60} ${py} L ${[260, 350, 420, 380, 300][i] + 60 - (i === 3 ? 30 * broken : 0)} ${[1030, 870, 700, 540, 430][i] + (i === 3 ? 60 * broken : 0)}`} stroke={GLOW} strokeWidth={5} opacity={i === 3 ? 1 - 0.5 * broken : 1} />
              )}
            </g>
          );
        })}
        {fan > 0 && (
          <g transform={`translate(1000 700) scale(${fan}) translate(-1000 -700)`}>
            <path d="M 1100 520 Q 760 540 640 620 Q 470 640 350 700 Q 330 770 420 800 Q 520 830 640 800 Q 820 880 1100 880 Z" fill="#8A6A55" />
            {[[560, 700], [700, 680], [820, 720], [460, 740], [900, 640]].map(([bx, by], i) => <circle key={i} cx={bx} cy={by} r={18 + (i % 3) * 8} fill="#6E5444" />)}
          </g>
        )}
        {river > 0 && <path d="M 560 780 Q 600 860 520 900 Q 480 880 500 820 Z" fill="#8A6A55" opacity={river} />}
        {fan > 0.6 && <path d="M 380 740 l 50 50 m 0 -50 l -50 50" stroke="#FF6B5A" strokeWidth={12} strokeLinecap="round" opacity={clamp01((fan - 0.6) * 3)} />}
        <g transform="translate(230 400) scale(2.2)">
          {[[-40, -30], [10, -40], [50, -10], [-20, 10], [30, 26], [-60, 20]].map(([hx, hy], i) => (
            <g key={i}>
              <rect x={hx - 14} y={hy - 14} width={28} height={28} fill="#5C4A3E" />
              <rect x={hx - 6} y={hy - 6} width={12} height={12} fill={GLOW} opacity={1 - 0.85 * dark} />
            </g>
          ))}
        </g>
        <Label x={720} y={1000} text="COULD BLOCK THE RIVER" k={river} size={46} />
      </g>
    );
    snow = false;
  } else if (id === 's3a') {
    const t3 = at('l3', 'three');
    const draw = clamp01((f - s0) / sec(1.2));
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#1E2430" />
        <g transform={`rotate(-3 540 700)`}>
          <rect x={114} y={318} width={860} height={860} fill="#000" opacity={0.35} />
          <rect x={100} y={300} width={860} height={860} fill={CREAM} />
          {Array.from({length: 14}).map((_, i) => <rect key={i} x={100} y={360 + i * 56} width={860} height={2} fill="#C8D3E0" />)}
          <path d="M 160 1000 L 360 900 L 520 700 L 640 520 L 760 480 L 900 560" stroke="#3B3A40" strokeWidth={6} fill="none" strokeDasharray="1400" strokeDashoffset={1400 * (1 - draw)} />
          <path d="M 560 640 Q 620 600 700 610 Q 720 680 640 700 Z" stroke={ORANGE} strokeWidth={5} fill="none" opacity={draw} />
          <path d="M 600 660 l 40 40 m -20 -40 l 30 50" stroke="#3B3A40" strokeWidth={4} opacity={draw} />
        </g>
        <Stamp x={300} y={460} text="2023" k={prog(f, t3 - sec(0.1), 0.15, EASE.decel)} size={110} rot={-8} />
      </g>
    );
    snow = false;
  } else if (id === 's3b') {
    const tH = at('l3', 'Higman');
    const tC = at('l3', 'contacted');
    const lift = prog(f, tH - sec(0.2), 0.4);
    const arc = prog(f, tC - sec(0.2), 0.7, EASE.inOut);
    const cr = prog(f, s0, 1.0, EASE.inOut);
    const px = 680;
    const py = 1000;
    const hx = 160;
    const hy = 1020;
    const t = arc;
    const ax = (1 - t) * (1 - t) * (px + 62) + 2 * (1 - t) * t * 420 + t * t * hx;
    const ay = (1 - t) * (1 - t) * (py - 200) + 2 * (1 - t) * t * 520 + t * t * (hy - 80);
    body = (
      <g>
        <Sky f={f} />
        <path d="M 0 1060 L 300 1040 L 560 980 L 1080 760 L 1080 1270 L 0 1270 Z" fill="#5A6D86" />
        <rect x={0} y={1060} width={W} height={H - 1060} fill="#2B3A4F" />
        <path d={`M 560 1000 l ${60 * cr} ${-20 * cr} l ${40 * cr} ${14 * cr} l ${70 * cr} ${-34 * cr}`} stroke="#120E0C" strokeWidth={9} fill="none" strokeLinecap="round" />
        <g transform={`translate(${hx} ${hy})`}>
          <rect x={-60} y={-70} width={120} height={70} fill="#4D5A6E" />
          <path d="M -70 -68 L 0 -110 L 70 -68 Z" fill="#DDE6EF" />
        </g>
        <Person x={px} y={py} s={1.25} coat="#3F5E46" hat="#C9302C" kneel={1} arm={lift} look={-10 * lift}>
          <rect x={44 + lift * 6} y={-142 - lift * 90} width={22} height={36} rx={4} fill="#1B1A22" />
        </Person>
        {arc > 0 && (
          <g>
            <circle cx={ax} cy={ay} r={14} fill={GLOW} />
            {[0, 1, 2].map((i) => <circle key={i} cx={px + 62} cy={py - 210} r={20 + ((f * 3 + i * 20) % 60)} fill="none" stroke={GLOW} strokeWidth={4} opacity={0.6 * (1 - ((f * 3 + i * 20) % 60) / 60)} />)}
          </g>
        )}
      </g>
    );
  } else if (id === 's3c') {
    const tC = at('l3', 'Corax');
    const tL = at('l3', 'local');
    const tCo = at('l3', 'company');
    const sign = prog(f, tC - sec(0.1), 0.25);
    body = (
      <g>
        <Sky f={f} />
        <path d="M 0 760 L 260 560 L 420 640 L 640 420 L 860 600 L 1080 520 L 1080 1000 L 0 1000 Z" fill="#4A607E" />
        <path d="M 640 420 L 700 470 L 660 480 L 600 460 Z" fill={SNOW} />
        <rect x={0} y={980} width={W} height={H - 980} fill="#2B3A4F" />
        <rect x={190} y={640} width={700} height={360} fill="#5E6B7A" />
        <path d="M 170 650 Q 540 500 910 650 Z" fill="#46525F" />
        <rect x={330} y={780} width={420} height={220} fill="#1D2633" />
        <rect x={330} y={780} width={420} height={220} fill={GLOW} opacity={0.18 * sign} />
        <rect x={420} y={930} width={240} height={20} fill="#8C95A2" />
        <Drone x={540} y={915} s={0.8} f={f} spin={false} />
        <rect x={330} y={690} width={420} height={70} rx={8} fill="#1B1A22" />
        <text x={540} y={742} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={54} fill={sign > 0 ? GLOW : '#55606C'} opacity={0.4 + 0.6 * sign} letterSpacing={4}>CORAX LLC</text>
        <Label x={540} y={430} text="BILLMEIER AND YOUNG" k={prog(f, tL - sec(0.05), 0.3)} size={50} />
        <Label x={540} y={530} text="GEOSPATIAL DATA" k={prog(f, tCo - sec(0.05), 0.3)} size={50} color={GLOW} />
      </g>
    );
  } else if (id === 's4a') {
    const tR = at('l4', 'recruited');
    const tH = at('l4', 'Higman');
    const walk = clamp01((f - s0) / Math.max(1, tR + sec(0.3) - s0));
    const x1 = lerp(120, 420, walk);
    const x2 = lerp(-60, 260, walk);
    const yOn = (x: number) => 1120 - (x / 1080) * 380;
    body = (
      <g>
        <Sky f={f} />
        <path d="M 0 1120 L 1080 740 L 1080 1920 L 0 1920 Z" fill="#E1E8EF" />
        <path d="M 620 940 L 1080 540 L 1080 760 Z" fill="#4A607E" />
        {[x1, x2].map((x, i) => (
          <Person key={i} x={x} y={yOn(x)} s={1.15} coat={ORANGE} hat={i ? '#2E4A78' : '#1B1A22'} step={f / 3 + i * 2} arm={0.25} look={-8}>
            <rect x={50} y={-210} width={10} height={170} fill="#C9CFD6" />
            <circle cx={55} cy={-214} r={13} fill="#7FE0B0" />
          </Person>
        ))}
        <Label x={720} y={480} text="GEOMORPHOLOGISTS" k={prog(f, tH - sec(0.05), 0.3)} size={54} />
      </g>
    );
  } else if (id === 's4b') {
    const tC = at('l4', 'covered');
    const tD = at('l4', 'drone');
    const tS = at('l4', 'surveys');
    const spread = prog(f, tC - sec(0.1), 1.6, EASE.inOut);
    const fly = clamp01((f - (tD - sec(0.6))) / Math.max(1, s1 - (tD - sec(0.6))));
    const lanes = 5;
    const laneT = fly * lanes;
    const li = Math.min(lanes - 1, Math.floor(laneT));
    const lt = laneT - li;
    const dxx = li % 2 ? lerp(900, 180, lt) : lerp(180, 900, lt);
    const dyy = 420 + li * 150;
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#C9D3DE" />
        {Array.from({length: 10}).map((_, i) => (
          <path key={i} d={`M 60 ${330 + i * 92} Q 540 ${290 + i * 92 + (i % 2) * 40} 1020 ${350 + i * 92}`} stroke="#8F9DAE" strokeWidth={3} fill="none" />
        ))}
        <path d="M 380 360 Q 640 330 860 420 Q 920 640 800 820 Q 560 860 420 760 Q 330 560 380 360 Z" fill={ORANGE} opacity={0.18} stroke={ORANGE} strokeWidth={4} strokeDasharray="14 10" />
        {Array.from({length: 24}).map((_, i) => {
          const x = 140 + (i % 6) * 160 + ((i * 29) % 40);
          const y = 380 + Math.floor(i / 6) * 190 + ((i * 17) % 50);
          const on = spread * 24 > i;
          return on ? (
            <g key={i}>
              <circle cx={x} cy={y} r={12} fill="#1B1A22" />
              <circle cx={x} cy={y} r={12 + ((f + i * 7) % 30)} fill="none" stroke="#1F8F5F" strokeWidth={3} opacity={1 - ((f + i * 7) % 30) / 30} />
            </g>
          ) : null;
        })}
        {fly > 0 && Array.from({length: 160}).map((_, i) => {
          const pl = Math.floor(i / 32);
          const pt = (i % 32) / 31;
          const done = pl < li || (pl === li && (pl % 2 ? 1 - pt : pt) <= lt);
          if (!done) return null;
          const x = lerp(180, 900, pt) + ((i * 13) % 20) - 10;
          const y = 420 + pl * 150 + ((i * 7) % 60) - 30;
          return <circle key={i} cx={x} cy={y} r={5} fill={['#2E4A78', '#3F6FA8', ORANGE][i % 3]} opacity={0.8} />;
        })}
        {fly > 0 && (
          <g transform={`translate(${dxx} ${dyy})`}>
            <circle cx={0} cy={0} r={70} fill="#000" opacity={0.08} />
            {[[-38, -38], [38, -38], [-38, 38], [38, 38]].map(([rx, ry], i) => (
              <g key={i}>
                <path d={`M 0 0 L ${rx} ${ry}`} stroke="#2A2C34" strokeWidth={9} />
                <circle cx={rx} cy={ry} r={22} fill="#8A909C" opacity={0.6} />
              </g>
            ))}
            <rect x={-18} y={-18} width={36} height={36} rx={8} fill="#E3E7EC" stroke={ORANGE} strokeWidth={4} />
          </g>
        )}
        <Label x={540} y={1080} text="3D POINT CLOUDS" k={prog(f, tS + sec(0.2), 0.3)} size={54} />
      </g>
    );
    snow = false;
  } else if (id === 's5a') {
    const tB = at('l5', 'Billmeier');
    const tI = at('l5', 'interested');
    const look = prog(f, tB - sec(0.2), 0.4);
    const sketch = prog(f, tI - sec(0.15), 0.9, EASE.inOut);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#28313E" />
        <rect x={80} y={330} width={540} height={560} fill="#1C2B44" />
        <g>
          <path d="M 80 760 L 220 560 L 330 640 L 470 440 L 620 620 L 620 890 L 80 890 Z" fill="#4A607E" />
          <path d="M 410 520 Q 470 490 530 530 Q 540 590 480 600 Q 420 580 410 520 Z" fill={ORANGE} opacity={0.55} />
          {Array.from({length: 18}).map((_, i) => (
            <circle key={i} cx={100 + ((i * 97 + f * 2) % 500)} cy={350 + ((i * 61 + f * 3) % 520)} r={4} fill="#FFFFFF" opacity={0.7} />
          ))}
        </g>
        <rect x={80} y={330} width={540} height={560} fill="none" stroke="#5E6B7A" strokeWidth={18} />
        <rect x={340} y={330} width={14} height={560} fill="#5E6B7A" />
        <Person x={300} y={1090} s={1.75} coat="#2E4A78" hat="#3F5E46" arm={0.3} look={lerp(14, -22, look)} />
        <g transform="translate(640 560) rotate(4)">
          <rect x={0} y={0} width={360} height={470} rx={22} fill="#1B1A22" />
          <rect x={18} y={20} width={324} height={430} rx={8} fill="#EAF1F7" />
          <path d={`M 70 330 L 290 330 L 290 250 L 70 250 Z`} stroke="#2E4A78" strokeWidth={6} fill="none" strokeDasharray="620" strokeDashoffset={620 * (1 - clamp01(sketch * 1.6))} />
          <path d="M 110 200 L 250 200 M 180 190 L 180 214" stroke={ORANGE} strokeWidth={7} strokeLinecap="round" opacity={clamp01(sketch * 2.5 - 1.2)} />
          <path d="M 60 420 L 150 360 L 210 380 L 300 300" stroke="#8F9DAE" strokeWidth={4} fill="none" opacity={clamp01(sketch * 3 - 2)} />
        </g>
      </g>
    );
    snow = false;
  } else if (id === 's5b') {
    const tD = at('l5', 'docks');
    const tU = at('l5', 'unstable');
    const tM = at('l5', 'mountains');
    const open = prog(f, tD - sec(0.25), 0.4, EASE.inOut);
    const p1 = prog(f, tU - sec(0.08), 0.3);
    const p2 = prog(f, tU + sec(0.36), 0.3);
    const p3 = prog(f, tM - sec(0.05), 0.3);
    body = (
      <g>
        <Sky f={f} />
        <path d="M 0 700 L 320 380 L 520 520 L 760 300 L 1080 600 L 1080 1920 L 0 1920 Z" fill="#4A607E" />
        <path d="M 640 400 Q 740 360 860 420 Q 900 520 820 560 Q 700 560 640 400 Z" fill={ORANGE} opacity={0.5} />
        <path d="M 0 980 L 1080 880 L 1080 1920 L 0 1920 Z" fill="#DCE5EE" />
        <Dock x={520} y={1010} s={1.35} open={open} f={f} lights={p1} />
        <g opacity={p1}>
          <rect x={150} y={760} width={150} height={90} fill="#2E4A78" stroke="#C9CFD6" strokeWidth={5} transform="skewX(-12)" />
          <path d="M 240 850 L 280 900" stroke="#C9CFD6" strokeWidth={8} />
        </g>
        <g opacity={p2}>
          <rect x={830} y={760} width={10} height={130} fill="#C9CFD6" />
          {[0, 1, 2].map((i) => <path key={i} d={`M ${835 - 30 - i * 22} ${750 - i * 18} Q 835 ${720 - i * 30} ${835 + 30 + i * 22} ${750 - i * 18}`} stroke={GLOW} strokeWidth={5} fill="none" opacity={0.5 + 0.5 * Math.sin((f + i * 6) / 4)} />)}
        </g>
        <g opacity={p3}>
          {[0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={300 + i * 70} y={1090} width={10} height={70} fill="#5E6B7A" />)}
          <rect x={300} y={1100} width={430} height={8} fill="#5E6B7A" />
          <rect x={300} y={1132} width={430} height={8} fill="#5E6B7A" />
        </g>
        <Label x={250} y={690} text="POWER" k={p1} size={50} />
        <Label x={790} y={660} text="CONNECTIVITY" k={p2} size={50} />
        <Label x={540} y={470} text="WILDLIFE PROTECTION" k={p3} size={50} color={GLOW} />
      </g>
    );
  } else if (id === 's6a') {
    const tP = at('l6', 'proposed');
    const tPa = at('l6', 'Part');
    const tO = at('l6', 'oh');
    const hl = prog(f, tPa - sec(0.08), 0.3, EASE.inOut);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#1B1E26" />
        <rect x={94} y={168} width={900} height={1080} fill="#000" opacity={0.35} />
        <rect x={80} y={150} width={900} height={1080} fill={CREAM} />
        <text x={140} y={330} fontFamily={MONO} fontSize={36} fill="#6B6656" letterSpacing={3}>FEDERAL AVIATION</text>
        <text x={140} y={376} fontFamily={MONO} fontSize={36} fill="#6B6656" letterSpacing={3}>ADMINISTRATION</text>
        <rect x={140} y={398} width={520} height={4} fill={INKC} />
        <rect x={128} y={440} width={560 * hl} height={120} fill="#F2D64B" opacity={0.7} />
        <text x={140} y={530} fontFamily={SERIF} fontWeight={800} fontSize={104} fill={INKC}>Part 108</text>
        <text x={140} y={630} fontFamily={SERIF} fontSize={54} fill={INKC}>Beyond visual line</text>
        <text x={140} y={698} fontFamily={SERIF} fontSize={54} fill={INKC}>of sight operations</text>
        {Array.from({length: 6}).map((_, i) => (
          <rect key={i} x={140} y={770 + i * 44} width={760 * (0.7 + 0.3 * Math.abs(Math.sin(i * 2.1)))} height={12} rx={6} fill="#C9C2AE" />
        ))}
        <Stamp x={600} y={900} text="PROPOSED" k={prog(f, tP - sec(0.1), 0.15, EASE.decel)} size={86} />
        <Label x={540} y={1090} text="NOT YET FINAL" k={prog(f, tO - sec(0.05), 0.3)} size={52} />
      </g>
    );
    snow = false;
  }

  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <rect x={0} y={0} width={W} height={H} fill={NAVY} />
      <g transform={`translate(${540 + truck} 700) scale(${push}) translate(-540 -700)`}>{body}</g>
      {snow && <Snowfall f={f} />}
      <g>
        <rect x={28} y={110} width={430} height={70} rx={10} fill="rgba(15,28,46,0.78)" />
        <text x={243} y={162} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#E7EEF5" letterSpacing={3}>ILLUSTRATION</text>
      </g>
    </svg>
  );
};

export default V3Slope;
