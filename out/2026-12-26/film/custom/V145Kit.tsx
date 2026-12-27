import React from 'react';
import {continueRender, delayRender, staticFile} from 'remotion';
import {EASE, clamp01, resolveAt, sec} from '../core';
import type {FilmData} from '../core';

// No.145 "The Annunciator Ledger": shared palette, fonts, timing helpers and the annunciator panel.

export const C = {
  base: '#0A141E', steel: '#1B2731', steelLit: '#4A5864', lens: '#3A464F', grey: '#8C99A3',
  plate: '#8C969E', module: '#5E6B75', terminal: '#4F6B5E', oxide: '#D9542A', spill: '#7A3420',
  manila: '#C9B98F', ink: '#2A2A24', snow: '#F4F8FF', water: '#46545F', gold: '#FFC72C',
};
export const DISP = 'V145Disp, Unbounded, sans-serif';
export const BODY = 'V145Body, Manrope, sans-serif';
export const MONOF = 'V145Mono, JetBrains Mono, monospace';

declare const window: any;
declare const document: any;
declare const FontFace: any;
let fontsReady: Promise<void> | null = null;
const loadFonts = (): Promise<void> => {
  if (fontsReady) return fontsReady;
  fontsReady = new Promise<void>((resolve) => {
    if (typeof document === 'undefined') { resolve(); return; }
    const faces = [
      new FontFace('V145Disp', `url(${staticFile('fonts/Unbounded-Var.ttf')})`, {weight: '200 900'}),
      new FontFace('V145Body', `url(${staticFile('fonts/Manrope-Var.ttf')})`, {weight: '200 800'}),
      new FontFace('V145Mono', `url(${staticFile('fonts/JetBrainsMono-Medium.ttf')})`),
    ];
    faces.forEach((f: any) => { try { document.fonts.add(f); } catch (e) { /* ignore */ } });
    Promise.all(faces.map((f: any) => f.load())).then(() => resolve(), () => resolve());
    setTimeout(resolve, 8000);
  });
  return fontsReady;
};
/** Holds the frame until the three faces are loaded (the documented delayRender pattern). */
export const useV145Fonts = () => {
  const [handle] = React.useState(() => delayRender('v145 fonts', {timeoutInMilliseconds: 60000}));
  React.useEffect(() => { loadFonts().then(() => continueRender(handle)); }, [handle]);
};

/** Frame at which `word` is said in `line`. */
export const at = (film: FilmData, line: string, word: string, occurrence?: number): number =>
  resolveAt(occurrence ? {line, word, occurrence} : {line, word}, film.timing);

/** Eased 0..1 from frame a over dur seconds. */
export const rise = (f: number, a: number, dur = 0.35, ease = EASE.standard) =>
  ease(clamp01((f - a) / sec(dur)));
export const lin = (f: number, a: number, dur: number) => clamp01((f - a) / sec(dur));

/** Stamp-in without any scale snap: the ink fades on over three frames as the press lands at frame a. */
export const stamp = (f: number, a: number) => {
  const k = clamp01((f - a + 1) / 3);
  return {o: k, s: 1};
};

/** A press head's travel 0 (up, off its mark) .. 1 (down, on the mark): descends from `from`, lands at a, holds, lifts. */
export const pressTravel = (f: number, from: number, a: number, lift = 0.3) => {
  if (f < a) return EASE.accel(clamp01((f - from) / Math.max(1, a - from)));
  const t = f - a;
  if (t < sec(0.12)) return 1;
  return 1 - EASE.standard(clamp01((t - sec(0.12)) / sec(lift)));
};
export const Defs: React.FC = () => (
  <defs>
    <filter id="v145glow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="9" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <filter id="v145soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="22" />
    </filter>
    <filter id="v145shadow" x="-20%" y="-20%" width="140%" height="160%">
      <feDropShadow dx="10" dy="18" stdDeviation="16" floodColor="#000" floodOpacity="0.55" />
    </filter>
    <linearGradient id="v145bezel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#5A6874" />
      <stop offset="0.45" stopColor="#2E3B46" />
      <stop offset="1" stopColor="#141E27" />
    </linearGradient>
    <radialGradient id="v145room" cx="0.25" cy="0.15" r="1.1">
      <stop offset="0" stopColor="#1A2833" />
      <stop offset="0.6" stopColor="#0C1620" />
      <stop offset="1" stopColor="#060C12" />
    </radialGradient>
    <radialGradient id="v145lensoff" cx="0.35" cy="0.3" r="0.9">
      <stop offset="0" stopColor="#4C5963" />
      <stop offset="1" stopColor="#262F37" />
    </radialGradient>
    <radialGradient id="v145gold" cx="0.4" cy="0.35" r="0.85">
      <stop offset="0" stopColor="#FFF2C4" />
      <stop offset="0.35" stopColor="#FFC72C" />
      <stop offset="1" stopColor="#B88412" />
    </radialGradient>
    <radialGradient id="v145ox" cx="0.4" cy="0.35" r="0.85">
      <stop offset="0" stopColor="#FFB08F" />
      <stop offset="0.4" stopColor="#D9542A" />
      <stop offset="1" stopColor="#7A3420" />
    </radialGradient>
    <linearGradient id="v145desk" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#1B2731" />
      <stop offset="1" stopColor="#070D13" />
    </linearGradient>
    <pattern id="v145hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
      <rect width="14" height="14" fill="#16303F" />
      <line x1="0" y1="0" x2="0" y2="14" stroke="#3E6478" strokeWidth="5" />
    </pattern>
  </defs>
);

type Floor = 'console' | 'desk' | 'desk2' | 'rack' | 'plate';
/** The room plus what sits on the lower third of the 9:16 frame: every shot carries picture there. */
export const Room: React.FC<{floor?: Floor; f?: number; glow?: string}> = ({floor = 'desk', f = 0, glow}) => (
  <>
    <rect x={0} y={0} width={1080} height={1920} fill="url(#v145room)" />
    {floor === 'console' ? <Console f={f} glow={glow} /> : null}
    {floor === 'desk' ? <Desk f={f} /> : null}
    {floor === 'desk2' ? <g transform="translate(1080 0) scale(-1 1)"><Desk f={f} /></g> : null}
    {floor === 'rack' ? <RackFloor f={f} /> : null}
    {floor === 'plate' ? <PlateFloor f={f} /> : null}
  </>
);

const Console: React.FC<{f: number; glow?: string}> = ({f, glow}) => (
  <g>
    <path d="M0 1180 L1080 1180 L1080 1920 L0 1920 Z" fill="url(#v145desk)" />
    <rect x={0} y={1180} width={1080} height={10} fill="#5A6874" opacity={0.7} />
    {glow ? <ellipse cx={540} cy={1230} rx={460} ry={60} fill={glow} opacity={0.16} filter="url(#v145soft)" /> : null}
    {/* LED row */}
    {Array.from({length: 12}).map((_, i) => {
      const on = Math.sin(f / (7 + (i % 5)) + i * 1.7) > 0.2;
      return <circle key={i} cx={120 + i * 76} cy={1300} r={9} fill={on ? (i % 4 === 1 ? C.gold : '#7FD39A') : '#24303A'} opacity={on ? 0.95 : 1} />;
    })}
    {/* toggle switches */}
    {Array.from({length: 8}).map((_, i) => {
      const x = 150 + i * 112;
      const up = i % 3 !== 1;
      return (
        <g key={i}>
          <rect x={x - 34} y={1390} width={68} height={110} rx={10} fill="#16212A" stroke="#3E4C57" strokeWidth={3} />
          <circle cx={x} cy={1445} r={16} fill="#8C99A3" />
          <rect x={x - 7} y={up ? 1395 : 1445} width={14} height={50} rx={7} fill="#C9D1D6" />
        </g>
      );
    })}
    {/* knobs */}
    {Array.from({length: 5}).map((_, i) => {
      const x = 190 + i * 175;
      const a = -40 + i * 25 + 6 * Math.sin(f / 40 + i);
      return (
        <g key={i} transform={`translate(${x} 1640)`}>
          <circle r={58} fill="#0E171F" />
          <circle r={46} fill="#3A464F" stroke="#5E6B75" strokeWidth={4} />
          <rect x={-4} y={-44} width={8} height={30} rx={3} fill={C.snow} transform={`rotate(${a})`} />
        </g>
      );
    })}
    <rect x={0} y={1790} width={1080} height={130} fill="#060B10" opacity={0.6} />
  </g>
);

const Desk: React.FC<{f: number}> = ({f}) => (
  <g>
    <rect x={0} y={1270} width={1080} height={650} fill="url(#v145desk)" />
    <rect x={0} y={1270} width={1080} height={6} fill="#3E4C57" />
    <ellipse cx={700} cy={1520} rx={520} ry={180} fill="#FFF2C4" opacity={0.05} filter="url(#v145soft)" />
    {/* ruler */}
    <g transform="translate(90 1420) rotate(-4)">
      <rect width={620} height={70} rx={6} fill="#8C969E" />
      {Array.from({length: 31}).map((_, i) => <rect key={i} x={10 + i * 20} y={0} width={3} height={i % 5 === 0 ? 34 : 18} fill="#2A3540" />)}
    </g>
    {/* pen */}
    <g transform="translate(640 1640) rotate(-28)">
      <rect x={0} y={-12} width={360} height={24} rx={12} fill="#1B3A52" />
      <rect x={300} y={-14} width={70} height={28} rx={6} fill="#C9D1D6" />
      <path d="M0 -12 L-36 0 L0 12 Z" fill="#C9D1D6" />
    </g>
    {/* a second sheet's corner */}
    <path d={`M0 1700 L300 1680 L330 1920 L0 1920 Z`} fill="#E9E6DC" opacity={0.85} />
    {Array.from({length: 4}).map((_, i) => <rect key={i} x={30} y={1730 + i * 40} width={200 - i * 20} height={10} rx={3} fill="#B9B6AC" transform="rotate(-3)" />)}
  </g>
);

const RackFloor: React.FC<{f: number}> = ({f}) => (
  <g>
    <rect x={0} y={1270} width={1080} height={650} fill="#0C151D" />
    <rect x={120} y={1270} width={840} height={60} rx={6} fill="#9AA3A9" />
    {Array.from({length: 26}).map((_, j) => <rect key={j} x={134 + j * 31.5} y={1278} width={14} height={44} fill="#6E777D" />)}
    {[0, 1, 2, 3, 4, 5, 6].map((i) => {
      const x = 180 + i * 120;
      const c = ['#3E6478', '#7A3420', '#BFE3C8', '#C9B98F', '#3E6478', '#8C99A3', '#D9542A'][i];
      return <path key={i} d={`M${x} 1330 C${x} 1520 ${x + 80 * Math.sin(i)} 1640 ${540 + (i - 3) * 30} 1920`} stroke={c} strokeWidth={14} fill="none" opacity={0.8} />;
    })}
    {Array.from({length: 6}).map((_, i) => <rect key={i} x={400 + i * 50} y={1700} width={34} height={22} rx={4} fill="#16212A" />)}
    <rect x={380} y={1690} width={320} height={10} rx={4} fill="#5E6B75" />
    {Array.from({length: 6}).map((_, i) => {
      const on = Math.sin(f / (6 + i) + i) > 0;
      return <circle key={i} cx={417 + i * 50} cy={1760} r={8} fill={on ? '#7FD39A' : '#24303A'} />;
    })}
  </g>
);

const PlateFloor: React.FC<{f: number}> = ({f}) => (
  <g>
    <rect x={0} y={1180} width={1080} height={740} fill="#121C25" />
    {Array.from({length: 120}).map((_, i) => {
      const x = (i % 12) * 92 + ((Math.floor(i / 12) % 2) * 46) + 20;
      const y = 1220 + Math.floor(i / 12) * 70;
      return <rect key={i} x={x} y={y} width={40} height={12} rx={6} fill="#2A3742" transform={`rotate(${i % 2 ? 35 : -35} ${x + 20} ${y + 6})`} />;
    })}
  </g>
);

/** A pneumatic stamp press: housing above the frame, a piston rod, and a head whose face sits at y = face. */
export const Press: React.FC<{x: number; face: number; w?: number; color?: string}> = ({x, face, w = 360, color = '#1B3A52'}) => {
  const hh = 120;
  return (
    <g>
      <rect x={x - 26} y={-40} width={52} height={face - hh + 40} fill="url(#v145bezel)" />
      <rect x={x - 12} y={-40} width={8} height={face - hh + 40} fill="#C9D1D6" opacity={0.5} />
      <g filter="url(#v145shadow)">
        <rect x={x - w / 2} y={face - hh} width={w} height={hh - 18} rx={14} fill="url(#v145bezel)" />
        <rect x={x - w / 2 + 14} y={face - 22} width={w - 28} height={22} rx={4} fill={color} />
        <rect x={x - w / 2 + 20} y={face - hh + 16} width={w - 40} height={8} rx={4} fill="#8C99A3" opacity={0.6} />
        <circle cx={x - w / 2 + 34} cy={face - hh + 60} r={10} fill="#D9542A" />
      </g>
    </g>
  );
};

/** A plotter gantry: a rail across at y from x0 to x1 and a carriage at cx with a pen to y + drop. */
export const Plotter: React.FC<{y: number; x0: number; x1: number; cx: number; drop?: number; pen?: string; vertical?: boolean}> = ({y, x0, x1, cx, drop = 70, pen = C.gold}) => (
  <g>
    <rect x={x0} y={y - 18} width={x1 - x0} height={36} rx={8} fill="url(#v145bezel)" filter="url(#v145shadow)" />
    <rect x={x0} y={y - 4} width={x1 - x0} height={6} fill="#0E171F" opacity={0.7} />
    <g transform={`translate(${cx} ${y})`}>
      <rect x={-46} y={-34} width={92} height={68} rx={10} fill="#5E6B75" stroke="#8C99A3" strokeWidth={3} />
      <rect x={-12} y={30} width={24} height={drop - 30} fill="#C9D1D6" />
      <path d={`M-12 ${drop} L0 ${drop + 22} L12 ${drop} Z`} fill={pen} />
      <circle cx={-26} cy={-14} r={6} fill="#7FD39A" />
    </g>
  </g>
);

/** Honesty chip, drawn by the film (kit tag off). */
export const Honesty: React.FC<{y?: number; line?: string}> = ({y = 250, line}) => (
  <g>
    <rect x={120} y={y} width={300} height={54} rx={8} fill="#0A141E" stroke={C.grey} strokeWidth={2} opacity={0.92} />
    <text x={270} y={y + 37} textAnchor="middle" fontFamily={BODY} fontWeight={700} fontSize={28} letterSpacing={3} fill={C.grey}>ILLUSTRATION</text>
    {line ? <text x={120} y={y + 96} fontFamily={BODY} fontWeight={650} fontSize={30} letterSpacing={2} fill={C.grey}>{line}</text> : null}
  </g>
);

// ---------------- the annunciator ----------------
// 10 x 10 windows, nameplate on top. Gold 0..26, oxide 27..76 (straight after the gold), unlit 77..99 (the end of the panel).
export const PANEL = {x: 195, y: 470, w: 690, h: 640, ox: 275, oy: 566, pitch: 54, lens: 43};
export const lensXY = (i: number) => [PANEL.ox + (i % 10) * PANEL.pitch, PANEL.oy + Math.floor(i / 10) * PANEL.pitch];
export const GOLD_DIM = 0.42;

/**
 * The panel's state at film frame f. Frame 0: the 27 gold windows glow dim amber. A light wave runs them to full
 * gold as the voice says "twenty seven percent". The oxide windows light from "fifty" to "never".
 * From `reset` (after the last word) the oxide goes out and the gold returns to its frame 0 glow by `end`.
 */
export const panelState = (film: FilmData, f: number, reset = 1e9, end = 1e9) => {
  const t0 = at(film, 'l1', 'Twenty');
  const tp = at(film, 'l1', 'percent');
  const tf = at(film, 'l2', 'fifty');
  const tn = at(film, 'l2', 'never');
  const back = clamp01((f - reset) / Math.max(1, end - reset));
  const bk = EASE.inOut(back);
  const out: {g: number; o: number}[] = [];
  for (let i = 0; i < 100; i++) {
    let g = 0;
    let o = 0;
    if (i < 27) {
      const ti = t0 + ((tp - t0) * i) / 26;
      g = GOLD_DIM + (1 - GOLD_DIM) * clamp01((f - ti) / 2);
      if (back > 0) g = g + (GOLD_DIM - g) * bk;
    } else if (i < 77) {
      const ti = tf + ((tn - tf) * (i - 27)) / 49;
      o = clamp01((f - ti) / 2);
      if (back > 0) o *= 1 - bk;
    }
    out.push({g, o});
  }
  return out;
};

export const Panel: React.FC<{state: {g: number; o: number}[]; f: number; key2?: boolean}> = ({state, f}) => {
  const P = PANEL;
  const r = P.lens / 2;
  return (
    <g>
      <ellipse cx={540} cy={P.y + P.h + 14} rx={400} ry={26} fill="#000" opacity={0.5} filter="url(#v145soft)" />
      <rect x={P.x} y={P.y} width={P.w} height={P.h} rx={20} fill="url(#v145bezel)" filter="url(#v145shadow)" />
      <rect x={P.x + 16} y={P.y + 16} width={P.w - 32} height={P.h - 32} rx={12} fill={C.steel} />
      {[[P.x + 12, P.y + 12], [P.x + P.w - 12, P.y + 12], [P.x + 12, P.y + P.h - 12], [P.x + P.w - 12, P.y + P.h - 12]].map(([x, y], k) => (
        <g key={k}><circle cx={x} cy={y} r={7} fill="#6A7884" /><line x1={x - 4} y1={y - 4} x2={x + 4} y2={y + 4} stroke="#2A3540" strokeWidth={2} /></g>
      ))}
      {/* nameplate, top: what the windows count */}
      <rect x={P.x + 50} y={P.y + 22} width={P.w - 100} height={64} rx={6} fill="#26323C" stroke="#56636E" strokeWidth={2} />
      <text x={540} y={P.y + 50} textAnchor="middle" fontFamily={MONOF} fontSize={24} letterSpacing={3} fill={C.snow}>ACTIVE DRILLING RIGS</text>
      <text x={540} y={P.y + 76} textAnchor="middle" fontFamily={MONOF} fontSize={19} letterSpacing={2} fill={C.grey}>EACH WINDOW IS ONE PERCENT</text>
      {state.map((s, i) => {
        const [x, y] = lensXY(i);
        const flick = s.g > GOLD_DIM && s.g < 1 ? 0.75 + 0.25 * Math.sin(f * 2.3 + i) : 1;
        return (
          <g key={i}>
            <rect x={x - 4} y={y - 4} width={P.lens + 8} height={P.lens + 8} rx={7} fill="#0E171F" />
            <rect x={x} y={y} width={P.lens} height={P.lens} rx={5} fill="url(#v145lensoff)" />
            {s.o > 0 ? <rect x={x} y={y} width={P.lens} height={P.lens} rx={5} fill="url(#v145ox)" opacity={s.o} filter="url(#v145glow)" /> : null}
            {s.g > 0 ? <rect x={x} y={y} width={P.lens} height={P.lens} rx={5} fill="url(#v145gold)" opacity={s.g * flick} filter={s.g > 0.7 ? 'url(#v145glow)' : undefined} /> : null}
            <path d={`M${x + 5} ${y + 7} Q${x + r} ${y + 2} ${x + P.lens - 7} ${y + 7}`} stroke="#fff" strokeOpacity={0.22} strokeWidth={3} fill="none" />
          </g>
        );
      })}
    </g>
  );
};

export const Tag: React.FC<{x: number; y: number; rot: number; w?: number; children?: React.ReactNode; wireLen?: number}> = ({x, y, rot, w = 300, children, wireLen = 120}) => {
  const h = w * 0.52;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot})`}>
      <path d={`M0 ${-wireLen} L0 0`} stroke="#9AA6AF" strokeWidth={3} />
      <g transform={`translate(${-w / 2} 0)`} filter="url(#v145shadow)">
        <path d={`M${w * 0.14} 0 L${w} 0 L${w} ${h} L${w * 0.14} ${h} L0 ${h / 2} Z`} fill={C.manila} />
        <circle cx={w * 0.14} cy={h / 2} r={w * 0.035} fill="#0A141E" stroke="#8A7D55" strokeWidth={3} />
        <text x={w * 0.58} y={children ? h * 0.42 : h * 0.6} textAnchor="middle" fontFamily={DISP} fontWeight={650} fontSize={w * 0.1} letterSpacing={1} fill={C.ink}>PROPOSED</text>
        {children}
      </g>
    </g>
  );
};

const V145Kit: React.FC = () => null;
export default V145Kit;
