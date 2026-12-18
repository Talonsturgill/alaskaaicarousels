import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt, sec, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const SANS = "Inter, 'Helvetica Neue', Arial, sans-serif";
const TABLE = '#17222e';
const TABLE2 = '#1d2a38';
const PAPER = '#efe7d4';
const MANILA = '#d6b06a';
const MANILA_D = '#b98f45';
const INK = '#1e2328';
const RED = '#b7352b';
const GOLD = '#d9a93f';
const NAVY = '#24406a';
const CASH = '#7d9a78';

// gazetteer (assets/geo/ak-gazetteer.json, GNIS): Houston 1416613, Anchorage
const HOUSTON: [number, number] = [-149.8180556, 61.6302778];
const ANCHORAGE: [number, number] = [-149.9002778, 61.2180556];

const Table: React.FC<{tone?: string}> = ({tone = TABLE}) => (
  <g>
    <rect x={-400} y={-400} width={W + 800} height={H + 800} fill={tone} />
    {Array.from({length: 22}).map((_, i) => (
      <line key={i} x1={-400} x2={W + 400} y1={-300 + i * 120 + (i % 3) * 17} y2={-290 + i * 120 + (i % 3) * 17}
        stroke="#ffffff" strokeOpacity={0.025} strokeWidth={3} />
    ))}
  </g>
);

const Folder: React.FC<{x: number; y: number; w: number; h: number; label?: string; open?: number; color?: string; dark?: string; ink?: string; sub?: string}> =
  ({x, y, w, h, label = 'AIDEA', open = 0, color = MANILA, dark = MANILA_D, ink = INK, sub}) => (
  <g>
    <rect x={x + 10} y={y + 14} width={w} height={h} rx={10} fill="#000" opacity={0.35} />
    <path d={`M${x} ${y + 30} L${x} ${y - 10} Q${x} ${y - 24} ${x + 14} ${y - 24} L${x + 220} ${y - 24} L${x + 250} ${y} L${x + w} ${y} L${x + w} ${y + h} L${x} ${y + h} Z`} fill={dark} />
    <rect x={x} y={y + 6 + open * 30} width={w} height={h - 6 - open * 30} rx={6} fill={color} />
    <text x={x + 26} y={y - 30 + 10} fontFamily={MONO} fontSize={30} fill={ink} opacity={0.0}>.</text>
    <text x={x + 40} y={y + 110 + open * 30} fontFamily={SANS} fontWeight={800} fontSize={label.length > 6 ? 62 : 84} letterSpacing={4} fill={ink}>{label}</text>
    {sub ? <text x={x + 42} y={y + 176 + open * 30} fontFamily={MONO} fontWeight={700} fontSize={48} fill={ink}>{sub}</text> : null}
  </g>
);

const CashStack: React.FC<{x: number; y: number; n?: number}> = ({x, y, n = 4}) => (
  <g>
    <rect x={x + 8} y={y + 12} width={170} height={100 + n * 6} rx={6} fill="#000" opacity={0.3} />
    {Array.from({length: n}).map((_, i) => (
      <g key={i} transform={`translate(${x + (i % 2) * 3}, ${y - i * 7})`}>
        <rect width={170} height={96} rx={6} fill={CASH} stroke="#5d7859" strokeWidth={2} />
        <rect x={10} y={10} width={150} height={76} rx={4} fill="none" stroke="#a9c1a3" strokeWidth={2} opacity={0.7} />
        <rect x={68} y={0} width={34} height={96} fill="#ece2c6" />
      </g>
    ))}
  </g>
);

const Label: React.FC<{x: number; y: number; text: string; size?: number; fill?: string; bg?: string; o?: number; anchor?: 'start' | 'middle' | 'end'; font?: string; weight?: number}> =
  ({x, y, text, size = 52, fill = PAPER, bg, o = 1, anchor = 'start', font = SANS, weight = 800}) => {
  const wpx = text.length * size * 0.62 + 40;
  const bx = anchor === 'middle' ? x - wpx / 2 : anchor === 'end' ? x - wpx : x - 20;
  return (
    <g opacity={o}>
      {bg ? <rect x={bx} y={y - size * 0.95} width={wpx} height={size * 1.35} rx={8} fill={bg} /> : null}
      <text x={x} y={y} textAnchor={anchor} fontFamily={font} fontWeight={weight} fontSize={size} letterSpacing={2} fill={fill}>{text}</text>
    </g>
  );
};

// mono text with no letter spacing, so its width is exactly 0.6 em a character (T4 / T5 checks)
const MT: React.FC<{x: number; y: number; text: string; size?: number; fill?: string; anchor?: 'start' | 'middle' | 'end'; o?: number; weight?: number}> =
  ({x, y, text, size = 48, fill = INK, anchor = 'start', o = 1, weight = 700}) => (
  <text x={x} y={y} textAnchor={anchor} fontFamily={MONO} fontWeight={weight} fontSize={size} fill={fill} opacity={o}>{text}</text>
);

// ------------------------------------------------------------------ captions, drawn here (T1)
// The kit's own cards hold the old card 0.15 s past the next card's first word; these change on the
// first word's frame. Same chunking: at most 20 characters, a dangling tail word moves to the next card.
type Card = {t: number; d: number; text: string};
const TAIL = new Set(['a', 'an', 'the', 'of', 'to', 'in', 'on', 'and', 'or', 'with', 'for', 'one', 'nine', 'by', 'under', 'is', 'from']);
const bare = (w: string) => w.toLowerCase().replace(/[^a-z0-9']/g, '').replace(/'s$/, "'s");
const cardsOf = (lines: FilmData['timing']['lines'], maxChars = 20): Card[] => {
  const cards: Card[] = [];
  for (const l of lines) {
    let cur: {w: string; s: number; e: number}[] = [];
    const flush = () => {
      if (!cur.length) return;
      cards.push({t: cur[0].s, d: cur[cur.length - 1].e - cur[0].s, text: cur.map((w) => w.w).join(' ')});
      cur = [];
    };
    for (const w of l.words) {
      const len = cur.map((x) => x.w).join(' ').length;
      if (cur.length && len + 1 + w.w.length > maxChars) {
        const carry: typeof cur = [];
        while (cur.length > 1 && TAIL.has(bare(cur[cur.length - 1].w))) carry.unshift(cur.pop()!);
        flush();
        cur = carry;
      }
      cur.push(w);
      if (/[.?!]$/.test(w.w)) flush();
    }
    flush();
  }
  for (let i = 0; i < cards.length - 1; i++) {
    const pause = cards[i + 1].t - (cards[i].t + cards[i].d);
    if (pause < 0.6) cards[i].d = cards[i + 1].t - cards[i].t;
  }
  return cards;
};

const Captions: React.FC<{film: FilmData; frame: number}> = ({film, frame}) => {
  const t = frame / FPS;
  const cards = cardsOf(film.timing.lines);
  let c: Card | null = null;
  for (const x of cards) if (x.t <= t + 1e-6) c = x;           // the latest card whose first word has started
  if (!c || t >= c.t + c.d + 0.15) return null;
  const fs = 60;
  const w = c.text.length * fs * 0.6 + 44;
  const k = EASE.decel(clamp01((t - c.t) / 0.1));
  return (
    <g transform={`translate(0 ${(1 - k) * 6})`}>
      <rect x={510 - w / 2} y={1130} width={w} height={104} rx={18} fill="#0A1418" opacity={0.92} stroke="#F4EEE0" strokeWidth={3} />
      <text x={510} y={1202} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={fs} fill="#F4EEE0">{c.text}</text>
    </g>
  );
};

// the ILLUSTRATION tag at 48 px (craft list 6), inside x 120 to 900
const Tag: React.FC = () => {
  const text = 'ILLUSTRATION';
  const tw = text.length * 48 * 0.6;
  return (
    <g>
      <rect x={890 - tw - 32} y={246} width={tw + 32} height={70} rx={10} fill="#0A1418" opacity={0.88} />
      <text x={890 - 16} y={298} textAnchor="end" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#F2A93B">{text}</text>
    </g>
  );
};

// a hand gripping a handle that runs along +x from 0; fingers wrap the handle, thumb over the top
const Grip: React.FC = () => {
  const SK = '#d9ae8b', SK2 = '#c39071', OUT = '#7a5236';
  return (
    <g>
      <rect x={52} y={-50} width={112} height={98} rx={36} fill={SK2} stroke={OUT} strokeWidth={3} />
      <rect x={-10} y={-11} width={200} height={22} rx={6} fill="#2b2b2b" />
      {[64, 88, 112, 136].map((fx, i) => (
        <g key={i}>
          <rect x={fx} y={-24 + (i === 3 ? 6 : 0)} width={23} height={68 - (i === 3 ? 10 : 0)} rx={11} fill={SK} stroke={OUT} strokeWidth={3} />
          <path d={`M${fx + 4} ${4} Q${fx + 11.5} ${8} ${fx + 19} ${4}`} fill="none" stroke={OUT} strokeWidth={2} opacity={0.6} />
        </g>
      ))}
      <rect x={40} y={-40} width={86} height={24} rx={12} fill={SK} stroke={OUT} strokeWidth={3} transform="rotate(8 40 -28)" />
      <path d="M118 -36 Q126 -30 122 -22" fill="none" stroke={OUT} strokeWidth={2} />
    </g>
  );
};

const V2Film: React.FC<Props> = ({film, shot, frame}) => {
  const at = (line: string, word: string, occurrence?: number) =>
    resolveAt(occurrence ? ({line, word, occurrence} as any) : ({line, word} as any), film.timing);
  const k = (f0: number, d = 0.35, ease = EASE.standard) => ease(clamp01((frame - f0) / sec(d)));
  const sp = (f0: number, d = 0.5) => settle(clamp01((frame - f0) / sec(d)));
  const u = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const id = shot.shot_id;

  const camOf = (s0: number, s1: number, dx0 = 0, dx1 = 0, dy0 = 0, dy1 = 0, ease = EASE.inOut) => {
    const e = ease(u);
    return {s: lerp(s0, s1, e), dx: lerp(dx0, dx1, e), dy: lerp(dy0, dy1, e)};
  };
  const wrap = (c: {s: number; dx: number; dy: number}, body: React.ReactNode, cx = W / 2, cy = 680) => (
    <g transform={`translate(${cx + c.dx} ${cy + c.dy}) scale(${c.s}) translate(${-cx} ${-cy})`}>{body}</g>
  );

  let body: React.ReactNode = null;

  if (id === 's1' || id === 's14') {
    // overhead review table, AIDEA folder; s1 cash lands, s14 the pause band wraps it and a light sheen
    // crosses the band through the payoff hold (one focal motion, never a still frame)
    const c = id === 's1' ? camOf(1.0, 1.04) : {s: 1 + 0.035 * u, dx: 0, dy: 0};
    const fM = at('l1', 'million');
    const fD = at('l1', 'dollars');
    const fP = at('l6', 'pause');
    const stacks = [[110, 360], [310, 350], [580, 362], [790, 352]];
    const band = id === 's14' ? k(fP, 0.4, EASE.decel) : 0;
    const sheen = clamp01((frame - (fP + sec(0.6))) / sec(2.4));
    body = wrap(c, (
      <g>
        <Table />
        <Folder x={250} y={520} w={580} h={420} />
        <MT x={292} y={694} text="ALASKA INDUSTRIAL" />
        <MT x={292} y={752} text="DEVELOPMENT AND" />
        <MT x={292} y={810} text="EXPORT AUTHORITY" />
        {id === 's1' ? stacks.map(([x, y], i) => {
          const f0 = fM + i * 3 - 4;
          const p = clamp01((frame - f0) / sec(0.28));
          const drop = (1 - EASE.accel(p)) * -260;
          return p <= 0 ? null : (
            <g key={i} transform={`translate(0 ${drop})`} opacity={clamp01(p * 3)}>
              <CashStack x={x} y={y} n={4} />
            </g>
          );
        }) : null}
        {id === 's1' ? (
          <g opacity={k(fD, 0.25)} transform={`translate(0 ${(1 - k(fD, 0.3, EASE.decel)) * 30})`}>
            <MT x={540} y={1075} text="$200 MILLION" size={92} fill={GOLD} anchor="middle" weight={800} />
          </g>
        ) : null}
        {id === 's14' ? (
          <g>
            <defs>
              <clipPath id="v2band"><rect x={150} y={706} width={780} height={200} /></clipPath>
            </defs>
            <g transform={`translate(540 806) rotate(-1) scale(${lerp(1.25, 1, band)}) translate(-540 -806)`} opacity={band}>
              <rect x={150} y={706} width={780} height={200} fill="#000" opacity={0.3} transform="translate(8 10)" />
              <rect x={150} y={706} width={780} height={200} fill={RED} />
              <g clipPath="url(#v2band)">
                <rect x={lerp(-120, 1000, sheen)} y={650} width={90} height={320} fill="#ffffff" opacity={0.16} transform={`skewX(-20)`} />
              </g>
              <text x={540} y={804} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={76} letterSpacing={3} fill={PAPER}>PAUSED</text>
              <MT x={540} y={870} text="ALL DISCRETIONARY ACTION" fill={PAPER} anchor="middle" />
            </g>
            <g opacity={k(fP + sec(0.5), 0.35)}>
              <rect x={540 - 230} y={1010} width={460} height={72} rx={8} fill="#000000" opacity={0.45} />
              <MT x={540} y={1063} text="AIDEA'S PLEDGE" size={52} fill={PAPER} anchor="middle" />
            </g>
          </g>
        ) : null}
      </g>
    ));
  } else if (id === 's2') {
    const c = camOf(1.0, 1.05);
    const fC = at('l1', 'committed');
    const fB = at('l1', 'board');
    const fO = at('l1', 'October');
    const fS = at('l1', 'says');
    // the gold block is on the sheet from the cut (the cash becomes it) and stretches on "committed"
    const bar = lerp(0.16, 1, k(fC, 0.9, EASE.inOut));
    const x0 = 160, x1 = 900;
    body = wrap(c, (
      <g>
        <Table tone={TABLE2} />
        <rect x={90} y={330} width={900} height={640} rx={8} fill={PAPER} />
        <MT x={150} y={420} text="COMMITMENTS" size={52} />
        {['OCT', 'NOV', 'DEC'].map((m, i) => (
          <g key={m}>
            <line x1={x0 + i * 260} x2={x0 + i * 260} y1={560} y2={760} stroke={INK} strokeOpacity={0.35} strokeWidth={3} />
            <MT x={x0 + i * 260 + 14} y={815} text={m} size={52} />
          </g>
        ))}
        <rect x={x0} y={620} width={(x1 - x0) * bar} height={96} rx={6} fill={GOLD} />
        <MT x={x0 + 24} y={686} text="$200 MILLION" size={56} weight={800} o={clamp01(bar * 3 - 1.5)} />
        <g opacity={k(fB, 0.25)} transform={`translate(${(1 - k(fB, 0.3, EASE.decel)) * -40} 0)`}>
          <MT x={880} y={510} text="AIDEA BOARD" size={60} anchor="end" weight={800} />
        </g>
        <g transform={`translate(${x0} ${620 - 10 + (1 - sp(fO, 0.5)) * -40})`} opacity={k(fO, 0.15)}>
          <line x1={0} x2={0} y1={0} y2={-130} stroke={RED} strokeWidth={6} />
          <path d="M0 -130 L90 -108 L0 -86 Z" fill={RED} />
        </g>
        <g opacity={k(fS, 0.25)} transform={`translate(0 ${(1 - k(fS, 0.35, EASE.decel)) * 60}) rotate(-2 540 1010)`}>
          <rect x={170} y={925} width={740} height={160} rx={4} fill="#fbf7ec" stroke={INK} strokeOpacity={0.25} strokeWidth={2} />
          <MT x={540} y={992} text="WRITTEN STATEMENT," anchor="middle" />
          <MT x={540} y={1052} text="GOVERNOR'S OFFICE" anchor="middle" />
        </g>
      </g>
    ));
  } else if (id === 's3') {
    const c = camOf(1.0, 1.08, 0, 0, 0, 20);
    const fF = at('l2', 'four');
    const fK = at('l2', 'KTUU');
    body = wrap(c, (
      <g>
        <rect x={-400} y={-400} width={W + 800} height={H + 800} fill="#3a2c22" />
        {Array.from({length: 14}).map((_, i) => (
          <line key={i} x1={-400} x2={W + 400} y1={i * 140 - 100} y2={i * 140 - 60} stroke="#000" strokeOpacity={0.12} strokeWidth={4} />
        ))}
        <rect x={200} y={360} width={680} height={460} rx={6} fill="#000" opacity={0.3} transform="translate(10 14)" />
        <rect x={200} y={360} width={680} height={460} rx={6} fill="#fbf6ea" />
        <line x1={200} x2={880} y1={470} y2={470} stroke={RED} strokeOpacity={0.5} strokeWidth={3} />
        <MT x={240} y={440} text="DAYS ON THE JOB" size={52} weight={800} />
        {[0, 1, 2, 3].map((i) => {
          const p = k(fF + i * 3, 0.16, EASE.decel);
          const x = 330 + i * 110;
          return <line key={i} x1={x} y1={560} x2={x + 10 * p} y2={560 + 200 * p} stroke={INK} strokeWidth={14} strokeLinecap="round" opacity={p > 0 ? 1 : 0} />;
        })}
        <g opacity={k(fK - 2, 0.15)} transform={`translate(${(1 - k(fK - 2, 0.25, EASE.decel)) * 90} 0) rotate(3 540 935)`}>
          <rect x={210} y={875} width={660} height={115} fill="#e9e4d8" stroke={INK} strokeOpacity={0.2} strokeWidth={2} />
          <MT x={540} y={951} text="KTUU, DECEMBER 16TH" anchor="middle" />
        </g>
      </g>
    ));
  } else if (id === 's4' || id === 's13') {
    // her review sheet. A bar magnifier lies across one row at a time (its edges sit in the gaps
    // between rows, so it never cuts a letter) and magnifies that row; her hand grips its handle from
    // the cut on (E1). s4 reads the full list; s13 comes back to the rows still being checked.
    const s4 = id === 's4';
    const c = s4 ? camOf(1.0, 1.05, 0, 0, 0, -10) : camOf(1.0, 1.04, 0, 0, 0, 10);
    const rows = ['DATA CENTER INVESTMENTS', 'HOUSTON LAND TRANSFER', 'SEISMIC PROGRAM', 'FIBER DECISIONS', 'GAINS AND LOSSES'];
    const rowY = (i: number) => 520 + i * 90;
    const rowC = (i: number) => rowY(i) - 17;
    const headC = 378;
    let yc: number;
    if (s4) {
      const fL = at('l2', 'looking');
      yc = lerp(headC, rowC(0), k(fL - 2, 0.25, EASE.inOut));
    } else {
      const fR = at('l6', 'reviews');
      const fA = at('l6', 'agency');
      yc = lerp(lerp(rowC(2), rowC(3), k(fR - 2, 0.15, EASE.inOut)), rowC(4), k(fA - 2, 0.15, EASE.inOut));
    }
    yc += 2.5 * Math.sin(frame / 7);                        // the held hand breathes
    const head = s4 ? 'Recent decisions' : 'Still being checked';
    const list = (
      <g>
        <text x={175} y={400} fontFamily={SERIF} fontWeight={700} fontSize={60} fill={INK}>{head}</text>
        {rows.map((t, i) => (
          <MT key={i} x={170} y={rowY(i)} text={t} />
        ))}
      </g>
    );
    const BX0 = 128, BX1 = 892, cxm = 500, mag = 1.08;
    const hx = BX1, hy = yc;
    const ang = 68;
    const rad = (ang * Math.PI) / 180;
    const gx = hx + Math.cos(rad) * 120, gy = hy + Math.sin(rad) * 120;
    body = wrap(c, (
      <g>
        <rect x={-400} y={-400} width={W + 800} height={H + 800} fill="#2e231b" />
        {Array.from({length: 16}).map((_, i) => (
          <line key={i} x1={-400} x2={W + 400} y1={i * 130 - 120} y2={i * 130 - 90} stroke="#000" strokeOpacity={0.14} strokeWidth={4} />
        ))}
        <rect x={110} y={300} width={860} height={600} rx={4} fill="#000" opacity={0.3} transform="translate(10 12)" />
        <rect x={110} y={300} width={860} height={600} rx={4} fill={PAPER} />
        {list}
        {s4 ? (
          <g>
            <rect x={190} y={945} width={700} height={150} rx={6} fill="#000" opacity={0.35} transform="translate(8 10)" />
            <rect x={190} y={945} width={700} height={150} rx={6} fill="#5b3d22" />
            <rect x={210} y={961} width={660} height={118} rx={4} fill="#c9a24a" />
            <MT x={540} y={1013} text="BECKY WINDT PEARSON" size={54} fill="#2a1d10" anchor="middle" weight={800} />
            <MT x={540} y={1066} text="EXECUTIVE DIRECTOR" fill="#2a1d10" anchor="middle" />
          </g>
        ) : null}
        {/* the forearm comes up from the bottom of the frame, inside x 880 to 985 */}
        <rect x={gx - 52} y={gy + 40} width={104} height={1400} fill="#24406a" />
        <rect x={gx - 56} y={gy + 40} width={112} height={26} fill="#1a2f4f" />
        <rect x={gx - 34} y={gy + 10} width={68} height={40} fill="#c39071" />
        {/* the bar magnifier */}
        <defs>
          <clipPath id={`v2bar${id}`}><rect x={BX0} y={yc - 40} width={BX1 - BX0} height={80} rx={10} /></clipPath>
        </defs>
        <rect x={BX0 + 6} y={yc - 32} width={BX1 - BX0} height={80} rx={10} fill="#000" opacity={0.18} />
        <g clipPath={`url(#v2bar${id})`}>
          <rect x={BX0} y={yc - 40} width={BX1 - BX0} height={80} fill="#f7f3e6" />
          <g transform={`translate(${cxm} ${yc}) scale(${mag}) translate(${-cxm} ${-yc})`}>{list}</g>
          <rect x={BX0} y={yc - 40} width={BX1 - BX0} height={80} fill="#9fd0ff" opacity={0.1} />
          <rect x={BX0} y={yc - 40} width={BX1 - BX0} height={14} fill="#ffffff" opacity={0.25} />
          <line x1={BX0} x2={BX1} y1={yc + 30} y2={yc + 30} stroke={RED} strokeWidth={3} opacity={0.8} />
        </g>
        <rect x={BX0} y={yc - 40} width={BX1 - BX0} height={80} rx={10} fill="none" stroke="#56616b" strokeWidth={4} />
        <g transform={`translate(${hx} ${hy}) rotate(${ang})`}>
          <rect x={-14} y={-16} width={30} height={32} rx={5} fill="#56616b" />
          <Grip />
        </g>
      </g>
    ));
  } else if (id === 's5') {
    const c = camOf(1.04, 1.0, 0, 0, -30, 0);
    const fDe = at('l2', 'decisions');
    const flagged = [0, 2, 3, 5, 6, 8, 9, 10, 11, 12, 13];
    body = wrap(c, (
      <g>
        <Table tone={TABLE2} />
        <MT x={540} y={420} text="DUNLEAVY'S FINAL DAYS" size={52} fill={PAPER} anchor="middle" weight={800} />
        <MT x={540} y={486} text="AS KTUU REPORTS IT" fill={PAPER} anchor="middle" />
        {Array.from({length: 14}).map((_, i) => {
          const col = i % 7, row = Math.floor(i / 7);
          const x = 95 + col * 130, y = 560 + row * 220;
          const fi = flagged.indexOf(i);
          const p = fi < 0 ? 0 : sp(fDe + fi * 2 - 3, 0.45);
          return (
            <g key={i}>
              <rect x={x} y={y} width={112} height={180} rx={6} fill={PAPER} />
              <rect x={x} y={y} width={112} height={36} rx={6} fill="#c9bfa8" />
              {fi >= 0 ? (
                <g transform={`translate(${x + 56} ${y + 120 - (1 - p) * 140})`} opacity={clamp01(p * 4)}>
                  <line x1={0} x2={0} y1={0} y2={-70} stroke={INK} strokeWidth={5} />
                  <path d="M0 -70 L42 -58 L0 -46 Z" fill={RED} />
                </g>
              ) : null}
            </g>
          );
        })}
      </g>
    ));
  } else if (id === 's6') {
    const c = camOf(1.0, 1.06, 0, 0, 30, -10);
    const fS = at('l3', 'station');
    const r = k(fS - 3, 0.35, EASE.decel);
    body = wrap(c, (
      <g>
        <rect x={-400} y={-400} width={W + 800} height={H + 800} fill="#202833" />
        <circle cx={540} cy={640} r={420} fill="#2c3644" />
        <rect x={520} y={760} width={40} height={460} fill="#14181d" />
        <ellipse cx={540} cy={520} rx={120} ry={190} fill="#2a2f35" />
        {Array.from({length: 9}).map((_, i) => (
          <line key={i} x1={430} x2={650} y1={400 + i * 28} y2={400 + i * 28} stroke="#5a626b" strokeWidth={4} />
        ))}
        <g transform={`translate(540 760)`}>
          <polygon points={`${-150 + 30 * (1 - r)},-60 ${150 - 30 * (1 - r)},-60 150,90 -150,90`} fill={NAVY} />
          <rect x={-150} y={-60} width={300} height={150} fill={lerp(0.4, 1, r) > 0.7 ? '#2c4f80' : '#1c3350'} />
          <text x={0} y={42} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={84} fill="#f4f1ea" opacity={r}
            transform={`scale(${lerp(0.2, 1, r)} 1)`}>KTUU</text>
        </g>
      </g>
    ));
  } else if (id === 's7') {
    const c = camOf(1.04, 1.0, 0, 0, -20, 0);
    const fA = at('l3', 'Attorney');
    const fR = at('l3', 'review');
    const d = sp(fA - 4, 0.45);
    const clip = k(fR - 6, 0.3, EASE.decel);
    body = wrap(c, (
      <g>
        <Table />
        <Folder x={150} y={470} w={420} h={420} />
        <g transform={`translate(${(1 - d) * 400} ${(1 - d) * -500}) rotate(${(1 - d) * 18} 760 650)`} opacity={clamp01(d * 4)}>
          <Folder x={380} y={650} w={520} h={360} label="ATTORNEY" color={NAVY} dark="#1a2f4f" ink={PAPER} sub="GENERAL'S OFFICE" />
        </g>
        {/* a wire paper clip slides down over both folders' top edges */}
        <g transform={`translate(316 ${lerp(470, 600, clip)}) scale(1.5)`} opacity={clamp01(clip * 3)}>
          <path d="M14 46 L14 150 A13 13 0 0 0 40 150 L40 26 A22 22 0 0 0 -4 26 L-4 160 A30 30 0 0 0 56 160 L56 56"
            fill="none" stroke="#4e555c" strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
          <path d="M14 46 L14 150 A13 13 0 0 0 40 150 L40 26 A22 22 0 0 0 -4 26 L-4 160 A30 30 0 0 0 56 160 L56 56"
            fill="none" stroke="#d3d9de" strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />
        </g>
        <g opacity={k(fR, 0.3)}>
          <rect x={540 - 270} y={1030} width={540} height={76} rx={8} fill="#000000" opacity={0.55} />
          <MT x={540} y={1085} text="AS TOLD TO KTUU" size={54} fill={PAPER} anchor="middle" />
        </g>
      </g>
    ));
  } else if (id === 's8' || id === 's10') {
    const c = camOf(1.0, 1.06, 0, 0, 10, -20);
    const s8 = id === 's8';
    const fI = s8 ? at('l4', 'investments') : at('l5', 'also');
    const fC = at('l4', 'Corporation');
    const rise = k(fI - 4, 0.6, EASE.decel);
    body = wrap(c, (
      <g>
        <Table />
        <rect x={110} y={720} width={860} height={520} rx={10} fill={MANILA_D} />
        <g transform={`translate(0 ${lerp(380, 110, rise)})`}>
          <rect x={190} y={360} width={700} height={640} rx={4} fill="#000" opacity={0.25} transform="translate(8 10)" />
          <rect x={190} y={360} width={700} height={640} rx={4} fill={PAPER} />
          <MT x={540} y={462} text={s8 ? 'DATA CENTER INVESTMENTS' : 'STATE LAND, HOUSTON'} size={s8 ? 48 : 52} anchor="middle" weight={800} />
          <line x1={240} x2={840} y1={500} y2={500} stroke={INK} strokeWidth={3} />
          {s8 ? Array.from({length: 6}).map((_, i) => (
            <rect key={i} x={240} y={550 + i * 58} width={[560, 480, 520, 400, 540, 450, 300][i]} height={18} rx={9} fill={INK} opacity={0.18} />
          )) : (
            <g>
              <path d="M330 600 L700 570 L760 820 L560 900 L300 860 Z" fill="none" stroke={INK} strokeWidth={6} strokeDasharray="22 12" />
              <MT x={540} y={962} text="SKETCH, NOT A SURVEY" anchor="middle" />
            </g>
          )}
        </g>
        <rect x={110} y={980} width={860} height={300} rx={10} fill={MANILA} />
        <text x={175} y={1060} fontFamily={SANS} fontWeight={800} fontSize={60} fill={INK} letterSpacing={4}>AIDEA</text>
        {s8 ? (
          <g opacity={k(fC, 0.2)} transform={`translate(${(1 - k(fC, 0.3, EASE.decel)) * -60} 0) rotate(-2 520 720)`}>
            <rect x={170} y={605} width={700} height={228} rx={6} fill={GOLD} />
            <MT x={520} y={672} text="ALASKA DATA" size={58} anchor="middle" weight={800} />
            <MT x={520} y={734} text="CORPORATION" size={58} anchor="middle" weight={800} />
            <MT x={520} y={800} text="TO ATTRACT DATA CENTERS" anchor="middle" />
          </g>
        ) : null}
      </g>
    ));
  } else if (id === 's9') {
    const fR = at('l4', 'review');
    const p = k(fR - 3, 0.14, EASE.accel);
    const s = lerp(1.6, 1, p);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#12181f" />
        <ellipse cx={540} cy={680} rx={560} ry={520} fill="#f6e7b8" opacity={0.10} />
        <g transform="rotate(-3 540 680)">
          <rect x={170} y={330} width={740} height={660} rx={4} fill={PAPER} />
          <MT x={540} y={432} text="DATA CENTER INVESTMENTS" anchor="middle" weight={800} />
          <line x1={220} x2={860} y1={470} y2={470} stroke={INK} strokeWidth={3} />
          {Array.from({length: 7}).map((_, i) => (
            <rect key={i} x={220} y={520 + i * 58} width={[600, 500, 560, 420, 580, 470, 330, 520][i]} height={18} rx={9} fill={INK} opacity={0.18} />
          ))}
        </g>
        {p > 0 ? (
          <g transform={`translate(540 760) rotate(-7) scale(${s}) translate(-540 -760)`} opacity={clamp01(p * 2)}>
            <rect x={190} y={645} width={700} height={235} rx={14} fill={PAPER} opacity={0.55} />
            <rect x={190} y={645} width={700} height={235} rx={14} fill="none" stroke={RED} strokeWidth={12} />
            <MT x={540} y={770} text="UNDER REVIEW" size={84} fill={RED} anchor="middle" weight={800} />
            <MT x={540} y={846} text="WITH THE AG'S OFFICE" fill={RED} anchor="middle" />
          </g>
        ) : null}
        <g opacity={k(fR + sec(0.15), 0.15)}>
          <rect x={540 - 320} y={985} width={640} height={130} rx={10} fill="#000000" opacity={0.6} />
          <MT x={540} y={1042} text="NO CONCLUSIONS YET" size={56} fill={PAPER} anchor="middle" weight={800} />
          <MT x={540} y={1098} text="SHE TOLD KTUU" fill={GOLD} anchor="middle" />
        </g>
      </g>
    );
  } else if (id === 's11') {
    // stage 1: a scale card, thirty one-mile squares fill on "thirty", on an empty dark table (no map
    // under it). Stage 2: the paper drops away, the grid shrinks to true size over the empty table, and
    // only then the map fades in under it, drawn at the same true scale (about 11 px a km).
    const fT = at('l5', 'thirty');
    const fLd = at('l5', 'land');
    const fH = at('l5', 'Houston');
    const mw = 34000;
    const HX = 560, HY = 590;
    const [h0x, h0y] = akProject(HOUSTON[0], HOUSTON[1], {x: 0, y: 0, w: mw});
    const mx = HX - h0x, my = HY - h0y;
    const [hx, hy] = akProject(HOUSTON[0], HOUSTON[1], {x: mx, y: my, w: mw});
    const [, nY] = akProject(HOUSTON[0], HOUSTON[1] + 0.1, {x: mx, y: my, w: mw});
    const pxPerKm = Math.abs(hy - nY) / 11.12;
    const cellTrue = 1.609344 * pxPerKm;
    const [ax, ay] = akProject(ANCHORAGE[0], ANCHORAGE[1], {x: mx, y: my, w: mw});
    const z0 = fLd + 6;
    const z = k(z0, 0.3, EASE.inOut);
    const cell = 100;
    const gs = lerp(1, cellTrue / cell, z);
    const gx = lerp(540, hx, z), gy = lerp(770, hy, z);
    const paperO = 1 - clamp01(z * 4);
    const mapO = k(z0 + sec(0.3), 0.2);
    const push = 1 + 0.03 * clamp01((frame - (z0 + sec(0.3))) / sec(1.6));
    const pin = sp(fH + 4, 0.4);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#142030" />
        <g transform={`translate(${hx} ${hy}) scale(${push}) translate(${-hx} ${-hy})`}>
          <g opacity={mapO}>
            <g transform={`translate(${mx} ${my}) scale(${mw / 1000})`}>
              <path d={AK_GEO_PATH} fill="#2d4a5e" stroke="#8fb3c4" strokeWidth={2.4} vectorEffect="non-scaling-stroke" />
            </g>
            <circle cx={ax} cy={ay} r={10} fill={PAPER} />
            <MT x={ax + 24} y={ay + 18} text="ANCHORAGE" size={50} fill={PAPER} />
          </g>
          <g opacity={paperO}>
            <rect x={190} y={330} width={700} height={740} rx={6} fill={PAPER} />
            <MT x={540} y={410} text="EACH SQUARE IS" size={52} anchor="middle" weight={800} />
            <MT x={540} y={472} text="ONE MILE ON A SIDE" size={52} anchor="middle" weight={800} />
          </g>
          <g transform={`translate(${gx} ${gy}) scale(${gs})`}>
            {Array.from({length: 30}).map((_, i) => {
              const col = i % 6, row = Math.floor(i / 6);
              const p = k(fT - 4 + i, 0.18, EASE.decel);
              return (
                <rect key={i} x={-3 * cell + col * cell + 4} y={-2.5 * cell + row * cell + 4} width={cell - 8} height={cell - 8}
                  fill={GOLD} opacity={0.15 + 0.85 * p} stroke={z > 0.5 ? '#7a5a12' : 'none'} strokeWidth={z > 0.5 ? 6 : 0} />
              );
            })}
            <rect x={-3 * cell} y={-2.5 * cell} width={6 * cell} height={5 * cell} fill="none" stroke={z > 0.5 ? PAPER : INK} strokeWidth={z > 0.5 ? 14 : 4} />
          </g>
          {frame >= fH + 4 ? (
            <g opacity={clamp01(pin * 4)}>
              <circle cx={hx} cy={hy} r={lerp(110, 72, pin)} fill="none" stroke={RED} strokeWidth={7} />
              <MT x={hx + 86} y={hy + 20} text="HOUSTON" size={56} fill={PAPER} weight={800} />
            </g>
          ) : null}
        </g>
        <g opacity={mapO}>
          <MT x={540} y={392} text="TRUE SCALE, NOT THE" fill={PAPER} anchor="middle" />
          <MT x={540} y={450} text="PARCEL'S SHAPE" fill={PAPER} anchor="middle" />
        </g>
      </g>
    );
  }

  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      {body}
      <Tag />
      <Captions film={film} frame={frame} />
    </svg>
  );
};
export default V2Film;
