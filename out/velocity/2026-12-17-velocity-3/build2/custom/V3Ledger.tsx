import React from 'react';
import {FPS, H, W} from '../core';
import {V3_WORDS} from './V3Times';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';

// 2026-12-17-velocity-3, cut 2: the state IT office's FY2028 change records, with one metaphor,
// the empty AI OR AUTOMATION row (claim C12). Figures: C06 $45,958,100, C07 $45,667,000,
// C13 $260,100 + $31,000 = $291,100, C03/C19 released December 15th, C05 session opens January 19th.
// Every text sits inside x 140 to 880 and y 260 to 1100 (kit captions use y 1130 to 1234),
// so a square crop of y 180 to 1260 holds every word.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const NAVY = '#0c1524';
const INK = '#16202e';
const PAPER = '#f4ecdb';
const GOLD = '#efb935';
const TEAL = '#35c2b2';
const CORAL = '#f07a5f';
const RED = '#d23a2e';
const MUTED = '#9fb0c6';
const SANS = 'Inter, "DejaVu Sans", sans-serif';
const MONOF = '"DejaVu Sans Mono", monospace';
const X0 = 140;
const X1 = 880;
const CX = 510;

const c01 = (x: number) => Math.max(0, Math.min(1, x));
const outCubic = (x: number) => 1 - Math.pow(1 - c01(x), 3);
const inOut = (x: number) => {
  const k = c01(x);
  return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
};
const outBack = (x: number) => {
  const k = c01(x);
  const s = 1.5;
  return 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2);
};
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

const Txt: React.FC<{x: number; y: number; s: number; c?: string; w?: number; f?: string; a?: 'start' | 'middle' | 'end'; o?: number; children: React.ReactNode}> = ({
  x, y, s, c = PAPER, w = 800, f = SANS, a = 'start', o = 1, children,
}) => (
  <text x={x} y={y} fontSize={s} fill={c} fontWeight={w} fontFamily={f} textAnchor={a} opacity={o}>
    {children}
  </text>
);

// Soft light behind every shot: two large glows that drift on whole periods of the film (loop safe),
// no stripes or rows, so nothing crosses a numeral.
const Glow: React.FC<{frame: number; total: number}> = ({frame, total}) => {
  const p = (2 * Math.PI * frame) / Math.max(1, total);
  const ax = 300 + 220 * Math.sin(p * 2);
  const ay = 560 + 200 * Math.cos(p * 3);
  const bx = 780 - 200 * Math.cos(p * 2);
  const by = 1000 + 180 * Math.sin(p * 3);
  return (
    <g>
      <defs>
        <radialGradient id="g3a">
          <stop offset="0%" stopColor="#1f3a5c" stopOpacity={0.9} />
          <stop offset="100%" stopColor="#1f3a5c" stopOpacity={0} />
        </radialGradient>
        <radialGradient id="g3b">
          <stop offset="0%" stopColor="#3a2a4a" stopOpacity={0.7} />
          <stop offset="100%" stopColor="#3a2a4a" stopOpacity={0} />
        </radialGradient>
      </defs>
      <circle cx={ax} cy={ay} r={620} fill="url(#g3a)" />
      <circle cx={bx} cy={by} r={560} fill="url(#g3b)" />
    </g>
  );
};

// The protagonist: the empty AI OR AUTOMATION row. Dashed outline with marching ants, "$0" inside.
const AiRow: React.FC<{y: number; frame: number; total: number; reach?: number; pulse?: number; zero?: number; label?: boolean; h?: number}> = ({
  y, frame, total, reach = 0, pulse = 0, zero = 1, label = true, h = 110,
}) => {
  const ants = -((frame / Math.max(1, total)) * 60 * 26);
  return (
    <g>
      {label ? <Txt x={X0} y={y - 22} s={48} c={CORAL}>AI OR AUTOMATION</Txt> : null}
      <rect
        x={X0} y={y - reach} width={X1 - X0} height={h + reach} rx={10}
        fill={CORAL} fillOpacity={0.08 + 0.16 * pulse} stroke={CORAL} strokeWidth={5 + 3 * pulse}
        strokeDasharray="16 10" strokeDashoffset={ants}
      />
      {zero > 0 ? <Txt x={X1 - 30} y={y + h / 2 + 22} s={64} c={CORAL} a="end" o={zero}>NONE</Txt> : null}
    </g>
  );
};

const Stamp: React.FC<{x: number; y: number; k: number; text: string; s?: number; rot?: number}> = ({x, y, k, text, s = 96, rot = -6}) => {
  if (k <= 0) return null;
  const sc = lerp(1.8, 1, outBack(k));
  const w = text.length * s * 0.7 + 50;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sc})`} opacity={c01(k * 3)}>
      <rect x={-w / 2} y={-s * 0.82} width={w} height={s * 1.12} rx={10} fill="none" stroke={RED} strokeWidth={8} />
      <Txt x={0} y={0} s={s} c={RED} a="middle">{text}</Txt>
    </g>
  );
};

const V3Ledger: React.FC<Props> = ({film, shot, frame}) => {
  const anyFilm = film as unknown as {plan?: {length_s?: number}};
  const total = Math.round(((anyFilm.plan && anyFilm.plan.length_s) || 31.4) * FPS);
  // Keyed to the room's locked whisper word starts (V3Times.ts), not prep's estimate.
  const at = (line: string, word: string, off = 0) => {
    const want = word.toLowerCase().replace(/[^a-z0-9']/g, '');
    const hit = (V3_WORDS[line] || []).find((x) => x[0] === want);
    if (!hit) throw new Error(`V3Ledger: no word ${word} in ${line}`);
    return Math.round((hit[1] + off) * FPS);
  };
  const prog = (start: number, durS: number) => c01((frame - start) / (durS * FPS));
  const id = shot.shot_id;
  const local = frame - shot.from;
  const lk = c01(local / Math.max(1, shot.dur));

  let body: React.ReactNode = null;
  let dx = 0;
  let dy = 0;
  let sc = 1;

  // ---------------------------------------------------------------- s1 and s11 share the ledger (frame 0 and the loop)
  const ledger = (bar: number, flash: number, numY: number, aiY: number, pulse: number, titleO: number) => (
    <g>
      <g opacity={titleO}>
        <Txt x={X0} y={330} s={64}>ALASKA STATE IT</Txt>
        <Txt x={X0} y={400} s={48} c={MUTED}>SERVERS AND LICENSES</Txt>
      </g>
      <Txt x={X0} y={numY} s={100} c={GOLD} f={MONOF}>$45,958.1</Txt>
      <Txt x={X0} y={numY + 70} s={48} c={GOLD}>THOUSAND DOLLARS</Txt>
      <rect x={X0} y={numY + 110} width={(X1 - X0) * bar} height={56} rx={8} fill={GOLD} />
      {flash > 0 ? <rect x={X0} y={numY + 110} width={(X1 - X0) * bar} height={56} rx={8} fill="#fff7dc" opacity={0.7 * flash} /> : null}
      <AiRow y={aiY} frame={frame} total={total} pulse={pulse} />
    </g>
  );

  if (id === 's1') {
    // Frame 0: the number and the AI row are already there and the gold bar is filling; it fills on "million".
    const m = at('l1', 'million');
    const bar = inOut(c01(frame / Math.max(1, m)));
    const flash = c01(1 - Math.abs(frame - m) / (0.3 * FPS));
    body = ledger(0.04 + 0.96 * bar, flash, 540, 880, 0.3 + 0.3 * Math.sin(frame / 5), 1);
    sc = lerp(1, 1.02, lk);
  } else if (id === 's2') {
    // The OMB change record page: the FY2028 total is highlighted on "servers".
    const hs = at('l1', 'servers', -0.15);
    const hl = outCubic(prog(hs, 0.45));
    const st = prog(shot.from + 0.1 * FPS, 0.3);
    body = (
      <g>
        <rect x={X0 - 10} y={270} width={X1 - X0 + 20} height={820} rx={14} fill={PAPER} />
        <Txt x={X0 + 30} y={350} s={48} c={INK}>CHANGE RECORD</Txt>
        <Txt x={X0 + 30} y={410} s={48} c="#55606e">OIT SERVERS</Txt>
        <rect x={X0 + 30} y={440} width={X1 - X0 - 60} height={4} fill="#c9bfa8" />
        <Txt x={X0 + 30} y={540} s={48} c={INK}>FY2028 GOVERNOR</Txt>
        <rect x={X0 + 20} y={580} width={(X1 - X0 - 40) * hl} height={200} fill="#ffe06a" opacity={0.85} />
        <Txt x={X0 + 30} y={680} s={90} c={INK} f={MONOF}>$45,958.1</Txt>
        <Txt x={X0 + 30} y={750} s={48} c={INK}>THOUSAND DOLLARS</Txt>
        <g opacity={st} transform={`translate(0 ${(1 - st) * 20})`}>
          <Txt x={X0 + 30} y={950} s={48} c={RED}>RELEASED</Txt>
          <Txt x={X0 + 30} y={1010} s={48} c={RED}>DECEMBER 15TH</Txt>
        </g>
      </g>
    );
    dy = lerp(10, -10, lk);
  } else if (id === 's3') {
    // The increase arrives as a teal block; the AI row reaches up for it and gets $0 on "AI".
    const nd = at('l1', 'new');
    const blk = outBack(prog(nd - 0.5 * FPS, 0.5));
    const ai = at('l1', 'AI');
    const reach = 60 * Math.sin(Math.PI * c01((frame - (ai - 1.4 * FPS)) / (1.3 * FPS)));
    const z = prog(ai, 0.25);
    body = (
      <g>
        <Txt x={X0} y={330} s={48} c={MUTED}>NEW MONEY ON THIS LINE</Txt>
        <g transform={`translate(0 ${(1 - blk) * -120})`} opacity={c01(blk * 2)}>
          <rect x={X0} y={380} width={X1 - X0} height={170} rx={12} fill={TEAL} />
          <Txt x={CX} y={492} s={72} c={NAVY} a="middle">NEW DOLLARS</Txt>
        </g>
        <AiRow y={800} frame={frame} total={total} reach={reach} pulse={0.4} zero={0} h={150} />
        <Stamp x={CX} y={915} k={z} text="NONE" s={100} rot={-4} />
      </g>
    );
    sc = lerp(1.0, 1.02, lk);
  } else if (id === 's4') {
    // BUT: the new money lifts off the servers line on "dollar" and heads past the AI row.
    const d = at('l2', 'dollar');
    const lift = inOut(prog(d - 0.2 * FPS, 0.6));
    const shake = Math.sin(frame * 1.7) * 6 * c01(1 - Math.abs(frame - d) / (0.35 * FPS));
    body = (
      <g>
        <rect x={X0} y={300} width={X1 - X0} height={60} rx={8} fill={GOLD} opacity={0.9} />
        <Txt x={X0} y={420} s={48} c={GOLD}>SERVERS LINE</Txt>
        <g transform={`translate(${shake} ${lerp(0, 230, lift)})`}>
          <rect x={X0 + 120} y={460} width={X1 - X0 - 240} height={150} rx={12} fill={TEAL} />
          <Txt x={CX} y={558} s={64} c={NAVY} a="middle">NEW DOLLARS</Txt>
        </g>
        <g opacity={0.85}>
          <rect x={X0} y={940} width={350} height={140} rx={10} fill="none" stroke={TEAL} strokeWidth={4} />
          <Txt x={X0 + 175} y={1028} s={48} c={TEAL} a="middle">PAY</Txt>
          <rect x={X1 - 350} y={940} width={350} height={140} rx={10} fill="none" stroke={CORAL} strokeWidth={4} strokeDasharray="16 10" />
          <Txt x={X1 - 175} y={1028} s={48} c={CORAL} a="middle">AI</Txt>
        </g>
      </g>
    );
    dy = lerp(-12, 12, lk);
  } else if (id === 's5') {
    // The block splits: salary on "salaries", AlaskaCare on "health"; the AI row stays $0.
    const sa = outBack(prog(at('l2', 'salaries', -0.1), 0.4));
    const he = outBack(prog(at('l2', 'health', -0.1), 0.4));
    body = (
      <g>
        <Txt x={X0} y={320} s={48} c={MUTED}>EVERY NEW DOLLAR</Txt>
        <g opacity={c01(sa * 2)} transform={`translate(${(1 - sa) * -60} 0)`}>
          <Txt x={X0} y={410} s={48} c={TEAL}>SALARY</Txt>
          <Txt x={X0} y={510} s={96} c={TEAL} f={MONOF}>$260.1</Txt>
          <Txt x={X0 + 380} y={510} s={48} c={TEAL}>THOUSAND</Txt>
        </g>
        <g opacity={c01(he * 2)} transform={`translate(${(1 - he) * 60} 0)`}>
          <Txt x={X0} y={610} s={48} c={TEAL}>ALASKACARE</Txt>
          <Txt x={X0} y={710} s={96} c={TEAL} f={MONOF}>$31.0</Txt>
          <Txt x={X0 + 380} y={710} s={48} c={TEAL}>THOUSAND</Txt>
        </g>
        <AiRow y={850} frame={frame} total={total} pulse={0.2} h={120} />
      </g>
    );
    sc = lerp(1.02, 1.0, lk);
  } else if (id === 's6') {
    // Overhead: the four parts' FY2028 change records are dealt, the fourth lands on "four".
    const fo = at('l3', 'four');
    const names = ['SERVERS AND LICENSES', 'CHIEF INFO OFFICER', 'STRATEGIC SUPPORT', 'HELPDESK'];
    body = (
      <g>
        <Txt x={X0} y={320} s={48} c={MUTED}>FY2028 CHANGE RECORDS</Txt>
        {names.map((n, i) => {
          const land = fo - (3 - i) * 0.28 * FPS;
          const k = outCubic(prog(land - 0.35 * FPS, 0.35));
          const y = 360 + i * 180;
          return (
            <g key={n} opacity={c01(k * 2)} transform={`translate(${(1 - k) * 700} ${(1 - k) * -40})`}>
              <rect x={X0} y={y} width={X1 - X0} height={160} rx={12} fill={PAPER} />
              <Txt x={X0 + 30} y={y + 66} s={48} c={INK}>{n}</Txt>
              <Txt x={X0 + 30} y={y + 130} s={48} c="#6d7684" w={700}>PAY, HEALTH CARE</Txt>
            </g>
          );
        })}
      </g>
    );
    dy = lerp(14, -6, lk);
  } else if (id === 's7') {
    // The search: change rows scroll through the scan bar; the AI row rises into it empty, NONE on "AI".
    const ai = at('l3', 'AI');
    const start = shot.from;
    const arrive = ai - 0.35 * FPS;
    const k = inOut(c01((frame - start) / Math.max(1, arrive - start)));
    const rows = ['SALARY', 'ALASKACARE', 'SALARY', 'ALASKACARE', 'SALARY', 'ALASKACARE', 'SALARY', 'ALASKACARE'];
    const step = 120;
    const off = lerp(0, (rows.length + 1) * step, k);
    const nk = prog(ai, 0.25);
    body = (
      <g>
        <defs>
          <clipPath id="v3clip">
            <rect x={X0 - 10} y={270} width={X1 - X0 + 20} height={820} />
          </clipPath>
        </defs>
        <rect x={X0 - 10} y={600} width={X1 - X0 + 20} height={150} rx={12} fill="none" stroke={GOLD} strokeWidth={6} />
        <g clipPath="url(#v3clip)">
          {rows.map((r, i) => {
            const y = 700 + i * step - off + step;
            return (
              <g key={i}>
                <Txt x={X0 + 20} y={y} s={48} c={MUTED}>{r}</Txt>
                <Txt x={X1 - 20} y={y} s={48} c={MUTED} a="end">{r === 'SALARY' ? 'PAY' : 'HEALTH'}</Txt>
              </g>
            );
          })}
          <g transform={`translate(0 ${700 + rows.length * step - off + step - 700})`}>
            <rect x={X0} y={625} width={X1 - X0} height={110} rx={10} fill={NAVY} />
            <AiRow y={625} frame={frame} total={total} pulse={0.6} zero={0} label={false} h={110} />
            <Txt x={X0 + 30} y={700} s={48} c={CORAL}>AI OR AUTOMATION</Txt>
          </g>
        </g>
        <Stamp x={CX} y={930} k={nk} text="NONE" s={110} rot={-4} />
      </g>
    );
  } else if (id === 's8') {
    // Every number flies into the governor's proposed budget, landing on "sits".
    const nu = at('l4', 'numbers', -0.95);
    const fl = prog(nu, 1.2);
    const nums = [
      {t: '$45,958.1K', c: GOLD},
      {t: '$260.1K', c: TEAL},
      {t: '$31.0K', c: TEAL},
      {t: 'AI NONE', c: CORAL},
    ];
    body = (
      <g>
        {nums.map((n, i) => {
          const y0 = 370 + i * 120;
          const kk = inOut(c01((fl - (3 - i) * 0.25) / 0.25));
          return (
            <g key={n.t} transform={`translate(0 ${lerp(0, 900 - y0, kk)})`} opacity={1 - c01((kk - 0.6) * 2.5)}>
              <Txt x={X0} y={y0} s={90} c={n.c} f={MONOF}>{n.t}</Txt>
            </g>
          );
        })}
        <rect x={X0} y={830} width={X1 - X0} height={250} rx={14} fill={PAPER} />
        <Txt x={CX} y={920} s={48} c={INK} a="middle">GOVERNOR'S PLAN</Txt>
        <Txt x={CX} y={1010} s={64} c={INK} a="middle">FY2028</Txt>
      </g>
    );
    dy = lerp(-10, 10, lk);
  } else if (id === 's9') {
    // The cover: a red pen circles PROPOSED on "proposed", NOT FINAL lands on "final".
    const pr = at('l4', 'proposed', -0.1);
    const ring = outCubic(prog(pr, 0.5));
    const fi = prog(at('l4', 'final', -0.05), 0.25);
    const L = 1900;
    body = (
      <g>
        <rect x={X0} y={280} width={X1 - X0} height={810} rx={16} fill={PAPER} />
        <Txt x={CX} y={390} s={64} c={INK} a="middle">FY2028</Txt>
        <Txt x={CX} y={480} s={64} c={INK} a="middle">GOVERNOR'S</Txt>
        <Txt x={CX} y={652} s={100} c={INK} a="middle">PROPOSED</Txt>
        <Txt x={CX} y={800} s={64} c={INK} a="middle">BUDGET</Txt>
        <ellipse cx={CX} cy={617} rx={330} ry={82} fill="none" stroke={RED} strokeWidth={8}
          strokeDasharray={L} strokeDashoffset={L * (1 - ring)} transform={`rotate(-3 ${CX} 617)`} />
        <Stamp x={CX} y={970} k={fi} text="NOT FINAL" s={84} rot={-4} />
      </g>
    );
    sc = lerp(1.0, 1.025, lk);
  } else if (id === 's10') {
    // Lawmakers take the plan: the stamped folder crosses to their desk, landing on "lawmakers".
    const lw = at('l5', 'lawmakers', -0.2);
    const mv = inOut(prog(lw - 0.35 * FPS, 0.6));
    const desk = outCubic(prog(shot.from, 0.3));
    body = (
      <g>
        <g opacity={desk}>
          <Txt x={X0} y={330} s={56}>ALASKA LAWMAKERS</Txt>
          <rect x={X0} y={1000} width={X1 - X0} height={40} rx={8} fill="#4b5d78" />
        </g>
        <g transform={`translate(${lerp(-760, 0, mv)} ${lerp(-60, 0, mv)}) rotate(${lerp(-8, 0, mv)} ${CX} 700)`}>
          <rect x={X0 + 60} y={420} width={X1 - X0 - 120} height={560} rx={14} fill={PAPER} />
          <Txt x={CX} y={560} s={56} c={INK} a="middle">GOVERNOR'S</Txt>
          <Txt x={CX} y={650} s={56} c={INK} a="middle">PROPOSED</Txt>
          <Txt x={CX} y={740} s={56} c={INK} a="middle">BUDGET</Txt>
          <g transform={`rotate(-4 ${CX} 870)`}>
            <rect x={CX - 210} y={820} width={420} height={90} rx={8} fill="none" stroke={RED} strokeWidth={6} />
            <Txt x={CX} y={885} s={56} c={RED} a="middle">NOT FINAL</Txt>
          </g>
        </g>
      </g>
    );
    dx = lerp(8, -8, lk);
  } else if (id === 's11') {
    // Inside the plan: it opens on "take" and the AI row is still empty in the middle of the whole plan.
    const op = outCubic(prog(at('l5', 'take', -0.15), 0.4));
    const rowsIn = (i: number) => outCubic(prog(at('l5', 'take', -0.05 + i * 0.12), 0.3));
    body = (
      <g>
        <rect x={X0} y={280} width={X1 - X0} height={800} rx={14} fill={PAPER} />
        <Txt x={X0 + 40} y={370} s={48} c={INK}>THE WHOLE PLAN</Txt>
        <rect x={X0 + 40} y={400} width={(X1 - X0 - 80) * op} height={4} fill="#c9bfa8" />
        <g opacity={rowsIn(0)}><Txt x={X0 + 40} y={500} s={48} c="#2b7f75">SALARY</Txt><Txt x={X1 - 40} y={500} s={48} c="#2b7f75" a="end">PAY</Txt></g>
        <g opacity={rowsIn(1)}><Txt x={X0 + 40} y={600} s={48} c="#2b7f75">ALASKACARE</Txt><Txt x={X1 - 40} y={600} s={48} c="#2b7f75" a="end">HEALTH</Txt></g>
        <g opacity={rowsIn(2)}>
          <Txt x={X0 + 40} y={720} s={48} c="#c4553d">AI OR AUTOMATION</Txt>
          <rect x={X0 + 40} y={750} width={X1 - X0 - 80} height={130} rx={10} fill="#f07a5f" fillOpacity={0.12 + 0.1 * Math.sin(frame / 5)} stroke={CORAL} strokeWidth={5}
            strokeDasharray="16 10" strokeDashoffset={-((frame / Math.max(1, total)) * 60 * 26)} />
          <Txt x={X1 - 70} y={838} s={64} c="#c4553d" a="end">NONE</Txt>
        </g>
      </g>
    );
    sc = lerp(1.0, 1.02, lk);
  } else if (id === 's12') {
    // Payoff: the January 19th tile drops on "nineteenth", then the ledger closes back to frame 0.
    const ni = at('l5', 'nineteenth', -0.1);
    const se = at('l5', 'session', -0.1);
    const tile = outBack(prog(se, 0.45));
    const date = outBack(prog(ni, 0.35));
    const back = inOut(c01((frame - (total - 0.75 * FPS)) / (0.7 * FPS)));
    const bar = 1 - back * 0.96;
    body = (
      <g>
        <g opacity={1 - c01(back * 2.2)}>
          <g transform={`translate(0 ${(1 - tile) * -200})`} opacity={c01(tile * 2)}>
            <rect x={X0 + 90} y={270} width={X1 - X0 - 180} height={330} rx={16} fill={PAPER} />
            <rect x={X0 + 90} y={270} width={X1 - X0 - 180} height={80} rx={16} fill={RED} />
            <Txt x={CX} y={328} s={48} c={PAPER} a="middle">SESSION OPENS</Txt>
            <Txt x={CX} y={430} s={64} c={INK} a="middle">JANUARY</Txt>
            <g opacity={c01(date * 2)} transform={`translate(${CX} 565) scale(${lerp(1.5, 1, date)})`}>
              <Txt x={0} y={0} s={120} c={INK} a="middle">19TH</Txt>
            </g>
          </g>
        </g>
        <g opacity={c01(back * 2.2 - 1.2)}>
          <Txt x={X0} y={330} s={64}>ALASKA STATE IT</Txt>
          <Txt x={X0} y={400} s={48} c={MUTED}>SERVERS AND LICENSES</Txt>
        </g>
        <g transform={`translate(0 ${lerp(190, 0, back)})`}>
          <Txt x={X0} y={540} s={100} c={GOLD} f={MONOF}>$45,958.1</Txt>
          <Txt x={X0} y={610} s={48} c={GOLD}>THOUSAND DOLLARS</Txt>
          <rect x={X0} y={650} width={(X1 - X0) * bar} height={56} rx={8} fill={GOLD} />
        </g>
        <g transform={`translate(0 ${lerp(120, 0, back)})`}>
          <AiRow y={880} frame={frame} total={total} pulse={0.5 + 0.5 * Math.sin(frame / 6)} />
        </g>
      </g>
    );
  }

  const cx = CX;
  const cy = 680;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, background: NAVY, overflow: 'hidden'}}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
        <Glow frame={frame} total={total} />
        <g transform={`translate(${cx + dx} ${cy + dy}) scale(${sc}) translate(${-cx} ${-cy})`}>{body}</g>
      </svg>
    </div>
  );
};

export default V3Ledger;
