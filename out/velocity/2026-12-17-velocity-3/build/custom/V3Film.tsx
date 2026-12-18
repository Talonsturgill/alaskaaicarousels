import React from 'react';
import {FPS, H, W, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';

// 2026-12-17-velocity-3: the state IT office's FY2028 budget, drawn as a ledger.
// Every figure is from the OMB change record detail (claims C06, C13) and the OMB calendar (C02, C04, C05).

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const NAVY = '#0d1726';
const INK = '#14202f';
const PAPER = '#f3ead8';
const GOLD = '#e8b33a';
const TEAL = '#3cc3b4';
const CORAL = '#ef7b62';
const RED = '#c8372d';
const MUTED = '#8c9bb0';
const SANS = 'Inter, "DejaVu Sans", sans-serif';
const MONOF = '"JetBrains Mono", "DejaVu Sans Mono", monospace';

const c01 = (x: number) => Math.max(0, Math.min(1, x));
const outCubic = (x: number) => 1 - Math.pow(1 - c01(x), 3);
const inOut = (x: number) => {
  const k = c01(x);
  return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
};
const outBack = (x: number) => {
  const k = c01(x);
  const s = 1.70158;
  return 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2);
};
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

// ------------------------------------------------------------------ the ledger stream behind every scene
// Abstract ledger rows drift upward; the offset completes whole periods over the film so the last frame
// matches frame 0 (the loop).
const Stream: React.FC<{frame: number; total: number; dim?: number}> = ({frame, total, dim = 1}) => {
  const P = 240;
  const off = ((frame / Math.max(1, total)) * 7 * P) % P;
  const rows: React.ReactNode[] = [];
  for (let r = -1; r < Math.ceil(H / 60) + 2; r++) {
    const y = r * 60 - off + (r % 4) * 0; // rows every 60 px, pattern period 240 px (4 rows)
    const k = ((r % 4) + 4) % 4;
    const segs = [
      [60, 300, 120, 220],
      [60, 180, 380, 160],
      [60, 420, 150, 240],
      [60, 240, 260, 300],
    ][k];
    rows.push(
      <g key={r} opacity={0.55 * dim}>
        <rect x={segs[0]} y={y} width={segs[1]} height={10} rx={5} fill="#213450" />
        <rect x={segs[0] + segs[1] + 40} y={y} width={segs[2]} height={10} rx={5} fill="#1b2c45" />
        <rect x={W - 60 - segs[3]} y={y} width={segs[3]} height={10} rx={5} fill="#213450" />
      </g>,
    );
  }
  return <g>{rows}</g>;
};

// ------------------------------------------------------------------ helpers
const Txt: React.FC<{x: number; y: number; s: number; c?: string; w?: number; f?: string; a?: 'start' | 'middle' | 'end'; o?: number; ls?: number; children: React.ReactNode}> = ({
  x, y, s, c = PAPER, w = 700, f = SANS, a = 'start', o = 1, ls = 0, children,
}) => (
  <text x={x} y={y} fontSize={s} fill={c} fontWeight={w} fontFamily={f} textAnchor={a} opacity={o} letterSpacing={ls}>
    {children}
  </text>
);

// ------------------------------------------------------------------ the chart (s1 and s10, also frame 0 and the last frame)
const BAR_X = 120;
const BAR_MAX = 840;
const PARTS = [
  {name: 'SERVERS AND LICENSES', v: 45958.1},
  {name: 'CHIEF INFO OFFICER', v: 10823.5},
  {name: 'STRATEGIC SUPPORT', v: 6130.6},
  {name: 'HELPDESK', v: 5837.8},
];
const ROW0 = 548;
const ROWH = 112;

const Chart: React.FC<{f: number; flare: number; figure: number; tag: number; pulse: number; total: number; frame: number}> = ({
  f, flare, figure, tag, pulse, total, frame,
}) => {
  const ants = -((frame / Math.max(1, total)) * 40 * 24); // whole dash periods over the film (24 px pattern)
  const aiY = ROW0 + 4 * ROWH;
  const shineX = BAR_X - 200 + flare * (BAR_MAX + 400);
  return (
    <g>
      <Txt x={BAR_X} y={352} s={60} w={800}>STATE IT OFFICE, FY2028</Txt>
      {PARTS.map((p, i) => {
        const y = ROW0 + i * ROWH;
        const w = (p.v / PARTS[0].v) * BAR_MAX;
        const lit = i === 0;
        return (
          <g key={p.name}>
            <Txt x={BAR_X} y={y} s={48} w={700} c={lit ? PAPER : '#c9d3e0'}>{p.name}</Txt>
            <rect x={BAR_X} y={y + 16} width={w} height={44} rx={6} fill={lit ? GOLD : '#5a6e8a'} />
            {lit && flare > 0 && flare < 1 ? (
              <rect x={Math.max(BAR_X, shineX)} y={y + 16} width={Math.max(0, Math.min(140, BAR_X + w - shineX))} height={44} rx={6} fill="#fff6d8" opacity={0.75} />
            ) : null}
          </g>
        );
      })}
      <g>
        <Txt x={BAR_X} y={aiY} s={48} w={700} c={CORAL} o={0.9 + 0.1 * pulse}>AI OR AUTOMATION</Txt>
        <rect
          x={BAR_X} y={aiY + 16} width={BAR_MAX} height={44} rx={6} fill={CORAL} fillOpacity={0.18 * pulse}
          stroke={CORAL} strokeWidth={4 + 3 * pulse} strokeDasharray="14 10" strokeDashoffset={ants}
        />
      </g>
      {figure > 0 ? (
        <g opacity={figure} transform={`translate(0 ${(1 - figure) * 16})`}>
          <Txt x={BAR_X} y={450} s={64} w={800} c={GOLD} f={MONOF}>$45,958.1</Txt>
          <Txt x={BAR_X + 400} y={450} s={48} w={700} c={GOLD}>THOUSAND</Txt>
        </g>
      ) : null}
      {tag > 0 ? (
        <g opacity={tag} transform={`translate(0 ${(1 - tag) * 16})`}>
          <Txt x={BAR_X} y={450} s={52} w={800} c={CORAL}>AMENDED BUDGET DUE FEB 17</Txt>
        </g>
      ) : null}
    </g>
  );
};

// ------------------------------------------------------------------ the film
const V3Film: React.FC<Props> = ({film, shot, frame}) => {
  const anyFilm = film as unknown as {plan?: {length_s?: number}};
  const total = Math.round(((anyFilm.plan && anyFilm.plan.length_s) || 31.5) * FPS);
  const at = (line: string, word: string, off = 0, occurrence?: number) =>
    resolveAt(occurrence ? {line, word, occurrence, offset_s: off} : {line, word, offset_s: off}, film.timing);
  const prog = (start: number, durS: number) => c01((frame - start) / (durS * FPS));
  const id = shot.shot_id;
  const local = frame - shot.from;
  const lk = c01(local / Math.max(1, shot.dur));

  let body: React.ReactNode = null;
  let camScale = 1;
  let camX = W / 2;
  let camY = 800;
  let tgtX = -1;
  let tgtY = -1;

  if (id === 's1' || id === 's10') {
    // s1: the servers bar flares on "million", the figure lands on "dollars".
    // s10: payoff hold, the date tag lands on "governor's", the empty AI row pulses on "amended".
    let flare = 0;
    let figure = 0;
    let tag = 0;
    let pulse = 0;
    if (id === 's1') {
      const m = at('l1', 'million');
      flare = c01((frame - (m - 0.35 * FPS)) / (0.5 * FPS));
      figure = outCubic(prog(at('l1', 'dollars'), 0.3));
      camScale = lerp(1.0, 1.0, lk);
    } else {
      tag = outCubic(prog(at('l5', 'amended', -0.65), 0.3));
      const a = at('l5', 'amended');
      const d = (frame - a) / FPS;
      pulse = d < 0 ? 0 : Math.max(0, Math.sin(Math.min(d, 2.2) * Math.PI / 1.1)) * Math.exp(-0.25 * d) * 1.0;
    }
    body = <Chart f={frame} flare={flare} figure={figure} tag={tag} pulse={pulse} total={total} frame={frame} />;
  } else if (id === 's2') {
    // the OMB page; the highlighter sweeps the Totals row on "servers"
    const hs = at('l1', 'servers');
    const hl = outCubic(c01((frame - (hs - 0.3 * FPS)) / (0.35 * FPS)));
    const chip = outBack(prog(at('l1', 'licenses'), 0.3));
    const stamp = prog(at('l1', 'budget'), 0.22);
    const stS = stamp > 0 ? lerp(1.7, 1, outCubic(stamp)) : 0;
    camScale = lerp(1.0, 1.07, inOut(lk));
    camX = 540;
    camY = 860;
    body = (
      <g>
        <g transform="rotate(-2 540 760)">
          <rect x={70} y={330} width={940} height={800} rx={10} fill={PAPER} />
          <rect x={70} y={330} width={940} height={800} rx={10} fill="none" stroke="#d8ccb2" strokeWidth={3} />
          <Txt x={120} y={410} s={34} w={500} c="#5b5446" f={MONOF}>Change Record Detail</Txt>
          <line x1={120} y1={436} x2={960} y2={436} stroke="#c9bb9c" strokeWidth={3} />
          <Txt x={120} y={512} s={44} w={600} c={INK} f={MONOF}>Component: Licensing,</Txt>
          <Txt x={120} y={572} s={44} w={600} c={INK} f={MONOF}>Infrastructure &amp; Servers (3414)</Txt>
          <Txt x={120} y={652} s={44} w={600} c={INK} f={MONOF}>RDU: Office of Information</Txt>
          <Txt x={120} y={712} s={44} w={600} c={INK} f={MONOF}>Technology (653)</Txt>
          <line x1={120} y1={800} x2={960} y2={800} stroke="#c9bb9c" strokeWidth={3} />
          <rect x={110} y={842} width={860 * hl} height={80} fill="#ffd84a" opacity={0.75} />
          <Txt x={120} y={900} s={56} w={800} c={INK} f={MONOF}>Totals</Txt>
          <Txt x={960} y={900} s={56} w={800} c={INK} f={MONOF} a="end">45,958.1</Txt>
          <line x1={120} y1={980} x2={700} y2={980} stroke="#d6c9ab" strokeWidth={10} strokeLinecap="round" />
          <line x1={120} y1={1030} x2={520} y2={1030} stroke="#d6c9ab" strokeWidth={10} strokeLinecap="round" />
          <line x1={120} y1={1080} x2={820} y2={1080} stroke="#d6c9ab" strokeWidth={10} strokeLinecap="round" />
        </g>
        {chip > 0 ? (
          <g transform={`translate(110 ${306 + (1 - chip) * 20})`} opacity={c01(chip)}>
            <rect x={0} y={-56} width={590} height={76} rx={10} fill={NAVY} stroke={GOLD} strokeWidth={3} />
            <Txt x={24} y={2} s={48} w={800} c={GOLD}>FIGURES IN THOUSANDS</Txt>
          </g>
        ) : null}
        {stamp > 0 ? (
          <g transform={`translate(700 1010) rotate(-8) scale(${stS})`} opacity={c01(stamp * 3)}>
            <rect x={-220} y={-80} width={440} height={150} rx={8} fill={PAPER} fillOpacity={0.5} stroke={RED} strokeWidth={6} />
            <Txt x={0} y={-18} s={48} w={800} c={RED} a="middle">RELEASED</Txt>
            <Txt x={0} y={46} s={48} w={800} c={RED} a="middle">DECEMBER 15TH</Txt>
          </g>
        ) : null}
      </g>
    );
  } else if (id === 's3') {
    // extreme close on the tip of the servers bar: the new money is a sliver; it glows on "dollar"
    const d = at('l2', 'dollar');
    const g = c01((frame - (d - 0.2 * FPS)) / (0.25 * FPS));
    const ring = c01((frame - d) / (0.6 * FPS));
    const tipX = 880 - 30 * inOut(lk);
    const sw = 36;
    body = (
      <g>
        <rect x={-40} y={600} width={tipX - sw + 40} height={170} rx={0} fill={GOLD} />
        <rect x={tipX - sw} y={600} width={sw} height={170} fill={g > 0 ? TEAL : '#c99a2e'} />
        {g > 0 ? <rect x={tipX - sw - 10} y={590} width={sw + 20} height={190} fill={TEAL} opacity={0.35 * g} /> : null}
        {ring > 0 && ring < 1 ? (
          <circle cx={tipX - sw / 2} cy={685} r={40 + 160 * outCubic(ring)} fill="none" stroke={TEAL} strokeWidth={6} opacity={1 - ring} />
        ) : null}
        <g opacity={g}>
          <line x1={tipX - sw / 2} y1={585} x2={tipX - sw / 2} y2={500} stroke={TEAL} strokeWidth={4} />
          <Txt x={tipX - sw / 2} y={480} s={56} w={800} c={TEAL} a="middle">NEW</Txt>
        </g>
        <Txt x={120} y={900} s={48} w={700} c={GOLD}>SERVERS AND LICENSES</Txt>
      </g>
    );
  } else if (id === 's4') {
    // the sliver lifts and splits: salary block on "salaries", AlaskaCare block on "health"
    const sa = at('l2', 'salaries');
    const he = at('l2', 'health');
    const rise = inOut(c01(local / (0.9 * FPS)));
    const k1 = outBack(c01((frame - (sa - 0.3 * FPS)) / (0.35 * FPS)));
    const k2 = outBack(c01((frame - (he - 0.3 * FPS)) / (0.35 * FPS)));
    const base = 1060;
    const sH = 520 * Math.max(0, k1);
    const cH = (520 * 31.0 / 260.1) * Math.max(0, k2);
    const sliverY = lerp(1100, 900, rise);
    body = (
      <g>
        <Txt x={120} y={350} s={48} w={700} c={MUTED}>IN THOUSANDS</Txt>
        <line x1={120} y1={base} x2={960} y2={base} stroke="#33445e" strokeWidth={4} />
        {k1 <= 0.02 ? <rect x={322} y={sliverY - 160} width={36} height={160} fill={TEAL} /> : null}
        {k1 > 0.02 ? (
          <g>
            <rect x={200} y={base - sH} width={280} height={sH} rx={6} fill={TEAL} />
            <g opacity={c01(k1)}>
              <Txt x={200} y={base - sH - 84} s={48} w={700} c={TEAL}>SALARY</Txt>
              <Txt x={200} y={base - sH - 24} s={56} w={800} c={PAPER} f={MONOF}>$260.1</Txt>
            </g>
          </g>
        ) : null}
        {k2 > 0.02 ? (
          <g>
            <rect x={600} y={base - cH} width={280} height={cH} rx={6} fill={CORAL} />
            <g opacity={c01(k2)}>
              <Txt x={600} y={base - cH - 84} s={48} w={700} c={CORAL}>ALASKACARE</Txt>
              <Txt x={600} y={base - cH - 24} s={56} w={800} c={PAPER} f={MONOF}>$31.0</Txt>
            </g>
          </g>
        ) : null}
      </g>
    );
  } else if (id === 's5') {
    // overhead: four change record cards drop onto the desk, the fourth on "four"
    const lands = [at('l3', 'across', 0.25), at('l3', 'IT'), at('l3', 'four', -0.45), at('l3', 'four')];
    const names = ['SERVERS', 'CIO OFFICE', 'STRATEGY', 'HELPDESK'];
    const pos = [[90, 420], [560, 420], [90, 760], [560, 760]];
    const rots = [-3, 2, 1.5, -2];
    body = (
      <g>
        <Txt x={120} y={350} s={52} w={800} c={PAPER}>FY2028 CHANGE RECORDS</Txt>
        {lands.map((L, i) => {
          const k = c01((frame - (L - 0.3 * FPS)) / (0.3 * FPS));
          if (k <= 0) return null;
          const e = outCubic(k);
          const [x, y] = pos[i];
          const sc = lerp(1.35, 1, e);
          return (
            <g key={i} transform={`translate(${x + 215} ${y + 150}) rotate(${rots[i] * e + (1 - e) * 12}) scale(${sc})`} opacity={c01(k * 2)}>
              <rect x={-205} y={-140} width={430} height={300} rx={10} fill="#000" opacity={0.35 * e} transform="translate(10 14)" />
              <rect x={-215} y={-150} width={430} height={300} rx={10} fill={PAPER} />
              <Txt x={-185} y={-86} s={48} w={800} c={INK}>{names[i]}</Txt>
              <line x1={-185} y1={-62} x2={185} y2={-62} stroke="#c9bb9c" strokeWidth={3} />
              <Txt x={-185} y={-6} s={30} w={600} c="#3d4656" f={MONOF}>Salary Adjustments</Txt>
              <Txt x={-185} y={46} s={30} w={600} c="#3d4656" f={MONOF}>Alaska Care Adj.</Txt>
              <line x1={-185} y1={96} x2={120} y2={96} stroke="#ded3bb" strokeWidth={9} strokeLinecap="round" />
            </g>
          );
        })}
      </g>
    );
  } else if (id === 's6') {
    // the search: a magnifier runs down every change row, then a NONE stamp hits the empty AI row on "AI"
    const nm = at('l3', 'names');
    const ai = at('l3', 'AI');
    const rows = ['SERVERS', 'CIO OFFICE', 'STRATEGY', 'HELPDESK'];
    const R0 = 400;
    const RH = 70;
    const nRows = 8;
    const runK = inOut(c01((frame - shot.from) / Math.max(1, nm - shot.from)));
    const magY = lerp(R0 + 10, R0 + nRows * RH + 40, runK);
    const magX = lerp(760, 820, runK);
    const st = c01((frame - (ai - 0.12 * FPS)) / (0.12 * FPS));
    const stS = lerp(1.8, 1, outCubic(st));
    const emptyY = R0 + nRows * RH + 20;
    const ants = -((frame / Math.max(1, total)) * 40 * 24);
    const items: React.ReactNode[] = [];
    for (let r = 0; r < nRows; r++) {
      const y = R0 + r * RH;
      const passed = magY > y + 40;
      items.push(
        <g key={r}>
          <Txt x={170} y={y + 46} s={30} w={800} c={INK} f={MONOF}>{rows[Math.floor(r / 2)]}</Txt>
          <Txt x={470} y={y + 46} s={30} w={500} c="#3d4656" f={MONOF}>{r % 2 === 0 ? 'Salary Adjustments' : 'Alaska Care Adj.'}</Txt>
          <line x1={160} y1={y + RH} x2={920} y2={y + RH} stroke="#dccfb3" strokeWidth={2} />
          {passed ? <circle cx={890} cy={y + 36} r={9} fill="#7f8a99" /> : null}
        </g>,
      );
    }
    body = (
      <g>
        <rect x={140} y={340} width={800} height={nRows * RH + 160} rx={10} fill={PAPER} />
        <Txt x={170} y={388} s={30} w={700} c="#5b5446" f={MONOF}>FY2028 changes, four parts</Txt>
        {items}
        <rect x={160} y={emptyY} width={760} height={90} rx={8} fill="none" stroke={CORAL} strokeWidth={4} strokeDasharray="14 10" strokeDashoffset={ants} />
        <Txt x={190} y={emptyY + 60} s={48} w={800} c={CORAL} o={0.85}>AI OR AUTOMATION</Txt>
        {st > 0 ? (
          <g transform={`translate(800 ${emptyY + 45}) rotate(-10) scale(${stS * 0.85})`} opacity={c01(st * 2)}>
            <rect x={-130} y={-50} width={260} height={100} rx={8} fill={PAPER} fillOpacity={0.6} stroke={RED} strokeWidth={7} />
            <Txt x={0} y={20} s={60} w={900} c={RED} a="middle">NONE</Txt>
          </g>
        ) : null}
        <g transform={`translate(${magX} ${magY})`} opacity={1 - c01((frame - ai) / (0.25 * FPS))}>
          <circle cx={0} cy={0} r={78} fill="#ffffff" fillOpacity={0.18} stroke={NAVY} strokeWidth={10} />
          <line x1={56} y1={56} x2={130} y2={130} stroke={NAVY} strokeWidth={20} strokeLinecap="round" />
        </g>
      </g>
    );
  } else if (id === 's7') {
    // the budget's own cover: a red pen circles PROPOSED, closing on "final"
    const fi = at('l4', 'final');
    const pen = inOut(c01((frame - (fi - 0.55 * FPS)) / (0.55 * FPS)));
    const blur = Math.max(0, 4 * (1 - c01(local / (0.3 * FPS))));
    const C = 1510;
    body = (
      <g>
        <g style={{filter: `blur(${blur}px)`}}>
          <rect x={40} y={340} width={1000} height={760} rx={10} fill={PAPER} />
          <Txt x={110} y={460} s={38} w={500} c="#5b5446" f={MONOF}>Department of Administration</Txt>
          <Txt x={110} y={590} s={80} w={800} c={INK} f={'"DejaVu Serif", serif'}>FY2028</Txt>
          <Txt x={110} y={700} s={80} w={800} c={INK} f={'"DejaVu Serif", serif'}>GOVERNOR'S</Txt>
          <Txt x={140} y={858} s={92} w={800} c={INK} f={'"DejaVu Serif", serif'}>PROPOSED</Txt>
          <Txt x={110} y={1010} s={80} w={800} c={INK} f={'"DejaVu Serif", serif'}>BUDGET</Txt>
        </g>
        <ellipse cx={430} cy={826} rx={350} ry={88} fill="none" stroke={RED} strokeWidth={9} strokeLinecap="round"
          strokeDasharray={C} strokeDashoffset={C * (1 - pen)} transform="rotate(-3 430 826)" />
        {pen > 0 && pen < 1 ? (
          <g transform={`translate(${430 + 350 * Math.cos(-Math.PI / 2 + pen * 2 * Math.PI)} ${826 + 88 * Math.sin(-Math.PI / 2 + pen * 2 * Math.PI)}) rotate(35)`}>
            <rect x={-12} y={-150} width={24} height={140} rx={6} fill="#2a2f3a" />
            <polygon points="-12,-10 12,-10 0,14" fill={RED} />
          </g>
        ) : null}
      </g>
    );
  } else if (id === 's8' || id === 's9') {
    // the calendar: the budget folder walks from December 15th to January 19th (s8), then hops to February 17th (s9)
    const LY = 860;
    const tiles = [
      {m: 'DEC', d: '15', x: 180, note: 'RELEASED'},
      {m: 'JAN', d: '19', x: 540, note: 'SESSION OPENS'},
      {m: 'FEB', d: '17', x: 900, note: 'DAY 30 OF SESSION'},
    ];
    const ni = at('l4', 'nineteenth');
    const se = at('l4', 'session');
    const sv = at('l5', 'seventeenth');
    const th = at('l5', 'thirtieth');
    let mx = 180;
    let my = 0;
    if (id === 's8') {
      const start = at('l4', 'lawmakers');
      const k = c01((frame - start) / Math.max(1, ni - start));
      mx = lerp(180, 540, inOut(k));
      my = -Math.abs(Math.sin(k * Math.PI * 3)) * 60 * (1 - k * 0.3);
    } else {
      const k = c01((frame - (sv - 0.6 * FPS)) / (0.6 * FPS));
      mx = lerp(540, 900, inOut(k));
      my = -Math.sin(k * Math.PI) * 100;
    }
    const opensOn = id === 's9' ? 1 : outBack(prog(se, 0.3));
    const febLit = id === 's9' ? c01((frame - sv) / (0.2 * FPS)) : 0;
    const dayOn = id === 's9' ? outBack(prog(th, 0.3)) : 0;
    const landBounce = id === 's8' ? c01((frame - ni) / (0.25 * FPS)) : c01((frame - sv) / (0.25 * FPS));
    const squash = landBounce > 0 && landBounce < 1 ? 1 - 0.12 * Math.sin(landBounce * Math.PI) : 1;
    if (id === 's9') {
      camScale = lerp(1.15, 1.25, inOut(lk));
      camX = 720;
      camY = 760;
      tgtX = 540;
      tgtY = 770;
    } else {
      camScale = 1;
    }
    body = (
      <g>
        <line x1={40} y1={LY} x2={1040} y2={LY} stroke="#3a4d6b" strokeWidth={6} />
        {tiles.map((t, i) => {
          const lit = i === 0 ? 0.75 : i === 1 ? (id === 's9' || frame >= ni ? 1 : 0.75) : 0.45 + 0.55 * febLit;
          const border = i === 2 ? febLit : i === 1 && frame >= ni ? 1 : 0;
          return (
            <g key={t.m} opacity={id === 's9' && i === 0 ? 0 : lit}>
              <rect x={t.x - 130} y={LY - 330} width={260} height={280} rx={14} fill={PAPER} stroke={GOLD} strokeWidth={border * 8} />
              <rect x={t.x - 130} y={LY - 330} width={260} height={74} rx={14} fill={RED} />
              <rect x={t.x - 130} y={LY - 280} width={260} height={24} fill={RED} />
              <Txt x={t.x} y={LY - 274} s={50} w={800} c={PAPER} a="middle">{t.m}</Txt>
              <Txt x={t.x} y={LY - 110} s={130} w={800} c={INK} a="middle">{t.d}</Txt>
              <circle cx={t.x} cy={LY} r={14} fill={i === 0 ? '#7f8a99' : GOLD} />
            </g>
          );
        })}
        {id === 's8' ? <Txt x={180} y={LY + 90} s={48} w={700} c={MUTED} a="middle">RELEASED</Txt> : null}
        {opensOn > 0 ? (
          <g opacity={c01(opensOn)} transform={`translate(0 ${(1 - c01(opensOn)) * 14})`}>
            <Txt x={540} y={LY + 90} s={48} w={800} c={PAPER} a="middle">SESSION OPENS</Txt>
          </g>
        ) : null}
        {dayOn > 0 ? (
          <g opacity={c01(dayOn)} transform={`translate(0 ${(1 - c01(dayOn)) * 14})`}>
            <Txt x={760} y={LY + 160} s={48} w={800} c={GOLD} a="middle">DAY 30 OF SESSION</Txt>
          </g>
        ) : null}
        <g transform={`translate(${mx} ${LY - 380 + my}) scale(${1 / squash} ${squash})`}>
          <rect x={-55} y={-120} width={110} height={120} rx={10} fill={GOLD} stroke="#8a6512" strokeWidth={4} />
          <rect x={-55} y={-134} width={50} height={22} rx={6} fill={GOLD} stroke="#8a6512" strokeWidth={4} />
          <Txt x={0} y={-48} s={30} w={800} c={INK} a="middle" f={MONOF}>FY28</Txt>
        </g>
      </g>
    );
  }

  // camera: scale about (camX, camY)
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, background: NAVY, overflow: 'hidden'}}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
        <Stream frame={frame} total={total} dim={id === 's2' || id === 's7' ? 0.6 : 1} />
        <text x={120} y={196} fontSize={48} fill={MUTED} fontWeight={700} fontFamily={SANS} letterSpacing={2}>FROM OMB BUDGET RECORDS</text>
        <text x={540} y={1420} fontSize={40} fill={MUTED} fontWeight={600} fontFamily={SANS} textAnchor="middle">Source: OMB FY2028 change record detail</text>
        <text x={540} y={1476} fontSize={40} fill={MUTED} fontWeight={600} fontFamily={SANS} textAnchor="middle">and OMB budget calendar</text>
        <g transform={camScale === 1 && tgtX < 0 ? undefined : `translate(${tgtX < 0 ? camX : tgtX} ${tgtY < 0 ? camY : tgtY}) scale(${camScale}) translate(${-camX} ${-camY})`}>{body}</g>
      </svg>
    </div>
  );
};

export default V3Film;
