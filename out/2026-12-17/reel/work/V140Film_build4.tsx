import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt, sec, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {CHART} from './V140Chart';
import {ANCHORAGE, CABLE_CORE, CABLE_MID, CABLE_WAVY, COOK, KENAI} from './V140Data';
import {EV} from './V140Times';

// "The Corrected Chart", deck Reel No.140 (2026-12-17). One chart sheet of upper Cook Inlet drawn from the DEM in the
// house projection; the cable is drawn whole on every shot; money lives only on the dollar scale in the margin.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#F4EFE3';
const INK = '#1C2531';
const MAG = '#A81F7D';
const GOLD = '#FFC72C';
const PHANTOM = '#8A8D91';
const SEPIA = '#7A5A3A';
const FIX = '#8B8577';
const BRASS = '#B8893A';
const SERIF = "'Liberation Serif', 'DejaVu Serif', Georgia, serif";
const MONO = "'JetBrains Mono', 'DejaVu Sans Mono', monospace";

// dollar scale, hero geometry: x 80 to 1000 = $413 million
const SX0 = 80, SFED = 540, SSEC = 683, SX1 = 1000;

type V = {s: number; cx: number; cy: number; X: number; Y: number};
const tp = (v: V, x: number, y: number): [number, number] => [v.X + (x - v.cx) * v.s, v.Y + (y - v.cy) * v.s];
const gT = (v: V) => `translate(${v.X} ${v.Y}) scale(${v.s}) translate(${-v.cx} ${-v.cy})`;

const Txt: React.FC<{x: number; y: number; t: string; size?: number; fill?: string; anchor?: 'start' | 'middle' | 'end'; font?: string; o?: number; italic?: boolean; weight?: number; ls?: number}> =
  ({x, y, t, size = 38, fill = INK, anchor = 'start', font = MONO, o = 1, italic = false, weight = 500, ls = 0}) => (
    <text x={x} y={y} fontSize={size} fill={fill} textAnchor={anchor} fontFamily={font} opacity={o}
      fontStyle={italic ? 'italic' : 'normal'} fontWeight={weight} letterSpacing={ls}>{t}</text>
  );

// a chip of paper behind a label so it reads over relief
const Chip: React.FC<{x: number; y: number; t: string; size?: number; anchor?: 'start' | 'middle' | 'end'; o?: number; fill?: string; bg?: string; font?: string; italic?: boolean}> =
  ({x, y, t, size = 36, anchor = 'start', o = 1, fill = INK, bg = 'rgba(244,239,227,0.88)', font = MONO, italic = false}) => {
    const w = t.length * size * (font === MONO ? 0.6 : 0.46) + 28;
    const bx = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w + 14 : x - 14;
    return (
      <g opacity={o}>
        <rect x={bx} y={y - size * 0.95} width={w} height={size * 1.3} rx={6} fill={bg} />
        <Txt x={x} y={y} t={t} size={size} anchor={anchor} fill={fill} font={font} italic={italic} />
      </g>
    );
  };

const Chart: React.FC<{v: V; glow?: number; labels?: boolean; cookO?: number; ink?: number; anc?: boolean}> = ({v, glow = 0, labels = true, cookO = 1, ink = 1, anc = true}) => {
  const [ax, ay] = tp(v, ANCHORAGE[0], ANCHORAGE[1]);
  const [kx, ky] = tp(v, KENAI[0], KENAI[1]);
  const [cx, cy] = tp(v, COOK[0], COOK[1]);
  return (
    <>
      <g transform={gT(v)}>
        <image href={CHART.src} x={CHART.x0} y={CHART.y0} width={CHART.w} height={CHART.h} preserveAspectRatio="none" />
        {glow > 0 && <path d={CABLE_CORE} fill="none" stroke={MAG} strokeOpacity={0.28 * glow} strokeWidth={16} strokeLinecap="round" />}
        <path d={CABLE_WAVY} fill="none" stroke={MAG} strokeWidth={2.6 + 0.8 * glow} strokeLinejoin="round" opacity={ink} />
      </g>
      {labels && (
        <>
          {anc && <circle cx={ax} cy={ay} r={7} fill={INK} />}
          {anc && <Chip x={ax + 4} y={ay + 64} t="ANCHORAGE" anchor="end" />}
          <circle cx={kx} cy={ky} r={7} fill={INK} />
          <Chip x={kx + 18} y={ky + 13} t="KENAI" />
        </>
      )}
      {cookO > 0 && <Txt x={cx} y={cy} t="Cook Inlet" size={60} font={SERIF} italic anchor="middle" fill="#2E5A75" o={cookO} weight={400} />}
    </>
  );
};

// the brass dividers: hinge at (hx, hy), points spread `span` px apart, centred on hx
const Dividers: React.FC<{hx: number; hy: number; py: number; span: number; o?: number}> = ({hx, hy, py, span, o = 1}) => {
  const lx = hx - span / 2, rx = hx + span / 2;
  const leg = (px: number, k: string) => {
    const dx = px - hx, dy = py - hy, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
    const w0 = 9, w1 = 4;
    const sx = hx + dx * 0.86, sy = hy + dy * 0.86;
    return (
      <g key={k}>
        <polygon points={`${hx + nx * w0},${hy + ny * w0} ${sx + nx * w1},${sy + ny * w1} ${sx - nx * w1},${sy - ny * w1} ${hx - nx * w0},${hy - ny * w0}`} fill="url(#brass)" stroke="#6E4E1C" strokeWidth={1.2} />
        <polygon points={`${sx + nx * 3},${sy + ny * 3} ${px},${py} ${sx - nx * 3},${sy - ny * 3}`} fill="#9AA3AD" stroke="#4A525B" strokeWidth={1} />
      </g>
    );
  };
  return (
    <g opacity={o}>
      <ellipse cx={lx + 6} cy={py + 4} rx={10} ry={3} fill="rgba(28,37,49,0.25)" />
      <ellipse cx={rx + 6} cy={py + 4} rx={10} ry={3} fill="rgba(28,37,49,0.25)" />
      {leg(lx, 'l')}
      {leg(rx, 'r')}
      <circle cx={hx} cy={hy} r={17} fill="url(#brass)" stroke="#6E4E1C" strokeWidth={1.5} />
      <circle cx={hx} cy={hy} r={6} fill="#E9C97A" stroke="#6E4E1C" strokeWidth={1} />
      <rect x={hx - 4} y={hy - 46} width={8} height={30} rx={3} fill="url(#brass)" stroke="#6E4E1C" strokeWidth={1} />
    </g>
  );
};

// the dollar scale (hero geometry), phantom always drawn: it is a fixed reference, nothing changes state
const Scale: React.FC<{y: number; h: number; glint?: number}> = ({y, h, glint = 0}) => (
  <g>
    <rect x={SX0} y={y} width={SFED - SX0} height={h} fill={INK} />
    <rect x={SFED} y={y} width={SSEC - SFED} height={h} fill={GOLD} stroke={INK} strokeWidth={2} />
    <rect x={SSEC} y={y} width={SX1 - SSEC} height={h} fill={PAPER} stroke={PHANTOM} strokeWidth={3} strokeDasharray="30 5 6 5 6 5" />
    {glint > 0 && <rect x={SSEC + 3} y={y + 3} width={(SX1 - SSEC - 6)} height={h - 6} fill="none" stroke={MAG} strokeOpacity={0.0} />}
    {[SX0, SFED, SSEC, SX1].map((x) => <line key={x} x1={x} y1={y + h} x2={x} y2={y + h + 14} stroke={INK} strokeWidth={2} />)}
  </g>
);

const Compass: React.FC<{rot: number}> = ({rot}) => {
  const cx = 540, cy = 1610, r = 190;
  const ticks = Array.from({length: 72}, (_, i) => i);
  return (
    <g opacity={0.9}>
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={INK} strokeOpacity={0.35} strokeWidth={2} />
      <circle cx={cx} cy={cy} r={r - 26} fill="none" stroke={INK} strokeOpacity={0.25} strokeWidth={1.5} />
      <g transform={`rotate(${rot} ${cx} ${cy})`}>
        {ticks.map((i) => {
          const a = (i * 5 * Math.PI) / 180, l = i % 6 === 0 ? 22 : 10;
          return <line key={i} x1={cx + Math.sin(a) * r} y1={cy - Math.cos(a) * r} x2={cx + Math.sin(a) * (r - l)} y2={cy - Math.cos(a) * (r - l)} stroke={INK} strokeOpacity={0.4} strokeWidth={1.5} />;
        })}
      </g>
      <polygon points={`${cx},${cy - r + 30} ${cx + 18},${cy} ${cx},${cy + r - 30} ${cx - 18},${cy}`} fill={INK} fillOpacity={0.18} />
      <polygon points={`${cx - r + 30},${cy} ${cx},${cy - 14} ${cx + r - 30},${cy} ${cx},${cy + 14}`} fill={INK} fillOpacity={0.12} />
      <polygon points={`${cx},${cy - r - 46} ${cx + 9},${cy - r - 24} ${cx + 30},${cy - r - 24} ${cx + 13},${cy - r - 10} ${cx + 19},${cy - r + 12} ${cx},${cy - r - 2} ${cx - 19},${cy - r + 12} ${cx - 13},${cy - r - 10} ${cx - 30},${cy - r - 24} ${cx - 9},${cy - r - 24}`}
        fill={GOLD} stroke={INK} strokeWidth={2} />
    </g>
  );
};

// a scalloped revision cloud round a rect, drawn by `p`
const cloudPath = (x: number, y: number, w: number, h: number) => {
  const pts: string[] = [];
  const r = 22;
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

const V140Film: React.FC<Props> = ({film, shot, frame}) => {
  const F = (key: string) => {
    const e = EV[key];
    return resolveAt({line: e.line, word: e.word, occurrence: e.occurrence, offset_s: e.offset_s} as any, film.timing);
  };
  const k = (f0: number, d = 0.35, ease = EASE.standard) => ease(clamp01((frame - f0) / sec(d)));
  const sp = (f0: number, d = 0.5) => settle(clamp01((frame - f0) / sec(d)));
  const u = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const t = frame / FPS;
  const id = shot.shot_id;
  let body: React.ReactNode = null;

  // ---------- SCALE composition: frame 0 and the payoff (s1, s9 insert, s10) ----------
  if (id === 's1' || id === 's9' || id === 's10') {
    const BY = 590, BH = 80;
    const strip: V = {s: 0.74, cx: CABLE_MID[0] + 30, cy: CABLE_MID[1] - 10, X: 540, Y: 265};
    const fNeed = F('s1_need');
    const fDiv = F('s1_div');
    const fAea = F('s1_aea');
    const fMore = F('s1_more');
    const s1 = id === 's1';
    const spanK = s1 ? sp(fDiv - sec(0.3), 0.55) : 1;
    const span = lerp(110, SX1 - SSEC, spanK);
    const needO = s1 ? k(fNeed, 0.18, EASE.decel) : 1;
    const needS = s1 ? lerp(1.25, 1, k(fNeed, 0.22, EASE.decel)) : 1;
    const aeaO = s1 ? k(fAea, 0.3) : 1;
    const moreO = s1 ? k(fMore, 0.3) : 1;
    // list
    const rowsOn = id !== 's1';
    const fOpt = id === 's9' ? F('s9_peak') : -1e9;
    const rows = [
      {t: 'STATE CAPITAL APPROPRIATIONS', f: id === 's9' ? F('s9_o1') : -1e9},
      {t: 'USDA AND DOE LOAN PROGRAMS', f: id === 's9' ? F('s9_o2') : -1e9},
      {t: 'AEA BONDING AUTHORITY', f: id === 's10' ? F('s10_peak') : 1e9},
      {t: 'GENERAL OBLIGATION BONDS', f: id === 's10' ? F('s10_o4') : 1e9},
    ];
    const LX = 330;
    const listHdrO = rowsOn ? k(fOpt, 0.3) : 0;
    const view: V = id === 's9'
      ? {s: lerp(1.42, 1.48, EASE.inOut(u)), cx: 655, cy: 830, X: 540, Y: 640}
      : {s: s1 ? lerp(1.0, 1.025, EASE.inOut(u)) : 1, cx: 540, cy: 640, X: 540, Y: 640};
    const strO = 1;
    body = (
      <g transform={gT(view)}>
        {/* chart strip: the whole cable on upper Cook Inlet */}
        <defs>
          <clipPath id="strip"><rect x={60} y={110} width={960} height={320} rx={4} /></clipPath>
        </defs>
        <g clipPath="url(#strip)" opacity={strO}>
          <Chart v={strip} labels={false} cookO={0} />
        </g>
        <rect x={60} y={110} width={960} height={320} fill="none" stroke={INK} strokeWidth={2} />
        <rect x={52} y={102} width={976} height={336} fill="none" stroke={INK} strokeOpacity={0.4} strokeWidth={1} />
        {/* the scale */}
        <Txt x={SX0} y={BY - 22} t="DOLLAR SCALE" size={28} fill={FIX} />
        <Txt x={SSEC - 8} y={BY - 54} t="$64.2 MILLION" size={34} anchor="end" />
        <Txt x={SSEC - 8} y={BY - 16} t="SECURED" size={34} anchor="end" fill="#6E5A12" />
        <g opacity={aeaO}>
          <line x1={SFED} y1={BY - 108} x2={SX1} y2={BY - 108} stroke={INK} strokeWidth={2} />
          <line x1={SFED} y1={BY - 108} x2={SFED} y2={BY - 96} stroke={INK} strokeWidth={2} />
          <line x1={SX1} y1={BY - 108} x2={SX1} y2={BY - 96} stroke={INK} strokeWidth={2} />
          <Txt x={SX1} y={BY - 120} t="AEA COST SHARE" size={32} anchor="end" />
        </g>
        <Scale y={BY} h={BH} />
        <Txt x={SX0 + 20} y={BY + 38} t="$206.5 MILLION" size={32} fill={PAPER} />
        <Txt x={SX0 + 20} y={BY + 68} t="FEDERAL" size={24} fill="#C9CED6" />
        {/* dimension line under the empty segment */}
        <g opacity={needO}>
          <line x1={SSEC} y1={BY + BH + 26} x2={SX1} y2={BY + BH + 26} stroke={INK} strokeWidth={2} />
          <polygon points={`${SSEC},${BY + BH + 26} ${SSEC + 14},${BY + BH + 20} ${SSEC + 14},${BY + BH + 32}`} fill={INK} />
          <polygon points={`${SX1},${BY + BH + 26} ${SX1 - 14},${BY + BH + 20} ${SX1 - 14},${BY + BH + 32}`} fill={INK} />
          <g transform={`translate(${SX1} ${BY + BH + 108}) scale(${needS}) translate(${-SX1} ${-(BY + BH + 108)})`}>
            <Txt x={SX1} y={BY + BH + 108} t="$142.3 MILLION" size={78} font={SERIF} anchor="end" weight={400} />
          </g>
        </g>
        <Txt x={SX1} y={BY + BH + 150} t="STILL TO BE FOUND" size={34} anchor="end" fill="#55595E" o={moreO} />
        {/* the authority's dividers measure the empty segment */}
        {s1 && <Dividers hx={(SSEC + SX1) / 2 + (1 - spanK) * 40} hy={BY - 70} py={BY} span={span} />}
        {/* the list's ruled rows wait on the sheet from frame 0 */}
        {[0, 1, 2, 3].map((i) => <line key={i} x1={LX + 6} y1={BY + BH + 274 + i * 48} x2={LX + 640} y2={BY + BH + 274 + i * 48} stroke={INK} strokeOpacity={0.12} strokeWidth={1.5} />)}
        {/* the open list of options */}
        {rowsOn && (
          <g>
            <g opacity={listHdrO}>
              <path d={`M ${(SSEC + SX1) / 2} ${BY + BH + 166} L ${(SSEC + SX1) / 2} ${BY + BH + 178} L ${LX - 20} ${BY + BH + 178} L ${LX - 20} ${BY + BH + 430}`} fill="none" stroke={INK} strokeWidth={2} />
              <Txt x={LX} y={BY + BH + 212} t="OPTIONS INCLUDE" size={34} fill={FIX} />
            </g>
            {rows.map((r, i) => {
              const ry = BY + BH + 262 + i * 48;
              const n = Math.round(r.t.length * clamp01((frame - r.f) / sec(0.32)));
              return (
                <g key={i}>
                  <line x1={LX - 20} y1={ry - 12} x2={LX - 4} y2={ry - 12} stroke={INK} strokeWidth={2} opacity={n > 0 ? 1 : 0} />
                  <Txt x={LX + 6} y={ry} t={r.t.slice(0, n)} size={36} />
                </g>
              );
            })}
            <line x1={LX + 6} y1={BY + BH + 440} x2={LX + 640} y2={BY + BH + 440} stroke={PHANTOM} strokeWidth={2.5} strokeDasharray="30 5 6 5 6 5"
              opacity={id === 's10' ? k(F('s10_o4') + sec(0.3), 0.3) : 0} />
          </g>
        )}
      </g>
    );
  }

  // ---------- CHART composition (s2 wide overhead, s7 pushed in with the answer cards) ----------
  if (id === 's2' || id === 's7') {
    const s2 = id === 's2';
    const v: V = s2
      ? {s: lerp(1.0, 1.05, EASE.inOut(u)), cx: 560, cy: 560, X: 540, Y: 560}
      : {s: lerp(1.15, 1.32, EASE.inOut(u)), cx: CABLE_MID[0] + 120, cy: CABLE_MID[1], X: 540, Y: 560};
    const glow = s2 ? k(F('s2_peak') - sec(0.05), 0.3) * (0.75 + 0.25 * Math.sin((frame - F('s2_peak')) / 5)) : 0.0;
    const cookO = s2 ? k(F('s2_cook'), 0.3) : 1;
    const card = (txt: string, f0: number, x0: number, y0: number, x1: number, y1: number, rot: number) => {
      const p = EASE.decel(clamp01((frame - f0) / sec(0.55)));
      const x = lerp(x0, x1, p), y = lerp(y0, y1, p);
      const w = txt.length * 30 * 0.6 + 56;
      return (
        <g transform={`translate(${x} ${y}) rotate(${lerp(rot * 2.5, rot, p)})`}>
          <rect x={-w / 2 + 6} y={-42 + 8} width={w} height={92} fill="rgba(28,37,49,0.22)" rx={4} />
          <rect x={-w / 2} y={-42} width={w} height={92} fill="#FFFDF6" stroke={INK} strokeWidth={1.5} rx={3} />
          <path d={`M ${w / 2 - 24} -42 L ${w / 2} -18`} stroke={INK} strokeWidth={1.5} />
          <Txt x={0} y={-4} t="ANSWER" size={22} fill={FIX} anchor="middle" />
          <Txt x={0} y={32} t={txt} size={30} anchor="middle" />
        </g>
      );
    };
    body = (
      <>
        <defs>
          <clipPath id="win"><rect x={0} y={90} width={W} height={950} /></clipPath>
        </defs>
        <g clipPath="url(#win)">
          <Chart v={v} glow={glow} cookO={cookO} anc={s2} />
          {!s2 && card('CABLE SUPPLIER', F('s7_sup') - sec(0.25), 1300, 300, 830, 520, -6)}
          {!s2 && card('INSTALLER', F('s7_peak') - sec(0.4), 1300, 980, 840, 760, 5)}
        </g>
        <line x1={0} y1={1040} x2={W} y2={1040} stroke={INK} strokeWidth={2} />
        <Chip x={40} y={136} t="SCHEMATIC ROUTE, NOT AS SURVEYED" size={26} o={0.95} />
        {/* the standard dollar scale in the margin */}
        <g transform="translate(120 1060) scale(0.913 0.25) translate(-80 0)">
          <Scale y={0} h={64} />
        </g>
      </>
    );
  }

  // ---------- SLIP composition: the governor's December 15th capital list (s3 insert, s4 medium) ----------
  if (id === 's3' || id === 's4') {
    const s3 = id === 's3';
    const fLand = F('s3_peak');
    const drop = s3 ? 1 - EASE.decel(clamp01((frame - (fLand - sec(0.18))) / sec(0.2))) : 0;
    const v: V = s3 ? {s: lerp(1.08, 1.13, EASE.inOut(u)), cx: 540, cy: 850, X: 540, Y: 830} : {s: lerp(1.02, 0.96, EASE.inOut(u)), cx: 540, cy: 850, X: 540, Y: 850};
    const SLX = 110, SLY = 600, SLW = 860, SLH = 500;
    const fRows = s3 ? F('s3_rows') : -1e9;
    const fTwo = s3 ? F('s3_two') : -1e9;
    const typed = (txt: string, f0: number) => txt.slice(0, Math.round(txt.length * clamp01((frame - f0) / sec(0.4))));
    const hl1 = clamp01((frame - fTwo) / sec(0.22));
    const hl2 = clamp01((frame - fTwo - sec(0.22)) / sec(0.28));
    const fNone = s3 ? 1e9 : F('s4_peak');
    const cl = clamp01((frame - fNone + sec(0.1)) / sec(0.5));
    const clO = clamp01((frame - fNone - sec(0.25)) / sec(0.25));
    const row = (y: number) => SLY + y;
    const cpath = cloudPath(SLX + 40, row(388), SLW - 80, 96);
    body = (
      <>
        <Chart v={{s: 1, cx: 430, cy: 560, X: 540, Y: 370}} labels={false} cookO={0} />
        <rect x={0} y={0} width={W} height={H} fill={PAPER} opacity={0.22} />
        <path d={CABLE_WAVY} transform="translate(110 -190)" fill="none" stroke={MAG} strokeWidth={2.6} />
        <g transform={gT(v)}>
          <g transform={`translate(0 ${-drop * 900}) rotate(-1.6 ${SLX + SLW / 2} ${SLY + SLH / 2})`}>
            <rect x={SLX + 10} y={SLY + 16} width={SLW} height={SLH} fill="rgba(28,37,49,0.20)" rx={3} />
            <rect x={SLX + 3} y={SLY + 5} width={SLW} height={SLH} fill="rgba(28,37,49,0.12)" rx={3} />
            <rect x={SLX} y={SLY} width={SLW} height={SLH} fill="#FFFDF6" stroke="#CFC6B0" strokeWidth={1.5} rx={3} />
            <Txt x={SLX + 40} y={row(70)} t="FY2028 PROPOSED CAPITAL PROJECTS" size={32} fill="#55595E" />
            <line x1={SLX + 40} y1={row(96)} x2={SLX + SLW - 40} y2={row(96)} stroke={INK} strokeWidth={2} />
            <Txt x={SLX + 40} y={row(166)} t={typed('ALASKA ENERGY AUTHORITY', fRows)} size={38} weight={700} />
            <rect x={SLX + 30} y={row(206)} width={(SLW - 60) * hl1} height={58} fill={GOLD} stroke={INK} strokeWidth={hl1 > 0 ? 1.5 : 0} />
            <rect x={SLX + 30} y={row(286)} width={(SLW - 60) * hl2} height={58} fill={GOLD} stroke={INK} strokeWidth={hl2 > 0 ? 1.5 : 0} />
            <Txt x={SLX + 50} y={row(248)} t={typed('BULK FUEL UPGRADES', fRows + sec(0.25))} size={36} />
            <Txt x={SLX + 50} y={row(328)} t={typed('ROUND 19 RENEWABLE ENERGY GRANTS', fRows + sec(0.45))} size={36} />
            <line x1={SLX + 50} y1={row(468)} x2={SLX + SLW - 50} y2={row(468)} stroke={PHANTOM} strokeWidth={2} strokeDasharray="10 8" />
            {!s3 && <path d={cpath} fill="none" stroke={SEPIA} strokeWidth={4} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - cl} />}
            {!s3 && <Txt x={SLX + SLW / 2} y={row(450)} t="NO CIPLINK LINE" size={40} anchor="middle" fill={SEPIA} o={clO} weight={700} />}
          </g>
        </g>
      </>
    );
  }

  // ---------- PLOT composition: the authority plots procurement past the empty segment (s5) ----------
  if (id === 's5') {
    const dx = lerp(30, -30, EASE.inOut(u));
    const fRule = F('s5_rule');
    const fPen = F('s5_pen');
    const fProc = F('s5_proc');
    const ruleIn = EASE.decel(clamp01((frame - fRule + sec(0.2)) / sec(0.3)));
    const lineX = lerp(250, 860, EASE.inOut(clamp01((frame - (fPen - sec(0.55))) / sec(0.7)))) + Math.min(80, Math.max(0, frame - fPen) * 0.9);
    const BY = 330, BH = 70;
    const LY = 560;
    const arrows: number[] = [];
    for (let x = 220; x < lineX - 40; x += 200) arrows.push(x);
    const cv: V = {s: 0.62, cx: CABLE_MID[0] + 40, cy: CABLE_MID[1], X: 540 + dx * 0.4, Y: 905};
    body = (
      <>
        <defs><clipPath id="plotwin"><rect x={60} y={740} width={960} height={350} /></clipPath></defs>
        <g clipPath="url(#plotwin)"><Chart v={cv} labels={false} cookO={0} /></g>
        <rect x={60} y={740} width={960} height={350} fill="none" stroke={INK} strokeWidth={2} />
        <g transform={`translate(${dx} 0)`}>
          <Txt x={SX0} y={BY - 22} t="DOLLAR SCALE" size={28} fill={FIX} />
          <Scale y={BY} h={BH} />
          <Txt x={SX1} y={BY + BH + 52} t="$142.3 MILLION" size={36} anchor="end" fill="#55595E" />
          {/* course line */}
          <circle cx={120} cy={LY} r={16} fill="none" stroke={INK} strokeWidth={3} />
          <circle cx={120} cy={LY} r={4} fill={INK} />
          <line x1={136} y1={LY} x2={lineX} y2={LY} stroke={INK} strokeWidth={4} />
          {arrows.map((x) => <polygon key={x} points={`${x + 18},${LY} ${x},${LY - 10} ${x},${LY + 10}`} fill={INK} />)}
          <Txt x={170} y={LY - 30} t="PROCUREMENT" size={40} o={k(fProc, 0.3)} />
          {/* the parallel rule with the authority's mark, and its pencil */}
          <g transform={`translate(0 ${(1 - ruleIn) * -240})`} opacity={ruleIn}>
            <rect x={150} y={LY + 22} width={760} height={86} fill="rgba(200,220,228,0.55)" stroke="#5E7480" strokeWidth={2} rx={4} />
            <rect x={150} y={LY + 52} width={760} height={22} fill="url(#brass)" opacity={0.9} />
            <Txt x={180} y={LY + 98} t="AEA" size={34} weight={700} fill="#2E3D48" />
          </g>
          <g transform={`translate(${lineX} ${LY}) rotate(-35)`}>
            <polygon points="0,0 16,-9 16,9" fill="#2A2A2A" />
            <rect x={16} y={-9} width={30} height={18} fill="#E8C9A0" />
            <rect x={46} y={-9} width={190} height={18} fill={BRASS} stroke="#6E4E1C" strokeWidth={1} />
          </g>
        </g>
      </>
    );
  }

  // ---------- SLOT composition: a cable plant slot in 2027, clamped as an aim (s6) ----------
  if (id === 's6') {
    const s = lerp(1.0, 1.05, EASE.inOut(u));
    const fAim = F('s6_aim');
    const fClamp = F('s6_clamp');
    const fCap = F('s6_cap');
    const fYr = F('s6_yr');
    const c = sp(fClamp - sec(0.12), 0.45);
    const BX0 = 80, BX1 = 1000, BY0 = 470, BY1 = 850, CY = (BY0 + BY1) / 2;
    const SX = 360, SW = 360;
    const coil: string[] = [];
    for (let i = 0; i <= 560; i++) {
      const a = i * 0.11 + t * 0.6, r = 30 + i * 0.22;
      coil.push(`${(540 + Math.cos(a) * r).toFixed(1)},${(CY + Math.sin(a) * r * 0.62).toFixed(1)}`);
    }
    const yrK = k(fYr, 0.2, EASE.decel);
    const iv: V = {s: 0.34, cx: CABLE_MID[0] + 120, cy: CABLE_MID[1] - 30, X: 230, Y: 215};
    body = (
      <>
        <defs><clipPath id="inset"><rect x={60} y={110} width={340} height={210} /></clipPath></defs>
        <g clipPath="url(#inset)"><Chart v={iv} labels={false} cookO={0} /></g>
        <rect x={60} y={110} width={340} height={210} fill="none" stroke={INK} strokeWidth={2} />
        <g transform={`translate(540 ${CY}) scale(${s}) translate(-540 ${-CY})`}>
          <defs>
            <pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <line x1={0} y1={0} x2={0} y2={14} stroke={INK} strokeOpacity={0.16} strokeWidth={4} />
            </pattern>
          </defs>
          <rect x={BX0} y={BY0} width={BX1 - BX0} height={BY1 - BY0} fill="url(#hatch)" stroke={INK} strokeOpacity={0.5} strokeWidth={2} />
          <rect x={SX} y={BY0 + 6} width={SW} height={BY1 - BY0 - 12} fill={PAPER} stroke={INK} strokeWidth={3} strokeDasharray="22 10" />
          <polyline points={coil.join(' ')} fill="none" stroke={MAG} strokeWidth={5} strokeLinejoin="round" />
          <circle cx={540} cy={CY} r={22} fill={PAPER} stroke={INK} strokeWidth={2} />
          {[-1, 1].map((sd) => {
            const x = sd < 0 ? SX - 8 - (1 - c) * 90 : SX + SW + 8 + (1 - c) * 90;
            return (
              <g key={sd} transform={`translate(${x} ${CY}) scale(${sd} 1)`}>
                <path d="M 0 -200 L -40 -200 L -40 200 L 0 200" fill="none" stroke="#6E4E1C" strokeWidth={22} />
                <path d="M 0 -200 L -40 -200 L -40 200 L 0 200" fill="none" stroke="url(#brass)" strokeWidth={16} />
              </g>
            );
          })}
          <g opacity={k(fAim, 0.3)}>
            <path d={`M ${SX + SW / 2 - 24} ${BY0 - 60} A 24 24 0 0 1 ${SX + SW / 2 + 24} ${BY0 - 60}`} fill="none" stroke={INK} strokeWidth={3} />
            <line x1={SX + SW / 2 - 32} y1={BY0 - 60} x2={SX + SW / 2 + 32} y2={BY0 - 60} stroke={INK} strokeWidth={3} />
            <Txt x={SX + SW / 2 + 50} y={BY0 - 48} t="AEA'S AIM" size={40} />
          </g>
          <Txt x={BX0} y={BY1 + 64} t="SUBMARINE CABLE MANUFACTURING" size={36} o={k(fCap, 0.3)} />
          <Txt x={BX0} y={BY1 + 110} t="CAPACITY" size={36} o={k(fCap, 0.3)} />
          <g transform={`translate(${BX1} ${BY1 + 200}) scale(${lerp(1.3, 1, yrK)}) translate(${-BX1} ${-(BY1 + 200)})`}>
            <Txt x={BX1} y={BY1 + 200} t="2027" size={120} font={SERIF} anchor="end" o={yrK} weight={400} />
          </g>
        </g>
      </>
    );
  }

  // ---------- FIX composition: the answers land and the date is a firm gold fix (s8) ----------
  if (id === 's8') {
    const fTray = F('s8_tray');
    const fDate = F('s8_peak');
    const fEoi = F('s8_eoi');
    const fRfp = F('s8_rfp');
    const LY = 640;
    const drop = (f0: number, i: number) => {
      const p = EASE.accel(clamp01((frame - f0 + sec(0.3)) / sec(0.3)));
      return {y: lerp(560, 850 + i * 14, p), o: p > 0.995 ? 0.0 : 1};
    };
    const cardA = drop(fTray, 0), cardB = drop(fTray + sec(0.12), 1);
    const st = k(fDate, 0.14, EASE.decel);
    const inTray = frame >= fTray;
    const cv: V = {s: lerp(0.7, 0.74, EASE.inOut(u)), cx: CABLE_MID[0] + 60, cy: CABLE_MID[1], X: 540, Y: 330};
    body = (
      <>
        <defs><clipPath id="fixwin"><rect x={60} y={110} width={960} height={420} /></clipPath></defs>
        <g clipPath="url(#fixwin)"><Chart v={cv} labels={false} cookO={0} /></g>
        <rect x={60} y={110} width={960} height={420} fill="none" stroke={INK} strokeWidth={2} />
        {/* course line with the gold fix */}
        <line x1={0} y1={LY} x2={W} y2={LY} stroke={INK} strokeWidth={4} />
        {[120, 330, 960].map((x) => <polygon key={x} points={`${x + 18},${LY} ${x},${LY - 10} ${x},${LY + 10}`} fill={INK} />)}
        <circle cx={700} cy={LY} r={44} fill={GOLD} stroke={INK} strokeWidth={3} />
        <circle cx={700} cy={LY} r={7} fill={INK} />
        <g opacity={st} transform={`translate(700 ${LY + 110}) scale(${lerp(1.4, 1, st)}) translate(-700 ${-(LY + 110)})`}>
          <Txt x={700} y={LY + 110} t="DECEMBER 22ND" size={56} anchor="middle" weight={700} />
        </g>
        {[{c: cardA, t: 'CABLE SUPPLIER', r: -4}, {c: cardB, t: 'INSTALLER', r: 3}].map((x, i) => (
          <g key={i} transform={`translate(${250 + i * 20} ${x.c.y}) rotate(${x.r})`} opacity={x.c.o}>
            <rect x={-150} y={-46} width={300} height={92} fill="#FFFDF6" stroke={INK} strokeWidth={1.5} rx={3} />
            <Txt x={0} y={12} t={x.t} size={28} anchor="middle" />
          </g>
        ))}
        <g>
          <polygon points="70,880 450,880 414,1040 106,1040" fill="#D9CBA6" stroke={INK} strokeWidth={2.5} />
          {inTray && <rect x={120} y={850} width={260} height={34} fill="#FFFDF6" stroke={INK} strokeWidth={1.5} transform="rotate(-2 250 867)" />}
          {inTray && <rect x={140} y={842} width={240} height={30} fill="#FFFDF6" stroke={INK} strokeWidth={1.5} transform="rotate(3 260 857)" />}
          <polygon points="60,880 460,880 460,896 60,896" fill="#B9A57A" stroke={INK} strokeWidth={2} />
          <Txt x={260} y={995} t="AEA" size={50} anchor="middle" weight={700} />
        </g>
        <Txt x={520} y={880} t="EXPRESSION" size={40} o={k(fEoi, 0.3)} />
        <Txt x={520} y={928} t="OF INTEREST" size={40} o={k(fEoi, 0.3)} />
        <Txt x={520} y={1030} t="THEN A LIMITED RFP" size={40} o={k(fRfp, 0.3)} fill="#55595E" />
      </>
    );
  }

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, background: PAPER}}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="brass" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#F2D58C" />
            <stop offset="0.45" stopColor="#C8963F" />
            <stop offset="1" stopColor="#7E5A22" />
          </linearGradient>
          <radialGradient id="lamp" cx="0.3" cy="0.15" r="0.9">
            <stop offset="0" stopColor="#FFFFFF" stopOpacity="0.10" />
            <stop offset="1" stopColor="#000000" stopOpacity="0.06" />
          </radialGradient>
        </defs>
        {body}
        <rect x={0} y={1290} width={W} height={H - 1290} fill={PAPER} />
        {/* the chart sheet continues below the square window: the whole inlet, drifting under the table lamp */}
        <defs><clipPath id="low"><rect x={0} y={1310} width={W} height={H - 1310} /></clipPath></defs>
        <g clipPath="url(#low)">
          <Chart v={{s: 1.0, cx: 500 + 100 * Math.sin(t * 0.45), cy: 600 + 40 * Math.cos(t * 0.33), X: 540, Y: 1615}} labels={false} cookO={1} />
        </g>
        <line x1={0} y1={1310} x2={W} y2={1310} stroke={INK} strokeWidth={2} />
        <Txt x={80} y={1278} t="alaskaaihq.com" size={22} fill={FIX} weight={400} />
        <rect x={0} y={0} width={W} height={H} fill="url(#lamp)" />
      </svg>
    </div>
  );
};
export default V140Film;
