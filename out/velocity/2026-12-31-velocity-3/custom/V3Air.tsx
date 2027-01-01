import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';

// 2026-12-31-velocity-3: Alaska Airlines' year in review. Web chat, cargo, pilots' route tool,
// maintenance AI, and the employees who make the final decisions. Every shot is drawn here; the kit
// adds the grade, the ILLUSTRATION tag and the captions. No logo, livery, tail or airfield anywhere.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const NAVY = '#0e1622';
const INK = '#16212e';
const PAPER = '#f2ece1';
const TEAL = '#3fd0c0';
const AMBER = '#f2a93b';
const RED = '#d8432f';
const GREEN = '#4cc27f';
const STEEL = '#8d9aa8';
const WHITE = '#eef3f7';
const SANS = 'Helvetica, Arial, sans-serif';

const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};
const E = (x: number) => EASE.standard(clamp01(x));
const D = (x: number) => EASE.decel(clamp01(x));
const back = (x: number) => {
  const u = clamp01(x);
  const c = 1.7;
  return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2);
};
type Ctx = {f: number; film: FilmData; from: number; end: number};
const at = (film: FilmData, line: string, word: string, occ = 1) => resolveAt({line, word, occurrence: occ}, film.timing);
// progress from frame a over d seconds
const pr = (f: number, a: number, d: number) => clamp01((f - a) / (d * FPS));

const Defs: React.FC = () => (
  <defs>
    <radialGradient id="v3bg" cx="50%" cy="40%" r="75%">
      <stop offset="0%" stopColor="#1e2c3e" />
      <stop offset="60%" stopColor="#121c29" />
      <stop offset="100%" stopColor="#0a1018" />
    </radialGradient>
    <filter id="v3soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="40" />
    </filter>
    <filter id="v3glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="10" />
    </filter>
    <filter id="v3shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="18" stdDeviation="18" floodColor="#000" floodOpacity="0.5" />
    </filter>
    <linearGradient id="v3sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stopColor="#f0b36a" />
      <stop offset="55%" stopColor="#8fb3cf" />
      <stop offset="100%" stopColor="#4f7597" />
    </linearGradient>
    <linearGradient id="v3nacelle" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stopColor="#c9d1d9" />
      <stop offset="50%" stopColor="#8a96a3" />
      <stop offset="100%" stopColor="#4a5562" />
    </linearGradient>
    <linearGradient id="v3steel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stopColor="#dfe5ea" />
      <stop offset="100%" stopColor="#7d8893" />
    </linearGradient>
  </defs>
);

// Soft light that drifts on its own, so no frame is ever a still.
const Back: React.FC<{f: number; tint?: string}> = ({f, tint = '#2a4058'}) => {
  const t = f / FPS;
  const b = [];
  for (let i = 0; i < 6; i++) {
    const x = 540 + Math.sin(t * (0.18 + rnd(i) * 0.2) + i * 2) * 420;
    const y = 300 + rnd(i + 7) * 1000 + Math.cos(t * 0.25 + i) * 90;
    const r = 180 + rnd(i + 3) * 160;
    b.push(<ellipse key={i} cx={x} cy={y} rx={r * 1.3} ry={r} fill={i % 2 ? tint : '#3a3226'} opacity={0.45} filter="url(#v3soft)" />);
  }
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={NAVY} />
      <rect x={0} y={0} width={W} height={H} fill="url(#v3bg)" />
      {b}
    </g>
  );
};

const Dust: React.FC<{f: number; n?: number; col?: string}> = ({f, n = 26, col = '#c9d6e3'}) => {
  const t = f / FPS;
  const o = [];
  for (let i = 0; i < n; i++) {
    const life = 4 + rnd(i) * 4;
    const ph = ((t + rnd(i + 5) * life) % life) / life;
    const x = 80 + rnd(i + 9) * 920 + Math.sin(t * 0.9 + i) * 30;
    const y = 1150 - ph * 950;
    o.push(<circle key={i} cx={x} cy={y} r={1.5 + rnd(i + 3) * 2.5} fill={col} opacity={Math.sin(ph * Math.PI) * 0.45} />);
  }
  return <g>{o}</g>;
};

const Label: React.FC<{x: number; y: number; text: string; a: number; size?: number; anchor?: 'start' | 'middle' | 'end'; fill?: string; plate?: string}> = ({x, y, text, a, size = 48, anchor = 'middle', fill = WHITE, plate = '#0a1118'}) => {
  if (a <= 0.001) return null;
  const w = text.length * size * 0.6 + 36;
  const x0 = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w : x - 18;
  return (
    <g opacity={a} transform={`translate(0 ${(1 - a) * 14})`}>
      <rect x={x0} y={y - size * 0.95} width={w} height={size * 1.3} rx={10} fill={plate} opacity={0.82} />
      <text x={x} y={y} textAnchor={anchor} fontFamily={MONO} fontWeight={700} fontSize={size} fill={fill}>{text}</text>
    </g>
  );
};

// ---------------------------------------------------------------- the tablet and its chat (s1, s13)

const TX = 140, TY = 390, TW = 800, TH = 640;
const SX = TX + 28, SY = TY + 28, SW = TW - 56, SH = TH - 56;
const QUESTIONS = ['Can I add a checked bag?', 'Is my flight on time?', 'Where is my bag?', 'Can I pick a new seat?', 'How do I use my credit?', 'Can I bring my dog?', 'Is there wifi on board?', 'Can I change my flight?'];

const Bubble: React.FC<{x: number; y: number; text: string; a?: number; guest?: boolean; size?: number; w?: number}> = ({x, y, text, a = 1, guest = true, size = 40, w}) => {
  const bw = w || text.length * size * 0.52 + 56;
  const bx = guest ? x - bw : x;
  return (
    <g opacity={a}>
      <rect x={bx} y={y} width={bw} height={size * 1.75} rx={size * 0.7} fill={guest ? '#ffe2ad' : '#dfe9f2'} />
      <text x={bx + 28} y={y + size * 1.17} fontFamily={SANS} fontWeight={600} fontSize={size} fill="#1b2430">{text}</text>
    </g>
  );
};

// The chat as it stands at local time u (seconds since the film's start); u = 0 is frame 0.
const ChatScreen: React.FC<{u: number; fill: number; pop: number; oy?: number}> = ({u, fill, pop, oy = 0}) => {
  const scroll = u * 64 + pop * 100;
  const rows = [];
  for (let i = 0; i < QUESTIONS.length; i++) {
    const y = SY + 310 + i * 104 - scroll;
    if (y < SY + 240 || y > SY + SH + 20) continue;
    const a = clamp01((y - (SY + 240)) / 60) * clamp01((SY + SH - 84 - y) / 40 + 1);
    const last = i === QUESTIONS.length - 1;
    const pa = last ? pop : 1;
    rows.push(<Bubble key={i} x={SX + SW - 24 - (i % 2) * 30} y={y} text={QUESTIONS[(i + 3) % QUESTIONS.length]} a={a * pa} size={48} />);
  }
  const mx = SX + 40, mw = SW - 80, my = SY + 166;
  return (
    <g transform={`translate(0 ${oy})`}>
      <rect x={SX} y={SY} width={SW} height={SH} rx={22} fill="#f5f7f9" />
      <rect x={SX} y={SY} width={SW} height={84} rx={22} fill="#1f3550" />
      <rect x={SX} y={SY + 60} width={SW} height={24} fill="#1f3550" />
      <text x={SX + 36} y={SY + 60} fontFamily={SANS} fontWeight={700} fontSize={48} fill={WHITE}>Guest chat</text>
      <circle cx={SX + SW - 48} cy={SY + 43} r={12} fill={GREEN} />
      <rect x={mx} y={my} width={mw} height={30} rx={15} fill="#dde3ea" />
      <rect x={mx} y={my} width={Math.max(0, mw * fill)} height={30} rx={15} fill={GREEN} />
      <line x1={mx + mw / 2} y1={my - 14} x2={mx + mw / 2} y2={my + 44} stroke="#1b2430" strokeWidth={5} />
      <text x={mx + mw / 2} y={my + 96} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#1b2430">HALF</text>
      <text x={mx} y={my - 20} fontFamily={MONO} fontWeight={700} fontSize={48} fill="#4a5a6b">RESOLVED</text>
      {rows}
    </g>
  );
};

const Tablet: React.FC<{children: React.ReactNode}> = ({children}) => (
  <g>
    <rect x={TX} y={TY} width={TW} height={TH} rx={48} fill="#070b10" stroke="#34465b" strokeWidth={6} filter="url(#v3shadow)" />
    <clipPath id="v3scr">
      <rect x={SX} y={SY} width={SW} height={SH} rx={22} />
    </clipPath>
    <g clipPath="url(#v3scr)">{children}</g>
    <circle cx={TX + TW / 2} cy={TY + 14} r={5} fill="#2a3644" />
  </g>
);

const S1: React.FC<Ctx> = ({f, film, from, end}) => {
  const half = at(film, 'l1', 'half');
  const q = at(film, 'l1', 'questions');
  const fill = 0.46 * D((f - sec(0.15)) / Math.max(1, half - sec(0.15)));
  const pop = back(pr(f, q, 0.35));
  const push = lerp(1, 1.05, E((f - from) / (end - from)));
  return (
    <g>
      <g transform={`translate(540 730) scale(${push}) translate(-540 -730)`}>
        <Tablet>
          <ChatScreen u={f / FPS} fill={fill} pop={pop} />
        </Tablet>
      </g>
      <Label x={540} y={1100} text="THE AIRLINE'S FIGURE" a={E(pr(f, q, 0.3))} />
    </g>
  );
};
const sec = (s: number) => Math.round(s * FPS);

// ---------------------------------------------------------------- s2 one chat, resolved

const S2: React.FC<Ctx> = ({f, film, from, end}) => {
  const hw = at(film, 'l1', "Hawaiian's");
  const web = at(film, 'l1', 'web');
  const chat = at(film, 'l1', 'chat');
  const res = at(film, 'l1', 'resolved');
  const push = lerp(1, 1.07, E((f - from) / (end - from)));
  const typing = f < chat && f > from + sec(0.3);
  const rep = back(pr(f, chat, 0.35));
  const ck = back(pr(f, res, 0.4));
  return (
    <g transform={`translate(540 710) scale(${push}) translate(-540 -710)`}>
      <rect x={110} y={362} width={860} height={698} rx={36} fill="#f5f7f9" filter="url(#v3shadow)" />
      <rect x={110} y={362} width={860} height={112} rx={36} fill="#1f3550" />
      <rect x={110} y={434} width={860} height={40} fill="#1f3550" />
      <g opacity={E(pr(f, hw, 0.3))} transform={`translate(${(1 - E(pr(f, hw, 0.3))) * -30} 0)`}>
        <text x={160} y={436} fontFamily={MONO} fontWeight={700} fontSize={48} fill={WHITE}>ALASKA AND HAWAIIAN</text>
      </g>
      <g opacity={E(pr(f, web, 0.3))}>
        <rect x={160} y={494} width={290} height={70} rx={35} fill="#e3ebf3" />
        <text x={305} y={545} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#1f3550">WEB CHAT</text>
      </g>
      <Bubble x={920} y={588} text="Can I change my flight?" size={48} />
      {typing && (
        <g>
          <rect x={160} y={752} width={170} height={84} rx={42} fill="#dfe9f2" />
          {[0, 1, 2].map((i) => (
            <circle key={i} cx={205 + i * 40} cy={794 - Math.max(0, Math.sin((f / FPS) * 9 - i * 0.9)) * 10} r={10} fill="#60758a" />
          ))}
        </g>
      )}
      {f >= chat && (
        <g opacity={clamp01(rep)} transform={`translate(0 ${(1 - rep) * 30})`}>
          <text x={163} y={738} fontFamily={MONO} fontWeight={700} fontSize={48} fill="#5d6f82">CHAT ASSISTANT</text>
          <Bubble x={160} y={752} text="Yes. Here are your options." size={48} guest={false} />
          <rect x={160} y={860} width={440} height={80} rx={40} fill="none" stroke="#1f3550" strokeWidth={4} />
          <text x={380} y={917} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={48} fill="#1f3550">Pick a new time</text>
        </g>
      )}
      {f >= res && (
        <g transform={`translate(790 902) scale(${ck})`}>
          <circle r={56} fill={GREEN} />
          <path d="M -26 2 L -6 22 L 29 -20" fill="none" stroke="#fff" strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" />
        </g>
      )}
      {f >= res && (
        <g opacity={E(pr(f, res + sec(0.15), 0.3))}>
          <rect x={560} y={968} width={360} height={74} rx={37} fill={GREEN} />
          <text x={740} y={1021} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#fff">RESOLVED</text>
        </g>
      )}
    </g>
  );
};

// ---------------------------------------------------------------- s3 the review page

const S3: React.FC<Ctx> = ({f, film, from, end}) => {
  const says = at(film, 'l1', 'says');
  // the source's sentence, verbatim, broken into four lines so it reads at 56 px
  const lines = ["Alaska and Hawaiian's", 'web chat assistant', 'resolved nearly half', 'of guest inquiries.'];
  const k = E((f - from) / Math.max(1, says - from));
  const track = lerp(14, -14, E((f - from) / (end - from)));
  return (
    <g transform={`translate(${track} 0)`}>
      <g transform="rotate(-1.5 540 730)" filter="url(#v3shadow)">
        <rect x={120} y={360} width={840} height={745} rx={8} fill={PAPER} />
        <text x={166} y={430} fontFamily={MONO} fontWeight={700} fontSize={48} fill="#6b6456">ALASKA AIRLINES NEWSROOM</text>
        <rect x={166} y={450} width={748} height={3} fill="#cbbfa9" />
        <text x={166} y={534} fontFamily={SERIF} fontWeight={700} fontSize={72} fill="#1d232a">Year in review</text>
        <text x={166} y={598} fontFamily={MONO} fontWeight={700} fontSize={48} fill="#8a4b2a">DECEMBER 29TH</text>
        <rect x={166} y={630} width={720} height={18} rx={9} fill="#d4cab8" />
        {lines.map((t, i) => {
          const y = 732 + i * 78;
          const w = [620, 560, 600, 520][i];
          const kk = clamp01(k * 4 - i);
          return (
            <g key={i}>
              <rect x={158} y={y - 54} width={w * kk} height={72} fill="#ffe14d" opacity={0.75} />
              <text x={166} y={y} fontFamily={SERIF} fontWeight={600} fontSize={56} fill="#1d232a">{t}</text>
            </g>
          );
        })}
        {[0, 1].map((i) => (
          <rect key={i} x={166} y={1020 + i * 40} width={[730, 560][i]} height={18} rx={9} fill="#d4cab8" />
        ))}
      </g>
    </g>
  );
};

// ---------------------------------------------------------------- s4 the two belts, s5 the pile

const Crate: React.FC<{x: number; y: number; s?: number; r?: number; shade?: number}> = ({x, y, s = 1, r = 0, shade = 0}) => (
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}>
    <rect x={-44} y={-36} width={88} height={72} rx={6} fill={shade ? '#a9784a' : '#b98856'} stroke="#6e4a2b" strokeWidth={3} />
    <rect x={-44} y={-6} width={88} height={12} fill="#d9b98a" opacity={0.8} />
    <rect x={-6} y={-36} width={12} height={72} fill="#d9b98a" opacity={0.6} />
  </g>
);

const beltPt = (p: [number, number], q: [number, number], u: number): [number, number] => [lerp(p[0], q[0], u), lerp(p[1], q[1], u)];

const S4: React.FC<Ctx> = ({f, film, from, end}) => {
  const moved = at(film, 'l2', 'moved');
  const air = at(film, 'l2', 'airlines');
  const t = (f - from) / FPS;
  const tm = (moved - from) / FPS;
  // distance travelled: slow until moved, then fast
  const dist = (tt: number) => (tt < tm ? tt * 60 : tm * 60 + (tt - tm) * 60 + 180 * (1 - Math.exp(-(tt - tm) * 3)) + (tt - tm) * 120);
  const d = dist(t);
  const truck = lerp(0, -60, E((f - from) / (end - from)));
  const A: [number, number] = [-80, 470], B: [number, number] = [-80, 1010], M: [number, number] = [600, 740], Z: [number, number] = [1200, 740];
  const segLen = (p: [number, number], q: [number, number]) => Math.hypot(q[0] - p[0], q[1] - p[1]);
  const L1 = segLen(A, M), L2 = segLen(B, M), L3 = segLen(M, Z);
  const crates = [];
  for (let i = 0; i < 9; i++) {
    for (const [lane, P, LL] of [[0, A, L1], [1, B, L2]] as [number, [number, number], number][]) {
      let s = ((d + i * 150 + lane * 75) % (LL + L3));
      let pt: [number, number];
      if (s < LL) pt = beltPt(P, M, s / LL);
      else pt = beltPt(M, Z, (s - LL) / L3);
      crates.push(<Crate key={`${lane}-${i}`} x={pt[0]} y={pt[1] - 50} shade={lane} />);
    }
  }
  const Belt: React.FC<{p: [number, number]; q: [number, number]}> = ({p, q}) => {
    const ang = (Math.atan2(q[1] - p[1], q[0] - p[0]) * 180) / Math.PI;
    const len = segLen(p, q);
    const ticks = [];
    for (let x = -((d * 1.0) % 40); x < len; x += 40) ticks.push(<rect key={x} x={x} y={-6} width={6} height={28} fill="#46576a" />);
    return (
      <g transform={`translate(${p[0]} ${p[1]}) rotate(${ang})`}>
        <rect x={0} y={-10} width={len} height={36} rx={10} fill="#23303f" stroke="#3e5064" strokeWidth={3} />
        {ticks}
      </g>
    );
  };
  const la = E(pr(f, air, 0.3));
  return (
    <g>
      <g transform={`translate(${truck} 0)`}>
        <Belt p={A} q={M} />
        <Belt p={B} q={M} />
        <Belt p={M} q={Z} />
        {crates}
      </g>
      <g opacity={la}>
        <Label x={150} y={430} text="ALASKA" a={la} anchor="start" fill={AMBER} />
        <Label x={150} y={1090} text="HAWAIIAN" a={la} anchor="start" fill={AMBER} />
      </g>
    </g>
  );
};

const S5: React.FC<Ctx> = ({f, film, from, end}) => {
  const mil = at(film, 'l2', 'million');
  const pounds = at(film, 'l2', 'pounds');
  const cargo = at(film, 'l2', 'cargo');
  const push = lerp(1, 1.06, E((f - from) / (end - from)));
  // pyramid of crates, landing one by one until the last big one thuds on "pounds"
  const slots: [number, number][] = [];
  for (let r = 0; r < 4; r++) for (let c = 0; c < 6 - r; c++) slots.push([540 + (c - (5 - r) / 2) * 96, 1020 - r * 78]);
  const n = slots.length;
  const crates = slots.map(([x, y], i) => {
    const land = lerp(from + sec(0.1), pounds, i / (n - 1));
    const u = clamp01((f - land + sec(0.3)) / sec(0.3));
    if (u <= 0) return null;
    const yy = lerp(y - 500, y, EASE.accel(u));
    return <Crate key={i} x={x} y={yy} shade={i % 2} />;
  });
  const thud = f >= pounds ? Math.exp(-(f - pounds) / 5) * Math.sin((f - pounds) * 0.9) * 10 : 0;
  const st = clamp01((f - mil) / sec(0.22));
  const so = f >= mil ? 1 : 0;
  const big = f >= pounds - sec(0.3) ? clamp01((f - pounds + sec(0.3)) / sec(0.3)) : 0;
  return (
    <g transform={`translate(540 760) scale(${push}) translate(-540 -760) translate(0 ${thud})`}>
      <rect x={120} y={1062} width={840} height={10} rx={5} fill="#2c3a4a" />
      {crates}
      <g opacity={so} transform={`translate(540 642) scale(${lerp(1.5, 1, EASE.decel(st))})`}>
        <text x={0} y={0} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={230} fill={WHITE} stroke={NAVY} strokeWidth={6} paintOrder="stroke">69.7</text>
        <text x={0} y={80} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={60} fill={AMBER} stroke={NAVY} strokeWidth={5} paintOrder="stroke">MILLION POUNDS</text>
      </g>
      <Label x={540} y={432} text="BOTH AIRLINES, TOGETHER" a={E(pr(f, cargo, 0.3))} />
    </g>
  );
};

// ---------------------------------------------------------------- s6 the map

const MX = 150, MY = 470, MW = 780;
const PLACES: Record<string, [number, number]> = {
  Juneau: [-134.4197222, 58.3019444],
  Fairbanks: [-147.7163889, 64.8377778],
  Bethel: [-161.7558333, 60.7922222],
  Nome: [-165.4063889, 64.5011111],
  Kotzebue: [-162.5966667, 66.8983333],
  Dillingham: [-158.4575, 59.0397222],
};
const P = (name: string) => akProject(PLACES[name][0], PLACES[name][1], {x: MX, y: MY, w: MW});

const Arrow: React.FC<{p: [number, number]; q: [number, number]; bend: number; k: number; f: number; col?: string; w?: number}> = ({p, q, bend, k, f, col = AMBER, w = 7}) => {
  if (k <= 0) return null;
  const mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2;
  const dx = q[0] - p[0], dy = q[1] - p[1];
  const cx = mx - dy * bend, cy = my + dx * bend;
  const d = `M ${p[0]} ${p[1]} Q ${cx} ${cy} ${q[0]} ${q[1]}`;
  const kk = clamp01(k);
  // the head at parameter kk along the curve
  const bx = (1 - kk) * (1 - kk) * p[0] + 2 * (1 - kk) * kk * cx + kk * kk * q[0];
  const by = (1 - kk) * (1 - kk) * p[1] + 2 * (1 - kk) * kk * cy + kk * kk * q[1];
  const tx = 2 * (1 - kk) * (cx - p[0]) + 2 * kk * (q[0] - cx);
  const ty = 2 * (1 - kk) * (cy - p[1]) + 2 * kk * (q[1] - cy);
  const ang = (Math.atan2(ty, tx) * 180) / Math.PI;
  return (
    <g>
      <path d={d} fill="none" stroke={col} strokeWidth={w} strokeLinecap="round" pathLength={1000} strokeDasharray={`${1000 * kk} 2000`} opacity={0.9} />
      <path d={d} fill="none" stroke="#fff" strokeWidth={w * 0.35} strokeLinecap="round" pathLength={1000} strokeDasharray="8 40" strokeDashoffset={-f * 3} opacity={0.5 * (kk > 0.98 ? 1 : 0)} />
      <g transform={`translate(${bx} ${by}) rotate(${ang})`}>
        <path d="M 14 0 L -14 -12 L -8 0 L -14 12 Z" fill={col} />
      </g>
    </g>
  );
};

const S6: React.FC<Ctx> = ({f, film, from, end}) => {
  const to = at(film, 'l2', 'to');
  const frm = at(film, 'l2', 'from');
  const within = at(film, 'l2', 'within');
  const ak = at(film, 'l2', 'alaska');
  const push = lerp(1, 1.06, E((f - from) / (end - from)));
  const sc = MW / 1000;
  const dots = ['Juneau', 'Fairbanks', 'Bethel', 'Nome', 'Kotzebue', 'Dillingham'].map((n) => {
    const [x, y] = P(n);
    return <circle key={n} cx={x} cy={y} r={9} fill={WHITE} opacity={0.85} />;
  });
  const drawK = (a: number) => D((f - a + sec(0.25)) / sec(0.4));
  return (
    <g transform={`translate(540 680) scale(${push}) translate(-540 -680)`}>
      <path d={AK_GEO_PATH} transform={`translate(${MX} ${MY}) scale(${sc})`} fill="#1f3044" stroke="#7f9bb8" strokeWidth={2.4 / sc} />
      {dots}
      <Arrow p={[1000, 1060]} q={P('Juneau')} bend={-0.25} k={drawK(to)} f={f} />
      <Arrow p={P('Fairbanks')} q={[1010, 560]} bend={-0.2} k={drawK(frm)} f={f} />
      <Arrow p={P('Bethel')} q={P('Nome')} bend={0.25} k={drawK(within)} f={f} col={TEAL} />
      <Arrow p={P('Fairbanks')} q={P('Kotzebue')} bend={0.2} k={drawK(within + sec(0.08))} f={f} col={TEAL} />
      <Arrow p={P('Dillingham')} q={P('Bethel')} bend={-0.3} k={drawK(within + sec(0.16))} f={f} col={TEAL} />
      <Label x={540} y={1010} text="ILLUSTRATIVE ROUTES" a={E(pr(f, ak, 0.3))} size={48} />
    </g>
  );
};

// ---------------------------------------------------------------- s7 the months

const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
const S7: React.FC<Ctx> = ({f, film, from, end}) => {
  const jul = at(film, 'l3', 'july');
  const pil = at(film, 'l3', 'pilots');
  const track = lerp(20, -20, E((f - from) / (end - from)));
  return (
    <g transform={`translate(${track} 0)`}>
      {MONTHS.map((m, i) => {
        const r = Math.floor(i / 6), c = i % 6;
        const x = 150 + c * 132, y = 500 + r * 220;
        let lit = 0;
        if (i === 6) lit = back(pr(f, jul, 0.3));
        else if (i > 6) lit = E(pr(f, lerp(jul + sec(0.2), pil, (i - 7) / 4), 0.2));
        const s = i === 6 ? lerp(1, 1.12, Math.sin(clamp01(pr(f, jul, 0.4)) * Math.PI)) : 1;
        return (
          <g key={m} transform={`translate(${x + 56} ${y + 80}) scale(${s}) translate(${-(x + 56)} ${-(y + 80)})`}>
            <rect x={x} y={y} width={112} height={160} rx={14} fill={lit > 0.05 ? '#3b2a12' : '#18222e'} stroke={lit > 0.05 ? AMBER : '#34465b'} strokeWidth={4} />
            <rect x={x} y={y} width={112} height={34} rx={14} fill={lit > 0.05 ? AMBER : '#2a3848'} opacity={0.35 + 0.65 * lit} />
            <text x={x + 56} y={y + 116} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={52} fill={lit > 0.05 ? AMBER : '#7a8898'}>{m}</text>
            {lit > 0.05 && <rect x={x} y={y} width={112} height={160} rx={14} fill={AMBER} opacity={0.18 * lit} filter="url(#v3glow)" />}
          </g>
        );
      })}
      <rect x={150 + 6 * 0} y={930} width={lerp(0, 784, E(pr(f, jul, (pil - jul) / FPS + 0.2)))} height={8} rx={4} fill={AMBER} opacity={0.0} />
    </g>
  );
};

// ---------------------------------------------------------------- s8 the cockpit

const Clouds: React.FC<{f: number; x0: number; x1: number; y0: number; y1: number; speed: number}> = ({f, x0, x1, y0, y1, speed}) => {
  const t = f / FPS;
  const o = [];
  for (let i = 0; i < 9; i++) {
    const span = x1 - x0 + 400;
    const x = x1 + 200 - (((t * speed * (0.6 + rnd(i) * 0.8) + rnd(i + 4) * span) % span));
    const y = y0 + rnd(i + 8) * (y1 - y0);
    const r = 40 + rnd(i + 2) * 70;
    o.push(<ellipse key={i} cx={x} cy={y} rx={r * 2} ry={r * 0.6} fill="#fff" opacity={0.55} />);
  }
  return <g>{o}</g>;
};

const S8: React.FC<Ctx> = ({f, film, from, end}) => {
  const fly = at(film, 'l3', 'fly');
  const had = at(film, 'l3', 'had');
  const push = lerp(1, 1.05, E((f - from) / (end - from)));
  const thr = E(pr(f, fly - sec(0.2), 0.3));
  const reach = E(pr(f, had - sec(0.35), 0.35));
  const glow = 0.4 + 0.6 * E(pr(f, had, 0.25));
  // hand: from the throttle to the iPad
  const hx = lerp(lerp(500, 540, thr), 700, reach);
  const hy = lerp(lerp(930, 905, thr), 770, reach);
  const sh: [number, number] = [380, 790];
  const el: [number, number] = [lerp(430, 470, reach), lerp(930, 900, reach)];
  return (
    <g transform={`translate(540 760) scale(${push}) translate(-540 -760)`}>
      <clipPath id="v3win">
        <path d="M 560 420 L 1000 380 L 1000 800 L 600 780 Z" />
      </clipPath>
      <g clipPath="url(#v3win)">
        <rect x={540} y={320} width={480} height={500} fill="url(#v3sky)" />
        <Clouds f={f} x0={540} x1={1020} y0={560} y1={780} speed={520} />
      </g>
      <path d="M 560 420 L 1000 380 L 1000 800 L 600 780 Z" fill="none" stroke="#2a3644" strokeWidth={26} strokeLinejoin="round" />
      <rect x={120} y={820} width={900} height={280} fill="#111820" />
      <rect x={120} y={820} width={900} height={10} fill="#2d3a48" />
      {[0, 1, 2].map((i) => (
        <rect key={i} x={640 + i * 110} y={860} width={90} height={70} rx={8} fill="#0b2230" stroke="#24516a" strokeWidth={3} opacity={0.9} />
      ))}
      {/* throttle quadrant */}
      <rect x={470} y={930} width={90} height={60} rx={8} fill="#1d2731" />
      <g transform={`translate(515 960) rotate(${lerp(-18, 14, thr)})`}>
        <rect x={-7} y={-70} width={14} height={70} fill="#56677a" />
        <rect x={-24} y={-86} width={48} height={24} rx={8} fill="#8796a6" />
      </g>
      {/* iPad on its window mount */}
      <g transform="translate(700 700) rotate(-6)">
        <rect x={-10} y={-10} width={200} height={140} rx={16} fill="#05080c" stroke="#3a4a5c" strokeWidth={4} />
        <rect x={4} y={4} width={172} height={112} rx={8} fill="#0d2a38" opacity={glow} />
        <path d="M 20 96 Q 80 20 160 30" fill="none" stroke={TEAL} strokeWidth={5} opacity={glow} />
        <circle cx={20} cy={96} r={6} fill={WHITE} opacity={glow} />
      </g>
      <rect x={690} y={700} width={190} height={130} fill={TEAL} opacity={0.12 * glow} filter="url(#v3glow)" />
      {/* pilot: seat, torso, head in profile with headset */}
      <path d="M 170 1100 L 190 600 Q 200 540 260 540 L 300 540 L 300 1100 Z" fill="#1a2430" />
      <path d="M 250 1100 L 260 800 Q 270 700 360 690 Q 440 690 450 800 L 470 1100 Z" fill="#203049" />
      <path d="M 330 700 L 352 650 L 392 650 L 410 702 Z" fill="#c99a7a" />
      <ellipse cx={372} cy={598} rx={62} ry={74} fill="#c99a7a" />
      <path d="M 314 580 Q 320 512 384 516 Q 436 522 440 576 Q 420 548 380 550 Q 336 552 314 600 Z" fill="#2b1f1a" />
      <path d="M 430 600 Q 446 606 440 622 L 432 640 Q 428 650 420 646" fill="#c99a7a" />
      <path d="M 318 560 Q 372 490 428 560" fill="none" stroke="#1b1f25" strokeWidth={12} />
      <ellipse cx={334} cy={598} rx={22} ry={30} fill="#1b1f25" />
      <ellipse cx={408} cy={588} rx={6} ry={7} fill="#2b1f1a" />
      <path d="M 396 572 L 420 570" stroke="#2b1f1a" strokeWidth={5} strokeLinecap="round" />
      <path d="M 340 622 Q 380 666 430 650" fill="none" stroke="#1b1f25" strokeWidth={6} />
      <circle cx={432} cy={650} r={7} fill="#1b1f25" />
      {/* arm */}
      <path d={`M ${sh[0]} ${sh[1]} L ${el[0]} ${el[1]} L ${hx} ${hy}`} fill="none" stroke="#203049" strokeWidth={46} strokeLinecap="round" strokeLinejoin="round" />
      <circle cx={hx} cy={hy} r={22} fill="#c99a7a" />
      <rect x={hx - 4} y={hy - 30} width={12} height={22} rx={6} fill="#c99a7a" opacity={reach} />
      <rect x={120} y={1050} width={900} height={60} fill="#0c1218" opacity={0.7} />
    </g>
  );
};

// ---------------------------------------------------------------- s9 the route tool on the iPad

const S9: React.FC<Ctx> = ({f, film, from, end}) => {
  const ai = at(film, 'l3', 'ai');
  const route = at(film, 'l3', 'route');
  const on = at(film, 'l3', 'on');
  const push = lerp(1, 1.06, E((f - from) / (end - from)));
  const t = (f - from) / FPS;
  const X0 = 130, Y0 = 385, DW = 820, DH = 510;
  const o: [number, number] = [240, 800], dst: [number, number] = [840, 480];
  const stormK = E(pr(f, from, (ai - from) / FPS));
  const scx = lerp(760, 540, stormK) + Math.sin(t * 1.4) * 6, scy = lerp(830, 630, stormK);
  const newK = D((f - route + sec(0.35)) / sec(0.35));
  const planDim = 1 - 0.7 * newK;
  const cx = 360, cy = 450;
  const d = `M ${o[0]} ${o[1]} Q ${cx} ${cy} ${dst[0]} ${dst[1]}`;
  const u = clamp01((f - route) / sec(2.2)) * 0.8;
  const px = (1 - u) * (1 - u) * o[0] + 2 * (1 - u) * u * cx + u * u * dst[0];
  const py = (1 - u) * (1 - u) * o[1] + 2 * (1 - u) * u * cy + u * u * dst[1];
  const tx = 2 * (1 - u) * (cx - o[0]) + 2 * u * (dst[0] - cx), ty = 2 * (1 - u) * (cy - o[1]) + 2 * u * (dst[1] - cy);
  const ang = (Math.atan2(ty, tx) * 180) / Math.PI;
  const rings = [];
  for (let i = 0; i < 3; i++) {
    const ph = ((f - ai) / FPS * 1.4 + i / 3) % 1;
    if (f >= ai && f < route + sec(0.4)) rings.push(<circle key={i} cx={o[0]} cy={o[1]} r={30 + ph * 420} fill="none" stroke={TEAL} strokeWidth={4} opacity={(1 - ph) * 0.6} />);
  }
  const grid = [];
  for (let gx = X0 + 40; gx < X0 + DW; gx += 80) grid.push(<line key={'x' + gx} x1={gx} y1={Y0} x2={gx} y2={Y0 + DH} stroke="#1c3a4c" strokeWidth={2} />);
  for (let gy = Y0 + 40; gy < Y0 + DH; gy += 80) grid.push(<line key={'y' + gy} x1={X0} y1={gy} x2={X0 + DW} y2={gy} stroke="#1c3a4c" strokeWidth={2} />);
  return (
    <g>
      <g transform={`translate(540 640) scale(${push}) translate(-540 -640)`}>
        <rect x={X0 - 30} y={Y0 - 30} width={DW + 60} height={DH + 60} rx={44} fill="#05080c" stroke="#3a4a5c" strokeWidth={5} filter="url(#v3shadow)" />
        <clipPath id="v3ipad">
          <rect x={X0} y={Y0} width={DW} height={DH} rx={18} />
        </clipPath>
        <g clipPath="url(#v3ipad)">
          <rect x={X0} y={Y0} width={DW} height={DH} fill="#0b1c28" />
          {grid}
          <g opacity={0.85}>
            <ellipse cx={scx} cy={scy} rx={170} ry={130} fill="#2f8a4a" opacity={0.55} />
            <ellipse cx={scx + 10} cy={scy - 6} rx={110} ry={84} fill="#d8c23a" opacity={0.7} />
            <ellipse cx={scx + 18} cy={scy - 10} rx={52} ry={40} fill="#d8432f" opacity={0.85} />
          </g>
          <line x1={o[0]} y1={o[1]} x2={dst[0]} y2={dst[1]} stroke={WHITE} strokeWidth={6} strokeDasharray="22 14" opacity={planDim} />
          {rings}
          <path d={d} fill="none" stroke={TEAL} strokeWidth={10} strokeLinecap="round" pathLength={1000} strokeDasharray={`${1000 * newK} 2000`} />
          <circle cx={o[0]} cy={o[1]} r={14} fill={WHITE} />
          <circle cx={dst[0]} cy={dst[1]} r={14} fill="none" stroke={WHITE} strokeWidth={5} />
          {newK > 0.99 && (
            <g transform={`translate(${px} ${py}) rotate(${ang})`}>
              <path d="M 26 0 L -6 -6 L -14 -26 L -22 -26 L -16 -5 L -26 -4 L -30 -12 L -36 -12 L -32 0 L -36 12 L -30 12 L -26 4 L -16 5 L -22 26 L -14 26 L -6 6 Z" fill={WHITE} />
            </g>
          )}
        </g>
      </g>
      <Label x={540} y={1000} text="SUPPORTS OPERATIONS" a={E(pr(f, on, 0.3))} />
      <Label x={540} y={1070} text="AND FUEL EFFICIENCY" a={E(pr(f, on + sec(0.05), 0.3))} />
    </g>
  );
};

// ---------------------------------------------------------------- s10 the hangar

const Mechanic: React.FC<{x: number; y: number; arm: number; s?: number}> = ({x, y, arm, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M -30 0 L -40 -180 L 40 -180 L 30 0 Z" fill="#2b3644" />
    <path d="M -58 -180 Q -60 -330 0 -340 Q 60 -330 58 -180 Z" fill={AMBER} />
    <rect x={-58} y={-260} width={116} height={14} fill="#f4f1e6" opacity={0.9} />
    <rect x={-58} y={-220} width={116} height={14} fill="#f4f1e6" opacity={0.9} />
    <path d="M -22 -340 L -20 -360 L 20 -360 L 22 -340 Z" fill="#c99a7a" />
    <ellipse cx={0} cy={-400} rx={44} ry={50} fill="#b98a6c" />
    <path d="M -50 -412 Q -46 -462 4 -462 Q 48 -460 50 -414 Z" fill="#1f3550" />
    <path d="M -50 -414 L -92 -408 L -50 -400 Z" fill="#1f3550" />
    <g transform={`translate(-40 -300) rotate(${lerp(30, -20, arm)})`}>
      <rect x={-16} y={0} width={32} height={130} rx={16} fill={AMBER} />
      <circle cx={0} cy={138} r={18} fill="#2b2b2b" />
      <g transform={`translate(0 140) rotate(${lerp(-40, 50, arm)})`}>
        <rect x={-6} y={-70} width={12} height={80} rx={4} fill="#c9d1d9" />
        <circle cx={0} cy={-74} r={14} fill="none" stroke="#c9d1d9" strokeWidth={8} />
      </g>
    </g>
  </g>
);

const S10: React.FC<Ctx> = ({f, film, from, end}) => {
  const mt = at(film, 'l4', 'maintain');
  const push = lerp(1, 1.05, E((f - from) / (end - from)));
  const arm = E(pr(f, mt - sec(0.2), 0.3)) - 0.25 * E(pr(f, mt + sec(0.4), 0.4));
  const spin = (f / FPS) * 24;
  const blades = [];
  for (let i = 0; i < 18; i++) {
    const a = spin + (i * 360) / 18;
    blades.push(<path key={i} d="M 0 -40 Q 40 -140 20 -230 L -8 -230 Q 8 -140 -20 -40 Z" fill="#6f7b88" stroke="#3e4853" strokeWidth={2} transform={`rotate(${a})`} />);
  }
  const trusses = [];
  for (let i = 0; i < 7; i++) trusses.push(<line key={i} x1={i * 180 - 40} y1={300} x2={i * 180 + 80} y2={420} stroke="#26364a" strokeWidth={6} />);
  return (
    <g transform={`translate(540 700) scale(${push}) translate(-540 -700)`}>
      <rect x={0} y={300} width={W} height={120} fill="#131d29" />
      {trusses}
      <line x1={0} y1={420} x2={W} y2={420} stroke="#26364a" strokeWidth={8} />
      <path d={`M 0 1000 L ${W} 1000 L ${W} 1920 L 0 1920 Z`} fill="#1a232d" />
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <line key={i} x1={540} y1={1000} x2={-600 + i * 460} y2={1300} stroke="#26313d" strokeWidth={4} />
      ))}
      <path d="M 860 420 L 700 1000 L 1080 1000 L 1080 420 Z" fill="#f7e3b0" opacity={0.07 + 0.03 * Math.sin(f * 0.2)} />
      <g transform="translate(430 680)">
        <circle r={290} fill="url(#v3nacelle)" />
        <circle r={250} fill="#1a2028" />
        {blades}
        <circle r={62} fill="#c9d1d9" />
        <circle r={14} cx={-14} cy={-14} fill="#fff" opacity={0.5} />
        <path d="M -290 0 A 290 290 0 0 1 290 0" fill="none" stroke="#fff" strokeWidth={6} opacity={0.15} />
      </g>
      <rect x={620} y={900} width={300} height={24} rx={6} fill="#3d4a58" />
      <rect x={640} y={924} width={14} height={76} fill="#3d4a58" />
      <rect x={886} y={924} width={14} height={76} fill="#3d4a58" />
      <Mechanic x={790} y={900} arm={arm} />
      <g transform="translate(980 430)">
        <rect x={-10} y={0} width={20} height={570} fill="#2d3946" />
        <rect x={-50} y={-10} width={100} height={46} rx={8} fill="#c9d1d9" />
        <rect x={-46} y={26} width={92} height={10} fill="#fff8e0" />
      </g>
    </g>
  );
};

// ---------------------------------------------------------------- s11 the log, s11b the timeline

const PARTS = ['A', 'B', 'C', 'D', 'B', 'E', 'B', 'F'];
const REP = [1, 4, 6];
const Icon: React.FC<{x: number; y: number; k: string; col: string}> = ({x, y, k, col}) => {
  if (k === 'B') return <path d={`M ${x - 20} ${y} L ${x - 10} ${y - 18} L ${x + 10} ${y - 18} L ${x + 20} ${y} L ${x + 10} ${y + 18} L ${x - 10} ${y + 18} Z`} fill={col} />;
  if (k === 'A' || k === 'E') return <circle cx={x} cy={y} r={18} fill={col} />;
  if (k === 'C') return <rect x={x - 17} y={y - 17} width={34} height={34} rx={4} fill={col} />;
  return <path d={`M ${x} ${y - 20} L ${x + 20} ${y + 16} L ${x - 20} ${y + 16} Z`} fill={col} />;
};

const LogRows: React.FC<{f: number; scanY: number; lit: number; checks?: number[]; x0?: number; w?: number; y0?: number; rowH?: number; size?: number; rows?: number}> = ({f, scanY, lit, checks = [], rows = 8, x0 = 150, w = 780, y0 = 462, rowH = 78, size = 48}) => (
  <g>
    {PARTS.slice(0, rows).map((p, i) => {
      const y = y0 + i * rowH;
      const rep = REP.indexOf(i) >= 0;
      const hit = rep ? lit : 0;
      const near = Math.abs(scanY - (y + rowH / 2)) < 60 ? 1 - Math.abs(scanY - (y + rowH / 2)) / 60 : 0;
      const ck = checks[REP.indexOf(i)] || 0;
      return (
        <g key={i}>
          <rect x={x0} y={y} width={w} height={rowH - 12} rx={10} fill={hit > 0.05 ? '#3b2a12' : '#18242f'} stroke={hit > 0.05 ? AMBER : '#2a3a4b'} strokeWidth={3} />
          <rect x={x0} y={y} width={w} height={rowH - 12} rx={10} fill={TEAL} opacity={0.18 * near} />
          <Icon x={x0 + 44} y={y + (rowH - 12) / 2} k={p} col={hit > 0.05 ? AMBER : '#7b8a9a'} />
          <text x={x0 + 86} y={y + (rowH - 12) / 2 + size * 0.36} fontFamily={MONO} fontWeight={700} fontSize={size} fill={hit > 0.05 ? AMBER : '#aab6c3'}>{`PART ${p}`}</text>
          {w - 400 > 0 && <rect x={x0 + 300} y={y + (rowH - 12) / 2 - 8} width={Math.min(w * 0.38, w - 400)} height={16} rx={8} fill="#2d3c4c" />}
          {ck > 0 && (
            <path d={`M ${x0 + w - 70} ${y + (rowH - 12) / 2} L ${x0 + w - 54} ${y + (rowH - 12) / 2 + 16} L ${x0 + w - 24} ${y + (rowH - 12) / 2 - 16}`} fill="none" stroke={WHITE} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" pathLength={100} strokeDasharray={`${100 * ck} 200`} />
          )}
        </g>
      );
    })}
  </g>
);

const S11: React.FC<Ctx> = ({f, film, from, end}) => {
  const use = at(film, 'l4', 'use');
  const rep = at(film, 'l4', 'repeat');
  const tilt = lerp(10, -10, E((f - from) / (end - from)));
  const scanY = f < use ? 420 : lerp(450, 1090, ((f - use) / Math.max(1, rep - use)) % 1.0001);
  const lit = back(pr(f, rep, 0.3));
  const link = D(pr(f, rep + sec(0.1), 0.4));
  const ys = REP.map((i) => 462 + i * 78 + 33);
  return (
    <g transform={`translate(0 ${tilt})`}>
      <rect x={120} y={352} width={840} height={756} rx={30} fill="#0c141c" stroke="#2a3a4b" strokeWidth={4} filter="url(#v3shadow)" />
      <Label x={150} y={420} text="MAINTENANCE LOG" a={E(pr(f, use, 0.3))} anchor="start" fill={TEAL} plate="#0c141c" />
      <LogRows f={f} scanY={f >= use ? scanY : -100} lit={f >= rep ? lit : 0} />
      {f >= use && f < rep + sec(0.2) && <rect x={130} y={scanY - 4} width={820} height={8} fill={TEAL} opacity={0.9} />}
      {f >= use && f < rep + sec(0.2) && <rect x={130} y={scanY - 30} width={820} height={60} fill={TEAL} opacity={0.2} filter="url(#v3glow)" />}
      {link > 0 && (
        <path d={`M 940 ${ys[0]} Q 1000 ${(ys[0] + ys[2]) / 2} 940 ${ys[2]}`} fill="none" stroke={AMBER} strokeWidth={6} pathLength={100} strokeDasharray={`${100 * link} 200`} />
      )}
      {link > 0 && ys.map((y, i) => <circle key={i} cx={940} cy={y} r={9 * link} fill={AMBER} />)}
    </g>
  );
};

const S11b: React.FC<Ctx> = ({f, film, from, end}) => {
  const issues = at(film, 'l4', 'issues');
  const soon = at(film, 'l4', 'sooner');
  const track = lerp(-20, 30, E((f - from) / (end - from)));
  const marks = [330, 560, 800];
  const jump = E(pr(f, soon - sec(0.25), 0.3));
  const fx = lerp(marks[2], marks[0], jump);
  const fy = 640 - Math.sin(jump * Math.PI) * 140;
  const ticks = [];
  for (let x = 150; x <= 930; x += 26) ticks.push(<line key={x} x1={x} y1={700} x2={x} y2={x % 130 === 20 ? 730 : 718} stroke="#4a5c70" strokeWidth={3} />);
  return (
    <g transform={`translate(${track} 0)`}>
      <g transform="translate(540 520)">
        <path d="M -170 0 Q -170 -18 -140 -20 L 150 -20 Q 190 -18 210 0 Q 190 18 150 20 L -140 20 Q -170 18 -170 0 Z" fill="#c9d1d9" />
        <path d="M -20 -10 L 50 -10 L -40 -110 L -70 -110 Z" fill="#aeb8c2" />
        <path d="M -20 10 L 50 10 L -40 90 L -70 90 Z" fill="#aeb8c2" />
        <path d="M -150 -14 L -190 -70 L -168 -70 L -120 -16 Z" fill="#aeb8c2" />
        {[-100, -70, -40, -10, 20, 50, 80, 110].map((x) => <circle key={x} cx={x} cy={-6} r={4} fill="#5a6672" />)}
      </g>
      <line x1={150} y1={700} x2={930} y2={700} stroke="#7f9bb8" strokeWidth={5} />
      {ticks}
      <rect x={marks[0]} y={690} width={(fx - marks[0])} height={20} fill={TEAL} opacity={0.0} />
      {jump > 0 && <rect x={marks[0]} y={760} width={(marks[2] - marks[0]) * jump} height={14} rx={7} fill={TEAL} opacity={0.5} />}
      {marks.map((x, i) => (
        <g key={i}>
          <line x1={x} y1={700} x2={x} y2={660} stroke={AMBER} strokeWidth={4} />
          <Icon x={x} y={800 + 0} k="B" col={AMBER} />
        </g>
      ))}
      <g transform={`translate(${fx} ${fy})`}>
        <line x1={0} y1={0} x2={0} y2={60} stroke={TEAL} strokeWidth={6} />
        <path d="M 0 -60 L 70 -40 L 0 -20 Z" fill={TEAL} />
        <line x1={0} y1={-60} x2={0} y2={0} stroke={TEAL} strokeWidth={6} />
      </g>
      <Label x={540} y={1010} text="ILLUSTRATIVE TIMELINE" a={E(pr(f, issues, 0.3))} />
    </g>
  );
};

// ---------------------------------------------------------------- s12 the employee reviews, s13 the stamp

const Part: React.FC<{x: number; y: number; r?: number}> = ({x, y, r = 0}) => (
  <g transform={`translate(${x} ${y}) rotate(${r})`}>
    <path d="M -70 -30 L 60 -30 Q 80 -30 80 -10 L 80 40 L 50 40 L 50 0 L -70 0 Z" fill="url(#v3steel)" stroke="#5a6570" strokeWidth={3} />
    <circle cx={-40} cy={-15} r={8} fill="#3d4650" />
    <circle cx={20} cy={-15} r={8} fill="#3d4650" />
    <path d="M 60 40 L 70 80 L 100 80 L 90 40 Z" fill={AMBER} />
    <line x1={65} y1={40} x2={66} y2={28} stroke="#c9a05a" strokeWidth={3} />
  </g>
);

// A gloved right hand pointing, drawn finger by finger. The fingertip is at (0, 0); `rot` turns it.
const GLOVE = '#34404d', GLOVE_HI = '#4a5766', GLOVE_LINE = '#1a222b';
const PointHand: React.FC<{x: number; y: number; rot?: number; press?: number; flip?: boolean}> = ({x, y, rot = -34, press = 0, flip = false}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${flip ? -1 : 1} 1) translate(0 ${press * 6})`}>
    <rect x={-50} y={214} width={150} height={420} rx={20} fill={AMBER} />
    <rect x={-50} y={300} width={150} height={20} fill="#f4f1e6" opacity={0.9} />
    <rect x={-40} y={190} width={130} height={36} rx={10} fill="#222b35" />
    {/* palm and back of the hand */}
    <rect x={-30} y={84} width={114} height={122} rx={34} fill={GLOVE} stroke={GLOVE_LINE} strokeWidth={3} />
    {/* thumb folded along the side */}
    <rect x={-42} y={112} width={30} height={74} rx={15} fill={GLOVE_HI} stroke={GLOVE_LINE} strokeWidth={3} transform="rotate(-14 -27 150)" />
    {/* three curled fingers, knuckles up */}
    {[0, 1, 2].map((i) => (
      <rect key={i} x={14 + i * 24} y={88 + i * 6} width={25} height={56 - i * 4} rx={12} fill={GLOVE_HI} stroke={GLOVE_LINE} strokeWidth={3} />
    ))}
    {/* the index finger, straight, in two joints */}
    <rect x={-14} y={0} width={28} height={128} rx={14} fill={GLOVE_HI} stroke={GLOVE_LINE} strokeWidth={3} />
    <line x1={-10} y1={46} x2={10} y2={46} stroke={GLOVE_LINE} strokeWidth={2} opacity={0.6} />
    <line x1={-10} y1={84} x2={10} y2={84} stroke={GLOVE_LINE} strokeWidth={2} opacity={0.6} />
    <ellipse cx={-3} cy={14} rx={6} ry={9} fill="#fff" opacity={0.12} />
  </g>
);

const S12: React.FC<Ctx> = ({f, film, from, end}) => {
  const rv = at(film, 'l5', 'review');
  const rs = at(film, 'l5', 'results');
  const an = at(film, 'l5', 'and');
  const rack = E((f - from) / Math.max(1, rv - from));
  const touches = [rv, rs, an];
  const cur = touches.filter((t) => f >= t - sec(0.15)).length - 1;
  const RX0 = 440, RW = 540, RY0 = 474, RH = 74;
  const rowY = (i: number) => RY0 + REP[i] * RH + (RH - 12) / 2;
  const tx = 862;
  const ty = cur < 0 ? rowY(0) : rowY(cur);
  const inK = E(pr(f, rv - sec(0.35), 0.3));
  const hx = lerp(760, tx, inK);
  const hy = lerp(1300, ty, inK);
  // a small press on each touch
  const press = touches.reduce((m, t) => Math.max(m, f >= t - sec(0.05) && f < t + sec(0.2) ? Math.sin(clamp01((f - t + sec(0.05)) / sec(0.25)) * Math.PI) : 0), 0);
  const sway = Math.sin((f / FPS) * 1.3) * 4;
  return (
    <g>
      <rect x={0} y={960} width={W} height={960} fill="#1d2731" />
      {/* the mechanic, close: shoulder and head from the left */}
      <g transform={`translate(0 ${sway})`}>
        <path d="M -40 1920 L -40 760 Q 40 640 200 650 Q 300 660 330 760 L 380 1920 Z" fill={AMBER} />
        <rect x={-40} y={830} width={360} height={22} fill="#f4f1e6" opacity={0.9} />
        <ellipse cx={150} cy={520} rx={96} ry={112} fill="#b98a6c" />
        <path d="M 52 506 Q 60 400 160 400 Q 250 404 252 500 Z" fill="#1f3550" />
        <path d="M 250 500 L 320 512 L 250 522 Z" fill="#1f3550" />
        <path d="M 236 540 Q 258 552 246 572" fill="none" stroke="#8a5d45" strokeWidth={6} />
        <ellipse cx={212} cy={516} rx={8} ry={9} fill="#2b1f1a" />
        <path d="M 196 494 L 228 492" stroke="#2b1f1a" strokeWidth={6} strokeLinecap="round" />
      </g>
      {/* the part on the bench in the foreground */}
      <g style={{filter: `blur(${(lerp(0, 5, rack)).toFixed(2)}px)`}}>
        <Part x={880} y={1044} r={-4} />
      </g>
      <g style={{filter: `blur(${(lerp(5, 0, rack)).toFixed(2)}px)`}}>
        <rect x={RX0 - 20} y={RY0 - 34} width={RW + 40} height={574} rx={30} fill="#05080c" stroke="#3a4a5c" strokeWidth={5} />
        <rect x={RX0 - 6} y={RY0 - 20} width={RW + 12} height={546} rx={16} fill="#0c141c" />
        <LogRows f={f} scanY={-100} lit={1} x0={RX0} w={RW} y0={RY0} rowH={RH} size={48} rows={7} checks={touches.map((t) => E(pr(f, t, 0.25)))} />
      </g>
      {inK > 0.001 && <PointHand x={hx} y={hy} press={press} rot={14} flip />}
    </g>
  );
};

const FlaggedScreen: React.FC<{f: number; oy?: number}> = ({f, oy = 0}) => (
  <g transform={`translate(0 ${oy})`}>
    <rect x={SX} y={SY} width={SW} height={SH} rx={22} fill="#0c141c" />
    <text x={SX + 36} y={SY + 66} fontFamily={MONO} fontWeight={700} fontSize={48} fill={TEAL}>MAINTENANCE LOG</text>
    <LogRows f={f} scanY={-100} lit={1} x0={SX + 30} w={SW - 60} y0={SY + 92} rowH={62} size={48} rows={7} checks={[1, 1, 1]} />
  </g>
);

const Hand: React.FC<{x: number; y: number}> = ({x, y}) => (
  <g transform={`translate(${x} ${y})`}>
    <g transform="rotate(14)">
      <rect x={-56} y={-560} width={112} height={400} rx={30} fill={AMBER} />
      <rect x={-56} y={-300} width={112} height={18} fill="#f4f1e6" opacity={0.9} />
      <rect x={-58} y={-186} width={116} height={30} rx={8} fill="#222b35" />
    </g>
    {/* the stamp */}
    <rect x={-16} y={-74} width={32} height={54} fill="#7a5230" />
    <rect x={-90} y={-24} width={180} height={40} rx={8} fill="#5a3b22" />
    <rect x={-94} y={14} width={188} height={14} rx={4} fill={RED} />
    {/* the fist around the knob: back of the hand, four curled fingers, thumb */}
    <rect x={-62} y={-166} width={124} height={86} rx={32} fill={GLOVE} stroke={GLOVE_LINE} strokeWidth={3} />
    {[0, 1, 2, 3].map((i) => (
      <rect key={i} x={-56 + i * 28} y={-116} width={28} height={50} rx={13} fill={GLOVE_HI} stroke={GLOVE_LINE} strokeWidth={3} />
    ))}
    <rect x={-80} y={-150} width={32} height={64} rx={16} fill={GLOVE_HI} stroke={GLOVE_LINE} strokeWidth={3} transform="rotate(-18 -64 -118)" />
  </g>
);

const S13: React.FC<Ctx> = ({f, film, from, end}) => {
  const fin = at(film, 'l5', 'final');
  const air = at(film, 'l5', 'airline');
  const loopA = end - sec(0.6);
  const down = f < fin ? E(pr(f, fin - sec(0.3), 0.3)) : 1 - E(pr(f, fin + sec(0.15), 0.45));
  const hx = lerp(980, 560, f < fin ? down : 1) + (f >= fin ? E(pr(f, fin + sec(0.15), 0.45)) * 500 : 0);
  const hy = lerp(120, 790, down);
  const stamped = f >= fin;
  const sk = stamped ? EASE.decel(clamp01((f - fin) / sec(0.12))) : 0;
  const out = 1 - E(pr(f, loopA - sec(0.2), 0.2));
  const sc = E(pr(f, loopA, 0.6));
  const scroll = -SH * sc;
  return (
    <g>
      <Tablet>
        <FlaggedScreen f={f} oy={scroll} />
        <ChatScreen u={0} fill={0} pop={0} oy={SH + scroll} />
        {stamped && (
          <g opacity={out} transform={`translate(${540} ${810 + scroll}) rotate(-8) scale(${lerp(1.25, 1, sk)})`}>
            <rect x={-300} y={-66} width={600} height={132} rx={16} fill="#f5efe4" opacity={0.92} />
            <rect x={-300} y={-66} width={600} height={132} rx={16} fill="none" stroke={RED} strokeWidth={10} />
            <text x={0} y={22} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={62} fill={RED}>DECIDED BY STAFF</text>
          </g>
        )}
      </Tablet>
      <g opacity={out}>
        <Label x={540} y={1000} text="THE AIRLINE'S REVIEW" a={E(pr(f, air, 0.3))} />
        <Label x={540} y={1076} text="DECEMBER 29TH" a={E(pr(f, air + sec(0.08), 0.3))} fill={AMBER} />
      </g>
      {down > 0.01 && f < fin + sec(0.7) && <Hand x={hx} y={hy} />}
    </g>
  );
};

const V3Air: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const c: Ctx = {f: frame, film, from: shot.from, end: shot.from + shot.dur};
  let body: React.ReactNode = null;
  if (id === 's1') body = <S1 {...c} />;
  else if (id === 's2') body = <S2 {...c} />;
  else if (id === 's3') body = <S3 {...c} />;
  else if (id === 's4') body = <S4 {...c} />;
  else if (id === 's5') body = <S5 {...c} />;
  else if (id === 's6') body = <S6 {...c} />;
  else if (id === 's7') body = <S7 {...c} />;
  else if (id === 's8') body = <S8 {...c} />;
  else if (id === 's9') body = <S9 {...c} />;
  else if (id === 's10') body = <S10 {...c} />;
  else if (id === 's11') body = <S11 {...c} />;
  else if (id === 's11b') body = <S11b {...c} />;
  else if (id === 's12') body = <S12 {...c} />;
  else if (id === 's13') body = <S13 {...c} />;
  const warm = id === 's10' || id === 's12' ? '#3a3226' : '#2a4058';
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Back f={frame} tint={warm} />
      {body}
      <Dust f={frame} n={id === 's13' || id === 's1' ? 14 : 22} />
    </svg>
  );
};
export default V3Air;
