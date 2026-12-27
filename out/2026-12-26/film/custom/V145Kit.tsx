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

/** Stamp-in: overshoot scale and opacity, landing at frame a. */
export const stamp = (f: number, a: number) => {
  const pre = sec(0.12);
  const k = clamp01((f - (a - pre)) / pre);
  const s = k < 1 ? 1.5 - 0.5 * EASE.accel(k) : 1 + 0.04 * Math.exp(-(f - a) / 3) * Math.sin((f - a) * 1.4);
  return {o: k, s};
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

export const Room: React.FC = () => (
  <>
    <rect x={0} y={0} width={1080} height={1920} fill="url(#v145room)" />
    <rect x={0} y={1290} width={1080} height={630} fill="url(#v145desk)" />
  </>
);

/** Honesty chip, drawn by the film (kit tag off). */
export const Honesty: React.FC<{y?: number; line?: string}> = ({y = 120, line}) => (
  <g>
    <rect x={120} y={y} width={300} height={54} rx={8} fill="#0A141E" stroke={C.grey} strokeWidth={2} opacity={0.92} />
    <text x={270} y={y + 37} textAnchor="middle" fontFamily={BODY} fontWeight={700} fontSize={28} letterSpacing={3} fill={C.grey}>ILLUSTRATION</text>
    {line ? <text x={120} y={y + 96} fontFamily={BODY} fontWeight={650} fontSize={30} letterSpacing={2} fill={C.grey}>{line}</text> : null}
  </g>
);

// ---------------- the annunciator ----------------
export const PANEL = {x: 180, y: 330, w: 720, h: 760, ox: 236, oy: 372, pitch: 62, lens: 50};
export const lensXY = (i: number) => [PANEL.ox + (i % 10) * PANEL.pitch, PANEL.oy + Math.floor(i / 10) * PANEL.pitch];

/** The panel's state at film frame f: gold and oxide light 0..1 per window. */
export const panelState = (film: FilmData, f: number, end: number) => {
  const t0 = -sec(0.4);
  const tp = at(film, 'l1', 'percent');
  const tf = at(film, 'l2', 'fifty');
  const tn = at(film, 'l2', 'never');
  const back = end - sec(0.45);
  const out: {g: number; o: number}[] = [];
  for (let i = 0; i < 100; i++) {
    let g = 0;
    let o = 0;
    if (i < 27) {
      const ti = t0 + ((tp - t0) * i) / 26;
      g = clamp01((f - ti) / 3);
      if (ti > 0 && f > back) g *= 1 - clamp01((f - back) / sec(0.4));
    }
    if (i >= 50) {
      const j = 99 - i;
      const ti = tf + ((tn - tf) * j) / 49;
      o = clamp01((f - ti) / 3);
      if (f > back) o *= 1 - clamp01((f - back) / sec(0.4));
    }
    out.push({g, o});
  }
  return out;
};

export const Panel: React.FC<{state: {g: number; o: number}[]; plate?: React.ReactNode; f: number}> = ({state, plate, f}) => {
  const P = PANEL;
  const r = P.lens / 2;
  return (
    <g>
      {/* desk slope and contact shadow */}
      <ellipse cx={540} cy={P.y + P.h + 18} rx={420} ry={30} fill="#000" opacity={0.5} filter="url(#v145soft)" />
      <rect x={P.x} y={P.y} width={P.w} height={P.h} rx={20} fill="url(#v145bezel)" filter="url(#v145shadow)" />
      <rect x={P.x + 18} y={P.y + 18} width={P.w - 36} height={P.h - 36} rx={12} fill={C.steel} />
      <rect x={P.x + 18} y={P.y + 18} width={P.w - 36} height={3} fill="#5A6874" opacity={0.6} />
      {[[P.x + 12, P.y + 12], [P.x + P.w - 12, P.y + 12], [P.x + 12, P.y + P.h - 12], [P.x + P.w - 12, P.y + P.h - 12]].map(([x, y], k) => (
        <g key={k}><circle cx={x} cy={y} r={7} fill="#6A7884" /><line x1={x - 4} y1={y - 4} x2={x + 4} y2={y + 4} stroke="#2A3540" strokeWidth={2} /></g>
      ))}
      {state.map((s, i) => {
        const [x, y] = lensXY(i);
        const flick = s.g > 0 && s.g < 1 ? 0.6 + 0.4 * Math.sin(f * 2.3 + i) : 1;
        return (
          <g key={i}>
            <rect x={x - 4} y={y - 4} width={P.lens + 8} height={P.lens + 8} rx={8} fill="#0E171F" />
            <rect x={x} y={y} width={P.lens} height={P.lens} rx={6} fill="url(#v145lensoff)" />
            {s.o > 0 ? <rect x={x} y={y} width={P.lens} height={P.lens} rx={6} fill="url(#v145ox)" opacity={s.o} filter="url(#v145glow)" /> : null}
            {s.g > 0 ? <rect x={x} y={y} width={P.lens} height={P.lens} rx={6} fill="url(#v145gold)" opacity={s.g * flick} filter="url(#v145glow)" /> : null}
            <path d={`M${x + 6} ${y + 8} Q${x + r} ${y + 2} ${x + P.lens - 8} ${y + 8}`} stroke="#fff" strokeOpacity={0.22} strokeWidth={3} fill="none" />
          </g>
        );
      })}
      {/* nameplate */}
      <rect x={P.x + 60} y={P.y + P.h - 86} width={P.w - 120} height={56} rx={6} fill="#26323C" stroke="#56636E" strokeWidth={2} />
      {plate}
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
