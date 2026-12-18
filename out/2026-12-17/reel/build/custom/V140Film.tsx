import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt, sec, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {CHART} from './V140Chart';
import {ANCHORAGE, CABLE_CORE, CABLE_MID, CABLE_WAVY, COOK, KENAI} from './V140Data';
import {EV} from './V140Times';

// "The Corrected Chart", deck Reel No.140 (2026-12-17), room 1 rebuild. One chart sheet; the cable is drawn whole as one
// uniform magenta line wherever it appears (s1, s2, s11); money lives only on the dollar bar. The Alaska Energy Authority
// is a drafting hand (no face, no person) that measures, draws, clamps and lifts its pencil.
// Every text sits inside x 120 to 900 and y 240 to 1248 at 48 px or more. Below y 1270 the frame is bare paper.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#F4EFE3';
const INK = '#1C2531';
const MAG = '#A81F7D';
const GOLD = '#FFC72C';
const PHANTOM = '#8A8D91';
const SEPIA = '#7A5A3A';
const GREY = '#4F545A';
const CREAM = '#FFFDF6';
const SERIF = "'Liberation Serif', 'DejaVu Serif', Georgia, serif";
const MONO = "'JetBrains Mono', 'DejaVu Sans Mono', monospace";

// sheet layout (frame 0 and s11 share it, every y on the 1080x1920 frame)
const RX = 886; // right edge for right-aligned text (900 less the s1 creep)
const BX0 = 120, BFED = 510, BSEC = 631.25, BX1 = 900; // dollar bar, x in proportion to C47 206.5, C48 64.2, C49 142.3
const BY0 = 612, BY1 = 680;
const SEG_R: [number, number] = [BX1, (BY0 + BY1) / 2];
const ROW_X = 160;
const ROWS_Y = [904, 960, 1016, 1072];

type V = {s: number; cx: number; cy: number; X: number; Y: number};
const tp = (v: V, x: number, y: number): [number, number] => [v.X + (x - v.cx) * v.s, v.Y + (y - v.cy) * v.s];
const gT = (v: V) => `translate(${v.X} ${v.Y}) scale(${v.s}) translate(${-v.cx} ${-v.cy})`;
const zoom = (s: number, cx: number, cy: number) => `translate(${cx} ${cy}) scale(${s}) translate(${-cx} ${-cy})`;

const Txt: React.FC<{x: number; y: number; t: string; size?: number; fill?: string; anchor?: 'start' | 'middle' | 'end'; font?: string; o?: number; italic?: boolean; weight?: number; ls?: number}> =
  ({x, y, t, size = 48, fill = INK, anchor = 'start', font = SERIF, o = 1, italic = false, weight = 400, ls = 0}) => (
    <text x={x} y={y} fontSize={size} fill={fill} textAnchor={anchor} fontFamily={font} opacity={o}
      fontStyle={italic ? 'italic' : 'normal'} fontWeight={weight} letterSpacing={ls}>{t}</text>
  );

// a chip of paper behind a mono label so it reads over relief
const Chip: React.FC<{x: number; y: number; t: string; size?: number; anchor?: 'start' | 'middle' | 'end'; o?: number}> =
  ({x, y, t, size = 48, anchor = 'start', o = 1}) => {
    const w = t.length * size * 0.6 + 24;
    const bx = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w + 12 : x - 12;
    return (
      <g opacity={o}>
        <rect x={bx} y={y - size * 0.86} width={w} height={size * 1.12} rx={6} fill="rgba(244,239,227,0.9)" />
        <Txt x={x} y={y} t={t} size={size} anchor={anchor} font={MONO} weight={500} />
      </g>
    );
  };

// the chart sheet; the cable keeps a constant screen width `lw` whatever the scale
const Chart: React.FC<{v: V; glow?: number; lw?: number}> = ({v, glow = 0, lw = 3}) => (
  <g transform={gT(v)}>
    <image href={CHART.src} x={CHART.x0} y={CHART.y0} width={CHART.w} height={CHART.h} preserveAspectRatio="none" />
    {glow > 0 && <path d={CABLE_CORE} fill="none" stroke={MAG} strokeOpacity={0.3 * glow} strokeWidth={(lw * 5) / v.s} strokeLinecap="round" />}
    <path d={CABLE_WAVY} fill="none" stroke={MAG} strokeWidth={lw / v.s} strokeLinejoin="round" />
  </g>
);

// the drafting hand: ported from V2Film's Grip (a hand round a handle along +x), plus wrist and sleeve running off frame.
// Local origin is the tool's working point; the handle runs along +x from `grip` px.
const Grip: React.FC<{handle?: string}> = ({handle = '#2b2b2b'}) => {
  const SK = '#d9ae8b', SK2 = '#c39071', OUT = '#7a5236';
  return (
    <g>
      <rect x={52} y={-50} width={112} height={98} rx={36} fill={SK2} stroke={OUT} strokeWidth={3} />
      {handle !== 'none' && <rect x={-10} y={-11} width={200} height={22} rx={6} fill={handle} />}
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

const Arm: React.FC<{grip: number}> = ({grip}) => (
  <g>
    <path d={`M ${grip + 150} -44 L ${grip + 260} -54 L ${grip + 260} 54 L ${grip + 150} 46 Z`} fill="#c39071" stroke="#7a5236" strokeWidth={3} />
    <rect x={grip + 250} y={-70} width={900} height={140} rx={20} fill="#2F3E52" />
    <rect x={grip + 250} y={-70} width={34} height={140} rx={8} fill="#3B4D66" />
    <line x1={grip + 300} y1={-50} x2={grip + 1100} y2={-50} stroke="#25313F" strokeWidth={3} />
  </g>
);

type Tool = 'pencil' | 'dividers';
const Hand: React.FC<{x: number; y: number; rot: number; tool: Tool; t: number; lift?: number; sc?: number}> = ({x, y, rot, tool, t, lift = 0, sc = 1}) => {
  const breath = Math.sin((2 * Math.PI * t) / 3);
  const grip = tool === 'pencil' ? 70 : 10;
  const body = (shadow: boolean) => (
    <g transform={`rotate(${breath * 0.6} ${grip + 100} 0) translate(${breath * 1.5} 0)`}>
      {tool === 'pencil' && !shadow && (
        <g>
          <polygon points="0,0 24,-8 24,8" fill="#E8C9A0" />
          <polygon points="0,0 9,-3 9,3" fill="#2A2A2A" />
          <rect x={24} y={-8} width={250} height={16} fill={GOLD} stroke="#6E4E1C" strokeWidth={1} />
          <line x1={24} y1={0} x2={274} y2={0} stroke="#D9A920" strokeWidth={2} />
        </g>
      )}
      {shadow ? (
        <g opacity={0.2}>
          <rect x={grip + 52} y={-50} width={112} height={98} rx={36} fill="#000" />
          <rect x={grip + 150} y={-60} width={1000} height={130} rx={20} fill="#000" />
        </g>
      ) : (
        <g>
          <Arm grip={grip} />
          <g transform={`translate(${grip} 0)`}><Grip handle={tool === 'pencil' ? 'none' : '#2b2b2b'} /></g>
        </g>
      )}
    </g>
  );
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sc})`}>
      <g transform={`translate(${14 + lift * 30} ${20 + lift * 40})`}>{body(true)}</g>
      {body(false)}
    </g>
  );
};

// brass dividers: points at (lx, py) and (rx, py), legs of length L; returns the hinge for the hand
const dividersHinge = (lx: number, rx: number, py: number, L = 170): [number, number] => {
  const half = (rx - lx) / 2;
  return [(lx + rx) / 2, py - Math.sqrt(Math.max(0, L * L - half * half))];
};
const Dividers: React.FC<{lx: number; rx: number; py: number}> = ({lx, rx, py}) => {
  const [hx, hy] = dividersHinge(lx, rx, py);
  const leg = (px: number, k: string) => {
    const dx = px - hx, dy = py - hy, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
    const w0 = 8, w1 = 3.5;
    const sx = hx + dx * 0.86, sy = hy + dy * 0.86;
    return (
      <g key={k}>
        <polygon points={`${hx + nx * w0},${hy + ny * w0} ${sx + nx * w1},${sy + ny * w1} ${sx - nx * w1},${sy - ny * w1} ${hx - nx * w0},${hy - ny * w0}`} fill="url(#brass)" stroke="#6E4E1C" strokeWidth={1.2} />
        <polygon points={`${sx + nx * 2.5},${sy + ny * 2.5} ${px},${py} ${sx - nx * 2.5},${sy - ny * 2.5}`} fill="#9AA3AD" stroke="#4A525B" strokeWidth={1} />
      </g>
    );
  };
  return (
    <g>
      <ellipse cx={lx + 5} cy={py + 3} rx={9} ry={3} fill="rgba(28,37,49,0.25)" />
      <ellipse cx={rx + 5} cy={py + 3} rx={9} ry={3} fill="rgba(28,37,49,0.25)" />
      {leg(lx, 'l')}
      {leg(rx, 'r')}
      <circle cx={hx} cy={hy} r={15} fill="url(#brass)" stroke="#6E4E1C" strokeWidth={1.5} />
      <circle cx={hx} cy={hy} r={5} fill="#E9C97A" stroke="#6E4E1C" strokeWidth={1} />
    </g>
  );
};

// a leader from the empty segment's far end to a row end, drawn by p (0..1)
const leaderPath = (x0: number, y0: number, x1: number, y1: number, bulge = 1000) =>
  `M ${x0} ${y0} C ${bulge} ${y0} ${bulge} ${y1} ${x1} ${y1}`;
const leaderPoint = (x0: number, y0: number, x1: number, y1: number, p: number, bulge = 1000): [number, number] => {
  const u = 1 - p;
  const x = u * u * u * x0 + 3 * u * u * p * bulge + 3 * u * p * p * bulge + p * p * p * x1;
  const y = u * u * u * y0 + 3 * u * u * p * y0 + 3 * u * p * p * y1 + p * p * p * y1;
  return [x, y];
};

// a scalloped revision cloud round a rect
const cloudPath = (x: number, y: number, w: number, h: number) => {
  const pts: string[] = [];
  const r = 24;
  const nx = Math.round(w / (r * 1.6)), ny = Math.round(h / (r * 1.6));
  const seg = (x0: number, y0: number, x1: number, y1: number, n: number) => {
    for (let i = 0; i < n; i++) {
      const ax = x0 + ((x1 - x0) * (i + 1)) / n, ay = y0 + ((y1 - y0) * (i + 1)) / n;
      pts.push(`A ${r} ${r} 0 0 1 ${ax.toFixed(1)} ${ay.toFixed(1)}`);
    }
  };
  seg(x, y, x + w, y, nx);
  seg(x + w, y, x + w, y + h, ny);
  seg(x + w, y + h, x, y + h, nx);
  seg(x, y + h, x, y, ny);
  return `M ${x} ${y} ${pts.join(' ')}`;
};

const Arrow: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => (
  <polygon points={`${x + 18 * s},${y} ${x},${y - 10 * s} ${x},${y + 10 * s}`} fill={INK} />
);

const V140Film: React.FC<Props> = ({film, shot, frame}) => {
  const F = (key: string) => {
    const e = EV[key];
    return resolveAt({line: e.line, word: e.word, occurrence: e.occurrence, offset_s: e.offset_s} as any, film.timing);
  };
  const W_ = (line: string, word: string, occurrence = 1, offset_s = 0) =>
    resolveAt({line, word, occurrence, offset_s} as any, film.timing);
  const k = (f0: number, d = 0.35, ease = EASE.standard) => ease(clamp01((frame - f0) / sec(d)));
  const sp = (f0: number, d = 0.5) => settle(clamp01((frame - f0) / sec(d)));
  const u = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const t = frame / FPS;
  const id = shot.shot_id;
  let body: React.ReactNode = null;
  let hand: React.ReactNode = null;
  let layer: React.ReactNode = null;

  // ---------- SHEET: frame 0 (s1) and the payoff (s11), same framing and layout ----------
  if (id === 's1' || id === 's11') {
    const s1 = id === 's1';
    const strip: V = {s: 0.4, cx: 540, cy: 500, X: 540, Y: 425};
    const [ax, ay] = tp(strip, ANCHORAGE[0], ANCHORAGE[1]);
    const [mx, my] = tp(strip, CABLE_MID[0], CABLE_MID[1]);
    const fAea = s1 ? F('s1_aea') : -1e9;
    const fMore = s1 ? F('s1_more') : -1e9;
    const fDiv = s1 ? F('s1_div') : -1e9;
    const aeaK = k(fAea, 0.4);
    const moreO = k(fMore, 0.3);
    const view = s1 ? zoom(lerp(1.0, 1.035, EASE.inOut(u)), 514, 700) : '';
    // dividers: set slightly open from frame 0, opening as the authority is named, then stepped across on "needs"
    // A7: the points land on the plan's own action peak (the stamp at action.peak_s), keyed to the plan's
    // second, not to the word's film timing: they are down and still one frame before the stamp and hold.
    const peakS: number = (shot as any).action?.peak_s ?? 2.683;
    const fLand = s1 ? resolveAt({s: peakS, offset_s: -0.05} as any, film.timing) : -1e9;
    const pre = s1 ? lerp(40, 92, EASE.inOut(clamp01(frame / Math.max(1, fLand - sec(0.4))))) : 0;
    const park = s1 ? k(fDiv + sec(0.5), 0.45, EASE.inOut) : 0;
    const pdx = park * 120, pdy = -park * 170;
    const stepK = s1 ? EASE.decel(clamp01((frame - (fLand - sec(0.3))) / sec(0.3))) : 0;
    const dRx = lerp(BSEC + pre, BX1, clamp01(stepK));
    const [hx, hy] = dividersHinge(BSEC, dRx, BY0);
    // s11: leaders to rows 3 and 4, then the pencil lifts
    const fO3 = s1 ? 1e9 : F('s11_o3');
    const fLift = s1 ? 1e9 : F('s11_lift');
    const rows = [
      {t: 'STATE MONEY', p: 1},
      {t: 'USDA AND DOE LOANS', p: 1},
      {t: 'ITS OWN BONDS', p: k(fO3 - sec(0.3), 0.3, EASE.inOut)},
      {t: 'STATE BONDS', p: k(fLift - sec(0.3), 0.3, EASE.inOut)},
    ];
    const rowEnd = (i: number) => ROW_X + [11, 18, 13, 11][i] * 28.8 + 20;
    const typed = (s: string, p: number) => s.slice(0, Math.round(s.length * clamp01(p * 1.6 - 0.3)));
    body = (
      <g transform={view}>
        <defs><clipPath id="v140strip"><rect x={260} y={312} width={560} height={220} /></clipPath></defs>
        <g clipPath="url(#v140strip)"><Chart v={strip} lw={3.2} /></g>
        <rect x={260} y={312} width={560} height={220} fill="none" stroke={INK} strokeWidth={2} />
        <circle cx={ax} cy={ay} r={6} fill={INK} />
        <Chip x={ax - 16} y={ay + 40} t="ANCHORAGE" anchor="end" />
        {/* the authority's cost share, with a pencil leader to the cable it pays for */}
        <g opacity={aeaK}>
          <path d={`M ${BFED} ${BY0 - 2} L ${BFED} ${BY0 - 12} L ${BX1} ${BY0 - 12} L ${BX1} ${BY0 - 2}`} fill="none" stroke={INK} strokeWidth={2.5} />
          <path d={`M ${BX1} ${BY0 - 12} L ${BX1} ${545} L ${mx + 6} ${my}`} fill="none" stroke={GREY} strokeWidth={2} strokeDasharray="1 1"
            pathLength={1} strokeDashoffset={1 - aeaK} opacity={0.85} />
          <circle cx={mx} cy={my} r={6} fill="none" stroke={GREY} strokeWidth={2} />
          <Txt x={RX} y={BY0 - 22} t="ENERGY AUTHORITY COST SHARE" anchor="end" ls={-1.2} />
        </g>
        {/* the dollar bar */}
        <rect x={BX0} y={BY0} width={BFED - BX0} height={BY1 - BY0} fill={INK} />
        <rect x={BFED} y={BY0} width={BSEC - BFED} height={BY1 - BY0} fill={GOLD} stroke={INK} strokeWidth={2} />
        <rect x={BSEC} y={BY0} width={BX1 - BSEC} height={BY1 - BY0} fill={PAPER} stroke={PHANTOM} strokeWidth={3} strokeDasharray="30 5 6 5 6 5" />
        <Txt x={BX0 + 22} y={BY1 - 16} t="FEDERAL" fill={PAPER} />
        {/* dimension line and the figure */}
        <line x1={BSEC + 4} y1={BY1 + 12} x2={BX1 - 4} y2={BY1 + 12} stroke={INK} strokeWidth={2} />
        <polygon points={`${BSEC + 2},${BY1 + 12} ${BSEC + 16},${BY1 + 6} ${BSEC + 16},${BY1 + 18}`} fill={INK} />
        <polygon points={`${BX1 - 2},${BY1 + 12} ${BX1 - 16},${BY1 + 6} ${BX1 - 16},${BY1 + 18}`} fill={INK} />
        <Txt x={RX} y={772} t="$142.3 MILLION" size={96} anchor="end" />
        <rect x={BX0} y={800} width={34} height={34} fill={GOLD} stroke={INK} strokeWidth={2} />
        <Txt x={BX0 + 46} y={834} t="SECURED" ls={-1} />
        <Txt x={RX} y={834} t="STILL TO BE FOUND" anchor="end" fill={GREY} o={s1 ? moreO : 1} ls={-1} />
        {/* s11: the open list, every leader fanning from the one empty segment */}
        {!s1 && (
          <g>
            {rows.map((r, i) => {
              const ry = ROWS_Y[i];
              const ex = rowEnd(i);
              return (
                <g key={i}>
                  <path d={leaderPath(SEG_R[0], SEG_R[1], ex, ry - 16)} fill="none" stroke={GREY} strokeWidth={2.5} pathLength={1}
                    strokeDasharray="1 1" strokeDashoffset={1 - r.p} />
                  {r.p > 0.98 && <circle cx={ex} cy={ry - 16} r={4} fill={GREY} />}
                  <Txt x={ROW_X} y={ry} t={typed(r.t, r.p)} font={MONO} />
                </g>
              );
            })}
            <line x1={ROW_X} y1={1100} x2={ROW_X + 560} y2={1100} stroke={PHANTOM} strokeWidth={2.5} strokeDasharray="30 5 6 5 6 5" />
          </g>
        )}
        {s1 && <g transform={`translate(${pdx} ${pdy})`}><Dividers lx={BSEC} rx={dRx} py={BY0} /></g>}
      </g>
    );
    if (s1) {
      hand = <g transform={view}><Hand x={hx + pdx} y={hy + pdy} rot={-25} tool="dividers" t={t} lift={park * 0.6} /></g>;
    } else {
      // pencil: rests on row 2's leader end, draws to rows 3 and 4, then lifts clear
      const p3 = rows[2].p, p4 = rows[3].p;
      const e2: [number, number] = [rowEnd(1), ROWS_Y[1] - 16];
      const back = (f0: number) => k(f0, 0.25, EASE.inOut);
      let px = e2[0], py = e2[1];
      const b3 = back(fO3 - sec(0.6));
      if (p3 <= 0) { px = lerp(e2[0], SEG_R[0], b3); py = lerp(e2[1], SEG_R[1], b3); }
      else if (p4 <= 0) {
        const [qx, qy] = leaderPoint(SEG_R[0], SEG_R[1], rowEnd(2), ROWS_Y[2] - 16, p3);
        const b4 = back(fLift - sec(0.6));
        px = lerp(qx, SEG_R[0], b4); py = lerp(qy, SEG_R[1], b4);
      } else {
        [px, py] = leaderPoint(SEG_R[0], SEG_R[1], rowEnd(3), ROWS_Y[3] - 16, p4);
      }
      const lift = k(fLift, 0.45, EASE.decel);
      // the payoff hold keeps living: the hand drifts back toward the list and the pencil tips, slowly, no new signal
      const hold = EASE.inOut(clamp01((frame - (fLift + sec(0.45))) / Math.max(1, shot.from + shot.dur - fLift - sec(0.45))));
      const sway = Math.sin((frame - fLift) / 11) * 4 * hold;
      hand = <Hand x={px + lift * 300 - hold * 46 + sway} y={py + lift * 30 - hold * 22} rot={12 + hold * 6} tool="pencil" t={t} lift={lift} />;
    }
  }

  // ---------- CHART: the full chart of upper Cook Inlet from above (s2) ----------
  if (id === 's2') {
    const v: V = {s: lerp(0.82, 0.88, EASE.inOut(u)), cx: 520, cy: 640, X: 540, Y: 800};
    const glow = k(F('s2_peak') - sec(0.05), 0.3) * (0.8 + 0.2 * Math.sin((frame - F('s2_peak')) / 5));
    const cookO = k(F('s2_cook'), 0.3);
    const [ax, ay] = tp(v, ANCHORAGE[0], ANCHORAGE[1]);
    const [kx, ky] = tp(v, KENAI[0], KENAI[1]);
    const [cx, cy] = tp(v, COOK[0], COOK[1]);
    body = (
      <>
        <defs><clipPath id="v140full"><rect x={0} y={312} width={W} height={978} /></clipPath></defs>
        <g clipPath="url(#v140full)"><Chart v={v} glow={glow} lw={4 + glow} /></g>
        <circle cx={ax} cy={ay} r={7} fill={INK} />
        <Chip x={ax - 16} y={ay + 18} t="ANCHORAGE" anchor="end" />
        <circle cx={kx} cy={ky} r={7} fill={INK} />
        <Chip x={kx + 20} y={ky + 16} t="KENAI" />
        <Txt x={cx} y={cy} t="Cook Inlet" size={60} italic anchor="middle" fill="#2E5A75" o={cookO} />
        <Chip x={150} y={392} t="SCHEMATIC ROUTE," />
        <Chip x={150} y={448} t="NOT AS SURVEYED" />
      </>
    );
  }

  // ---------- SLIP: the governor's December 15th capital list (s3 insert, s4 medium) ----------
  if (id === 's3' || id === 's4') {
    const s3 = id === 's3';
    const fLand = F('s3_peak');
    const drop = s3 ? 1 - EASE.decel(clamp01((frame - (fLand - sec(0.2))) / sec(0.2))) : 0;
    const v = s3 ? zoom(lerp(1.0, 1.07, EASE.inOut(u)), 540, 700) : zoom(lerp(0.84, 0.8, EASE.inOut(u)), 540, 700);
    const fRows = s3 ? F('s3_rows') : -1e9;
    const fTwo = s3 ? F('s3_two') : -1e9;
    const typed = (txt: string, f0: number) => txt.slice(0, Math.round(txt.length * clamp01((frame - f0) / sec(0.4))));
    const hl1 = clamp01((frame - fTwo) / sec(0.22));
    const hl2 = clamp01((frame - fTwo - sec(0.22)) / sec(0.28));
    const fNone = s3 ? 1e9 : F('s4_peak');
    const fLink = s3 ? 1e9 : F('s4_cloud');
    const cl = clamp01((frame - fNone + sec(0.15)) / sec(0.4));
    const clO = k(fLink - sec(0.05), 0.25);
    const SLX = 120, SLY = 330, SLW = 840, SLH = 730;
    body = (
      <>
        <Chart v={{s: 0.95, cx: 470, cy: 600, X: 540, Y: 760}} lw={3} />
        <rect x={0} y={0} width={W} height={H} fill={PAPER} opacity={0.3} />
        <g transform={v}>
          <g transform={`translate(0 ${-drop * 1000}) rotate(-1.2 ${SLX + SLW / 2} ${SLY + SLH / 2})`}>
            <rect x={SLX + 12} y={SLY + 18} width={SLW} height={SLH} fill="rgba(28,37,49,0.22)" rx={3} />
            <rect x={SLX} y={SLY} width={SLW} height={SLH} fill={CREAM} stroke="#CFC6B0" strokeWidth={1.5} rx={3} />
            <Txt x={SLX + 40} y={410} t="FY2028 PROPOSED" size={60} font={MONO} fill={GREY} />
            <Txt x={SLX + 40} y={476} t="CAPITAL PROJECTS" size={60} font={MONO} fill={GREY} />
            <line x1={SLX + 40} y1={502} x2={SLX + SLW - 40} y2={502} stroke={INK} strokeWidth={2} />
            <Txt x={SLX + 40} y={580} t={typed('ENERGY AUTHORITY', fRows)} size={60} font={MONO} weight={700} />
            <rect x={SLX + 30} y={608} width={(SLW - 60) * hl1} height={80} fill={GOLD} stroke={INK} strokeWidth={hl1 > 0 ? 1.5 : 0} />
            <rect x={SLX + 30} y={704} width={(SLW - 60) * hl2} height={140} fill={GOLD} stroke={INK} strokeWidth={hl2 > 0 ? 1.5 : 0} />
            <Txt x={SLX + 40} y={668} t={typed('BULK FUEL UPGRADES', fRows + sec(0.25))} size={60} font={MONO} />
            <Txt x={SLX + 40} y={764} t={typed('ROUND 19 RENEWABLE', fRows + sec(0.45))} size={60} font={MONO} />
            <Txt x={SLX + 40} y={828} t={typed('ENERGY GRANTS', fRows + sec(0.6))} size={60} font={MONO} />
            <line x1={SLX + 50} y1={980} x2={SLX + SLW - 50} y2={980} stroke={PHANTOM} strokeWidth={2.5} strokeDasharray="12 9" />
            {!s3 && <path d={cloudPath(SLX + 26, 892, SLW - 52, 120)} fill="none" stroke={SEPIA} strokeWidth={5} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - cl} />}
            {!s3 && <Txt x={SLX + SLW / 2} y={966} t="NONE FOR THE LINK" size={60} font={MONO} anchor="middle" fill={SEPIA} o={clO} weight={700} />}
          </g>
        </g>
      </>
    );
  }

  // ---------- COURSE: the authority draws its course on under the empty segment (s5 close) ----------
  if (id === 's5') {
    const dx = lerp(26, -26, EASE.inOut(u));
    const fRule = F('s5_rule');
    const fPen = F('s5_pen');
    const fSum = F('s5_sum');
    const LY = 790;
    const slow = lerp(170, 250, EASE.inOut(clamp01((frame - shot.from) / Math.max(1, fPen - sec(0.5) - shot.from))));
    const fast = EASE.inOut(clamp01((frame - (fPen - sec(0.45))) / sec(0.5)));
    const lineX = lerp(slow, 850, fast) + Math.max(0, frame - fPen - sec(0.05)) * 0.6;
    const pulse = Math.max(0, Math.sin(Math.PI * clamp01((frame - fSum + sec(0.05)) / sec(0.5))));
    const arrows: number[] = [];
    for (let x = 320; x < lineX - 30; x += 220) arrows.push(x);
    body = (
      <g transform={`translate(${dx} 0)`}>
        <rect x={-43} y={430} width={253} height={150} fill={GOLD} stroke={INK} strokeWidth={2} />
        <rect x={210} y={430} width={560} height={150} fill={PAPER} stroke={pulse > 0 ? INK : PHANTOM} strokeWidth={4 + pulse * 5}
          strokeDasharray="34 6 8 6 8 6" />
        <Txt x={490} y={530} t="$142.3 MILLION" size={60} anchor="middle" fill={GREY} />
        <line x1={210} y1={600} x2={210} y2={LY - 30} stroke={PHANTOM} strokeWidth={1.5} strokeDasharray="6 6" />
        <line x1={770} y1={600} x2={770} y2={LY - 30} stroke={PHANTOM} strokeWidth={1.5} strokeDasharray="6 6" />
        <circle cx={150} cy={LY} r={16} fill="none" stroke={INK} strokeWidth={3} />
        <circle cx={150} cy={LY} r={4} fill={INK} />
        <line x1={166} y1={LY} x2={lineX} y2={LY} stroke={INK} strokeWidth={5} />
        {arrows.map((x) => <Arrow key={x} x={x} y={LY} />)}
        {lineX > 830 && <Arrow x={lineX - 4} y={LY} s={1.4} />}
        <rect x={110} y={LY + 26} width={880} height={96} fill="rgba(200,220,228,0.55)" stroke="#5E7480" strokeWidth={2} rx={4} />
        <rect x={110} y={LY + 58} width={880} height={22} fill="url(#brass)" opacity={0.9} />
        <g opacity={k(fRule - sec(0.05), 0.25)}>
          <Txt x={160} y={LY + 172} t="AUTHORITY" size={56} font={MONO} weight={700} fill="#2E3D48" />
        </g>
      </g>
    );
    hand = <g transform={`translate(${dx} 0)`}><Hand x={lineX} y={LY} rot={40} tool="pencil" t={t} sc={1.5} /></g>;
  }

  // ---------- SLOT: a cable plant slot in 2027, clamped and still dashed (s6 insert) ----------
  if (id === 's6') {
    const v = zoom(lerp(1.0, 1.06, EASE.inOut(u)), 540, 680);
    const fAim = F('s6_aim');
    const fClamp = F('s6_clamp');
    const fCap = F('s6_cap');
    const fYr = F('s6_yr');
    const c = sp(fClamp - sec(0.2), 0.3);
    const B0 = 470, B1 = 880, SX = 380, SW = 320, CY = 770;
    const coil: string[] = [];
    for (let i = 0; i <= 420; i++) {
      const a = i * 0.12 + t * 0.5, r = 18 + i * 0.17;
      coil.push(`${(540 + Math.cos(a) * r).toFixed(1)},${(CY + Math.sin(a) * r * 0.55).toFixed(1)}`);
    }
    const yrK = k(fYr, 0.22, EASE.decel);
    const rcx = SX + SW + 14 + (1 - c) * 110;
    body = (
      <g transform={v}>
        <Txt x={160} y={430} t="THE AUTHORITY'S AIM" o={k(fAim, 0.3)} />
        <rect x={-20} y={B0} width={1120} height={B1 - B0} fill="#E3D2A8" stroke={INK} strokeOpacity={0.5} strokeWidth={2} />
        {Array.from({length: 13}, (_, i) => 60 + i * 80).map((x) => <line key={x} x1={x} y1={B0} x2={x} y2={B0 + 22} stroke={INK} strokeOpacity={0.35} strokeWidth={2} />)}
        <rect x={SX} y={B0 + 8} width={SW} height={B1 - B0 - 16} fill="#EBDDBA" stroke={INK} strokeWidth={3} strokeDasharray="22 10" />
        <polyline points={coil.join(' ')} fill="none" stroke={MAG} strokeWidth={5} strokeLinejoin="round" />
        <circle cx={540} cy={CY} r={14} fill="#EBDDBA" stroke={INK} strokeWidth={2} />
        <g transform={zoom(lerp(1.3, 1, yrK), 540, 610)}>
          <Txt x={540} y={640} t="2027" size={120} anchor="middle" o={yrK} />
        </g>
        {/* the clamps: the left one set, the right one pushed shut by the hand */}
        {[SX - 14, rcx].map((x, i) => (
          <g key={i} transform={`translate(${x} 0) scale(${i === 0 ? 1 : -1} 1)`}>
            <path d={`M 0 ${B0 - 20} L -36 ${B0 - 20} L -36 ${B1 + 20} L 0 ${B1 + 20}`} fill="none" stroke="#6E4E1C" strokeWidth={20} />
            <path d={`M 0 ${B0 - 20} L -36 ${B0 - 20} L -36 ${B1 + 20} L 0 ${B1 + 20}`} fill="none" stroke="url(#brass)" strokeWidth={14} />
          </g>
        ))}
        <Txt x={160} y={1088} t="CABLE PLANT CAPACITY" o={k(fCap, 0.3)} />
        <line x1={0} y1={990} x2={540} y2={990} stroke={INK} strokeWidth={5} />
        <line x1={540} y1={990} x2={540} y2={B1 + 34} stroke={INK} strokeWidth={5} />
        <Arrow x={160} y={990} />
        <Arrow x={380} y={990} />
      </g>
    );
    hand = <g transform={v}><Hand x={rcx + 36} y={B0 - 20} rot={-40} tool="dividers" t={t} sc={1.3} /></g>;
  }

  // ---------- TRAY: the sheet tilted from the authority's side, the answers drop in (s7 pov) ----------
  if (id === 's7') {
    const fTurn = F('s7_peak');
    const tilt = lerp(32, 25, EASE.inOut(u));
    const dropP = EASE.accel(clamp01((frame - (fTurn - sec(0.22))) / sec(0.22)));
    const bounce = frame > fTurn ? Math.exp(-(frame - fTurn) / 4) * Math.sin((frame - fTurn) / 1.6) * 8 : 0;
    const card = (txt: string, x0: number, w: number, rot: number, i: number) => {
      const dy = dropP * 160 + bounce * (i ? 0.7 : 1);
      return (
        <g key={txt} transform={`translate(${x0 + w / 2} ${400 + dy}) rotate(${rot})`}>
          <rect x={-w / 2 + 8} y={-52 + 10} width={w} height={108} fill="rgba(28,37,49,0.22)" rx={3} />
          <rect x={-w / 2} y={-52} width={w} height={108} fill={CREAM} stroke={INK} strokeWidth={2} rx={3} />
          <Txt x={0} y={20} t={txt} size={60} anchor="middle" />
        </g>
      );
    };
    layer = (
      <div style={{position: 'absolute', left: 0, top: 312, width: W, height: 978, background: '#4A3626'}}>
        <div style={{width: W, height: 808, transform: `perspective(1400px) rotateX(${tilt}deg)`, transformOrigin: '50% 100%'}}>
          <svg width={W} height={808} viewBox={`0 0 ${W} 808`}>
            <rect x={0} y={0} width={W} height={808} fill="#4A3626" />
            <rect x={40} y={10} width={1000} height={798} fill={PAPER} />
            <line x1={0} y1={130} x2={760} y2={130} stroke={INK} strokeWidth={5} />
            {[90, 280, 620].map((x) => <Arrow key={x} x={x} y={130} />)}
            <circle cx={460} cy={130} r={40} fill={GOLD} stroke={INK} strokeWidth={3} />
            <circle cx={460} cy={130} r={6} fill={INK} />
            <rect x={760} y={50} width={160} height={160} fill={PAPER} stroke={INK} strokeWidth={3} strokeDasharray="16 8" />
            <Txt x={840} y={156} t="2027" size={72} anchor="middle" />
            <polygon points="70,470 1010,470 980,640 100,640" fill="#CDBE97" stroke={INK} strokeWidth={2.5} />
            <polygon points="100,482 980,482 960,626 120,626" fill="#BFAE84" />
            {card('RESPONDENT', 130, 410, -2.5, 0)}
            {card('RESPONSE', 570, 330, 2, 1)}
            <polygon points="60,640 1020,640 1020,760 60,760" fill="#D9CBA6" stroke={INK} strokeWidth={2.5} />
            <Txt x={540} y={724} t="AUTHORITY" size={72} anchor="middle" font={MONO} weight={700} />
          </svg>
        </div>
      </div>
    );
  }

  // ---------- FIX: the date is a firm gold fix, the money segment still empty above (s8 close) ----------
  if (id === 's8') {
    const fDate = F('s8_peak');
    const fCourse = F('s8_course');
    const LY = 720;
    const st = k(fDate - sec(0.05), 0.14, EASE.decel);
    const ink = EASE.inOut(clamp01((frame - (fCourse - sec(0.1))) / sec(0.6)));
    const lineX = lerp(540, 1080, ink);
    const v8 = zoom(lerp(1.0, 1.06, EASE.inOut(u)), 520, 720);
    body = (
      <g transform={v8}>
        <rect x={-133} y={340} width={343} height={120} fill={GOLD} stroke={INK} strokeWidth={2} />
        <rect x={210} y={340} width={760} height={120} fill={PAPER} stroke={PHANTOM} strokeWidth={4} strokeDasharray="34 6 8 6 8 6" />
        <Txt x={590} y={420} t="$142.3 MILLION" size={52} anchor="middle" fill={GREY} />
        <rect x={970} y={620} width={150} height={200} fill={PAPER} stroke={INK} strokeWidth={3} strokeDasharray="16 8" />
        <path d="M 990 760 q 20 -30 40 0 t 40 0 t 40 0" fill="none" stroke={MAG} strokeWidth={5} />
        <line x1={0} y1={LY} x2={lineX} y2={LY} stroke={INK} strokeWidth={6} />
        {[120, 330].map((x) => <Arrow key={x} x={x} y={LY} s={1.3} />)}
        {ink > 0.6 && <Arrow x={760} y={LY} s={1.3} />}
        <circle cx={540} cy={LY} r={66} fill={GOLD} stroke={INK} strokeWidth={4} />
        <circle cx={540} cy={LY} r={84} fill="none" stroke={INK} strokeWidth={2} />
        <circle cx={540} cy={LY} r={9} fill={INK} />
        <g opacity={st} transform={zoom(lerp(1.4, 1, st), 510, 880)}>
          <Txt x={510} y={900} t="DECEMBER 22ND" size={90} anchor="middle" weight={700} ls={-4} />
        </g>
      </g>
    );
  }

  // ---------- OPTIONS: the pencil meets the empty segment (s9 insert), then leaders to rows 1 and 2 (s10 medium) ----------
  if (id === 's9') {
    const v = zoom(lerp(1.0, 1.09, EASE.inOut(u)), 490, 660);
    const fPen = F('s9_pen');
    const reach = EASE.inOut(clamp01((frame - (fPen - sec(0.7))) / sec(0.7)));
    const tx = lerp(900, 780, reach), ty = lerp(420, 560, reach);
    body = (
      <g transform={v}>
        <rect x={-62} y={560} width={262} height={200} fill={GOLD} stroke={INK} strokeWidth={2} />
        <rect x={200} y={560} width={580} height={200} fill={PAPER} stroke={PHANTOM} strokeWidth={5} strokeDasharray="40 8 10 8 10 8" />
        <Txt x={490} y={686} t="$142.3 MILLION" size={72} anchor="middle" fill={GREY} />
      </g>
    );
    hand = <g transform={v}><Hand x={tx} y={ty} rot={-38} tool="pencil" t={t} sc={2.0} /></g>;
  }
  if (id === 's10') {
    const v = zoom(lerp(1.0, 1.05, EASE.inOut(u)), 520, 700);
    const fP1 = F('s10_pen');
    const fP2 = F('s10_o2');
    const S0: [number, number] = [900, 450];
    const r1: [number, number] = [ROW_X + 11 * 33.6 + 24, 744];
    const r2: [number, number] = [ROW_X + 18 * 33.6 + 24, 884];
    const p1 = EASE.inOut(clamp01((frame - (fP1 - sec(0.38))) / sec(0.38)));
    const back = EASE.inOut(clamp01((frame - (fP2 - sec(0.75))) / sec(0.3)));
    const p2 = EASE.inOut(clamp01((frame - (fP2 - sec(0.38))) / sec(0.38)));
    let hx: number, hy: number;
    if (p1 < 1) [hx, hy] = leaderPoint(S0[0], S0[1], r1[0], r1[1], p1, 1010);
    else if (p2 <= 0) { hx = lerp(r1[0], S0[0], back); hy = lerp(r1[1], S0[1], back); }
    else [hx, hy] = leaderPoint(S0[0], S0[1], r2[0], r2[1], p2, 1010);
    const typed = (s: string, f0: number) => s.slice(0, Math.round(s.length * clamp01((frame - f0) / sec(0.3))));
    body = (
      <g transform={v}>
        <rect x={-130} y={380} width={320} height={140} fill={GOLD} stroke={INK} strokeWidth={2} />
        <rect x={190} y={380} width={710} height={140} fill={PAPER} stroke={PHANTOM} strokeWidth={4} strokeDasharray="34 6 8 6 8 6" />
        <Txt x={545} y={470} t="$142.3 MILLION" size={60} anchor="middle" fill={GREY} />
        <path d={leaderPath(S0[0], S0[1], r1[0], r1[1], 1010)} fill="none" stroke={GREY} strokeWidth={3} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - p1} />
        <path d={leaderPath(S0[0], S0[1], r2[0], r2[1], 1010)} fill="none" stroke={GREY} strokeWidth={3} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - p2} />
        <Txt x={ROW_X} y={760} t={typed('STATE MONEY', fP1 - sec(0.1))} size={56} font={MONO} />
        <Txt x={ROW_X} y={900} t={typed('USDA AND DOE LOANS', fP2 - sec(0.1))} size={56} font={MONO} />
      </g>
    );
    hand = <g transform={v}><Hand x={hx} y={hy} rot={22} tool="pencil" t={t} /></g>;
  }

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, background: PAPER}}>
      {layer}
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="brass" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#F2D58C" />
            <stop offset="0.45" stopColor="#C8963F" />
            <stop offset="1" stopColor="#7E5A22" />
          </linearGradient>
          <radialGradient id="v140lamp" cx="0.3" cy="0.15" r="0.9">
            <stop offset="0" stopColor="#FFFFFF" stopOpacity="0.10" />
            <stop offset="1" stopColor="#000000" stopOpacity="0.06" />
          </radialGradient>
        </defs>
        {body}
        {/* header row and the table below the square window stay bare paper */}
        <rect x={0} y={0} width={W} height={310} fill={PAPER} />
        <rect x={0} y={1270} width={W} height={H - 1270} fill={PAPER} />
        <Txt x={120} y={292} t="ILLUSTRATION" size={48} font={MONO} fill={GREY} weight={500} />
        <defs><clipPath id="v140table"><rect x={0} y={0} width={W} height={1290} /></clipPath></defs>
        <g clipPath="url(#v140table)">{hand}</g>
        <rect x={0} y={0} width={W} height={H} fill="url(#v140lamp)" />
        {/* each setup sits at its own distance from the table lamp: the setups of s2, s4, s6, s8 and s10 sit further from it, so each cut also changes the light */}
        {['s2', 's4', 's6', 's8', 's10'].includes(id) && <rect x={0} y={0} width={W} height={H} fill="#3A2A14" opacity={0.09} />}
      </svg>
    </div>
  );
};
export default V140Film;
