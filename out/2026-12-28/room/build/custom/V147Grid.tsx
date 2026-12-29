import React from 'react';
import {EASE, W, H, clamp01, resolveAt, sec, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World} from '../World';
import type {RScene} from '../World';
import {SERIF} from '../props/props';
import {SETS} from '../sets/sets';
import {AK_GEO_PATH, akProject, akHeight} from '../../lib/akgeo';

// No.147, round room rebuild. Every text box sits inside x 120 to 900, y 240 to 1110, at 48 px or more.
// Pages never sway. Live motion lives in the aurora and snow on the navy board below the action.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const NAVY0 = '#0B1B3A';
const NAVY1 = '#16294F';
const INKC = '#0A1426';
const PAPER = '#F4F1EA';
const GOLD = '#FFC72C';
const WHITE = '#F4F8FF';
const MUTED = '#B8C7DA';
const RED = '#C0392B';
const SANS = "'Space Grotesk', 'JetBrains Mono', sans-serif";

// gazetteer points (assets/geo/ak-gazetteer.json, USGS GNIS)
const WILLOW: [number, number] = [-150.0375, 61.7472222];
const HEALY: [number, number] = [-148.9661111, 63.8569444];

const ramp = (f: number, a: number, d: number) => clamp01((f - a) / Math.max(1, d));
const T = (film: FilmData) => (line: string, word: string, off = 0) => resolveAt({line, word, offset_s: off}, film.timing);

const SKY = (f: number) =>
  `M0 ${1330 + Math.sin(f / 90) * 2} L90 1300 L170 1318 L260 1262 L330 1290 L420 1236 L470 1250 L560 1188 L610 1214 L680 1240 L760 1226 L850 1270 L930 1258 L1010 1290 L1080 1282 L1080 1920 L0 1920 Z`;

const Board: React.FC<{f: number}> = ({f}) => (
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    <defs>
      <linearGradient id="v147bg" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={NAVY0} />
        <stop offset="0.62" stopColor={NAVY1} />
        <stop offset="1" stopColor="#1E3560" />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={W} height={H} fill="url(#v147bg)" />
    {[0, 1, 2].map((i) => {
      const ph = f / (22 + i * 7) + i * 2.1;
      const yb = 1180 + i * 40;
      let d = `M0 ${yb + 40 * Math.sin(ph)}`;
      for (let x = 60; x <= 1080; x += 60) d += ` L${x} ${yb + 46 * Math.sin(ph + x / (170 + i * 40)) + 18 * Math.sin(ph * 1.7 + x / 90)}`;
      return <path key={i} d={d} stroke={i === 1 ? '#7BE0A0' : '#5FC7B8'} strokeWidth={60 + 30 * Math.sin(ph * 1.3)} fill="none" opacity={0.16 + 0.1 * Math.sin(ph * 1.9)} strokeLinecap="round" />;
    })}
    <path d={SKY(f)} fill="#24406E" />
    <path d="M0 1420 L140 1396 L300 1414 L470 1380 L640 1404 L820 1384 L1080 1410 L1080 1920 L0 1920 Z" fill="#0E2147" />
    {Array.from({length: 70}).map((_, i) => {
      const sx = (i * 157.3 + f * (1.2 + (i % 5) * 0.35)) % 1100 - 10;
      const sy = (i * 263.7 + f * (2.4 + (i % 7) * 0.5)) % 1920;
      return <circle key={'s' + i} cx={sx} cy={sy} r={3 + (i % 4)} fill="#E6EDF6" opacity={0.35} />;
    })}
  </svg>
);

// ---------------------------------------------------------------- the dial
// hub at (540, 1000); the readout sits above the arc, centred near y 600, where the last frame's lit row sits
const DCX = 540;
const DCY = 1000;
const DR = 300;
const RY = 655; // readout baseline
const ang = (v: number) => Math.PI - (v / 150) * Math.PI;
const pt = (v: number, r: number): [number, number] => [DCX + r * Math.cos(ang(v)), DCY - r * Math.sin(ang(v))];
const arc = (v0: number, v1: number, r: number) => {
  const [x0, y0] = pt(v0, r);
  const [x1, y1] = pt(v1, r);
  return `M${x0} ${y0} A${r} ${r} 0 0 1 ${x1} ${y1}`;
};

const Dial: React.FC<{film: FilmData; shot: NShot; f: number}> = ({film, shot, f}) => {
  const id = shot.shot_id;
  const tm = T(film);
  const t69 = tm('l1', 'Sixty-nine');
  // the needle rests just under the floor tick and locks onto it with a small kick on 'Sixty-nine'
  const dk = f - t69;
  const v1 = id === 's1-a' ? (dk < 0 ? 66 : 69 + 5 * Math.sin((2 * Math.PI * dk) / 9) * Math.exp(-dk / 6)) : 69;
  const flash = id === 's1-a' ? (dk < 0 ? 0 : Math.exp(-dk / 8)) : 0;
  const climbAt = Math.max(shot.from, tm('l2', 'thirty-eight'));
  // s2-b: the needle travels for TRAVEL frames from climbAt; the readout blanks while it travels and
  // shows 138 kV on the frame it lands, so no frame pairs 69 kV with a needle on 138
  const TRAVEL = Math.max(1, Math.round(sec(0.3)));
  const fr = f - Math.round(climbAt);
  const landed = fr >= TRAVEL;
  const climb = id === 's2-b' ? (fr <= 0 ? 0 : landed ? 1 : EASE.decel(fr / TRAVEL)) : id === 's2-c' ? 1 : 0;
  const v2 = 69 + 69 * climb;
  const is138 = id === 's2-b' || id === 's2-c';
  // s2-c: the second equal span sweeps 69 to 138 from the cut and is whole before 'twice' ends
  const swept = id === 's2-c' ? EASE.inOut(ramp(f, shot.from, sec(0.25))) : 0;
  // s2-c pulls back from the close on 'twice'; every other dial shot holds
  const s = id === 's2-c' ? 0.86 : 1;
  const ticks = [] as React.ReactNode[];
  for (let v = 0; v <= 150; v += 5) {
    const big = v % 25 === 0;
    const [x0, y0] = pt(v, DR - (big ? 34 : 18));
    const [x1, y1] = pt(v, DR - 4);
    ticks.push(<line key={v} x1={x0} y1={y0} x2={x1} y2={y1} stroke={MUTED} strokeWidth={big ? 5 : 3} strokeLinecap="round" />);
  }
  const [fx0, fy0] = pt(69, DR - 62);
  const [fx1, fy1] = pt(69, DR + 14);
  const [n1x, n1y] = pt(v1, DR - 48);
  const [n2x, n2y] = pt(v2, DR - 48);
  const [lx, ly] = pt(69, DR + 104);
  const show69 = id === 's2-b' && fr <= 0;
  const show138 = id === 's2-b' && landed;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <g transform={`translate(${DCX} 900) scale(${s}) translate(${-DCX} -900)`}>
        <path d={arc(0, 150, DR + 10)} stroke="#2E4A7A" strokeWidth={4} fill="none" />
        <path d={arc(0, 150, DR - 60)} stroke="#203A66" strokeWidth={2} fill="none" />
        {ticks}
        {id === 's2-c' && <path d={arc(0, 69, DR + 46)} stroke={WHITE} strokeWidth={16} fill="none" strokeLinecap="round" opacity={0.92} />}
        {id === 's2-c' && swept > 0.01 && <path d={arc(69, 69 + 69 * swept, DR + 46)} stroke={GOLD} strokeWidth={16} fill="none" strokeLinecap="round" />}
        {/* the floor tick, gold, flashes as the needle locks */}
        {flash > 0.02 && <line x1={fx0} y1={fy0} x2={fx1} y2={fy1} stroke={GOLD} strokeWidth={26} strokeLinecap="round" opacity={0.45 * flash} />}
        <line x1={fx0} y1={fy0} x2={fx1} y2={fy1} stroke={GOLD} strokeWidth={9} strokeLinecap="round" />
        {is138 && (
          <>
            <line x1={pt(138, DR - 62)[0]} y1={pt(138, DR - 62)[1]} x2={pt(138, DR + 14)[0]} y2={pt(138, DR + 14)[1]} stroke={WHITE} strokeWidth={7} strokeLinecap="round" opacity={id === 's2-c' ? 1 : clamp01(fr / TRAVEL)} />
            <line x1={DCX} y1={DCY} x2={n1x} y2={n1y} stroke={WHITE} strokeWidth={10} strokeLinecap="round" opacity={0.4} />
            <line x1={DCX} y1={DCY} x2={n2x} y2={n2y} stroke={GOLD} strokeWidth={13} strokeLinecap="round" />
          </>
        )}
        {!is138 && <line x1={DCX} y1={DCY} x2={n1x} y2={n1y} stroke={WHITE} strokeWidth={13} strokeLinecap="round" />}
        <circle cx={DCX} cy={DCY} r={26} fill={WHITE} />
        <circle cx={DCX} cy={DCY} r={10} fill={NAVY0} />
        {id === 's2-c' && (
          <text x={lx} y={ly} fill={WHITE} fontFamily={SANS} fontWeight={700} fontSize={54} textAnchor="middle" letterSpacing={3}>FLOOR</text>
        )}
      </g>
      {id === 's1-a' && (
        <text x={540} y={RY} fill={GOLD} fontFamily={SERIF} fontWeight={600} fontSize={150} textAnchor="middle">69 kV</text>
      )}
      {id === 's2-c' && (
        <text x={540} y={500} fontFamily={SERIF} fontWeight={600} fontSize={84} textAnchor="middle">
          <tspan fill={WHITE}>69</tspan>
          <tspan fill={GOLD} opacity={swept}> + 69 = 138</tspan>
        </text>
      )}
      {id === 's2-b' && (
        <>
          {show69 && <text x={540} y={RY} fill={WHITE} fontFamily={SERIF} fontWeight={600} fontSize={150} textAnchor="middle">69 kV</text>}
          {show138 && <text x={540} y={RY} fill={GOLD} fontFamily={SERIF} fontWeight={600} fontSize={150} textAnchor="middle">138 kV</text>}
        </>
      )}
    </svg>
  );
};

// ---------------------------------------------------------------- the map
const MX = 150;
const MY = 360;
const MW = 780;
// the outline's sub paths: the longest (the mainland coast) draws first, then the rest from east to west
const SUBS = (() => {
  const parts = AK_GEO_PATH.split(/(?=[Mm])/).filter((p) => p.trim().length > 0);
  const firstX = (p: string) => {
    const m = p.match(/-?\d+(\.\d+)?/);
    return m ? parseFloat(m[0]) : 0;
  };
  let main = 0;
  parts.forEach((p, i) => { if (p.length > parts[main].length) main = i; });
  const rest = parts.filter((_, i) => i !== main).sort((a, b) => firstX(b) - firstX(a));
  return [parts[main], ...rest];
})();

const AkMap: React.FC<{film: FilmData; shot: NShot; f: number}> = ({film, shot, f}) => {
  const id = shot.shot_id;
  const tm = T(film);
  // s1-b: the whole outline closes before 'Alaska' (real word time), drawn from the cut
  const t0 = shot.from;
  const tEnd = tm('l1', 'Alaska', -0.12);
  const span = Math.max(sec(0.6), tEnd - t0);
  const draw = id === 's1-b' ? clamp01((f - t0) / span) : 1;
  const mainK = EASE.inOut(clamp01(draw / 0.62));
  const restK = clamp01((draw - 0.62) / 0.38);
  const fill = id === 's1-b' ? ramp(f, t0 + span * 0.8, sec(0.35)) : 1;
  const w = akProject(WILLOW[0], WILLOW[1], {x: MX, y: MY, w: MW});
  const h = akProject(HEALY[0], HEALY[1], {x: MX, y: MY, w: MW});
  const pinW = id === 's2-a' ? ramp(f, tm('l2', 'Willow'), sec(0.3)) : 0;
  const pinH = id === 's2-a' ? ramp(f, tm('l2', 'Healy'), sec(0.3)) : 0;
  const aea = id === 's2-a' ? EASE.decel(ramp(f, tm('l2', 'line'), sec(0.3))) : 0;
  const cx = (w[0] + h[0]) / 2;
  const cy = (w[1] + h[1]) / 2;
  // s2-a holds, then pushes in on 'Willow'
  const z = id === 's2-a' ? 2.3 + 0.25 * EASE.decel(ramp(f, shot.from, sec(0.6))) : 1;
  const tx = id === 's2-a' ? 400 : 540;
  const ty = id === 's2-a' ? 660 : MY + akHeight(MW) / 2;
  const fx = id === 's2-a' ? cx : MX + MW / 2;
  const fy = id === 's2-a' ? cy : MY + akHeight(MW) / 2;
  const P = (p: [number, number]): [number, number] => [tx + (p[0] - fx) * z, ty + (p[1] - fy) * z];
  const n = SUBS.length;
  const pin = (p: [number, number], k: number, label: string) => {
    const [x, y] = P(p);
    const drop = settle(k);
    return (
      <g opacity={k > 0 ? 1 : 0}>
        <circle cx={x} cy={y} r={10 + 26 * (1 - k)} fill="none" stroke={GOLD} strokeWidth={3} opacity={1 - k} />
        <g transform={`translate(${x} ${y - 70 * (1 - drop)})`}>
          <path d="M0 0 C-6 -14 -22 -26 -22 -44 A22 22 0 1 1 22 -44 C22 -26 6 -14 0 0 Z" fill={GOLD} stroke={INKC} strokeWidth={3} />
          <circle cx={0} cy={-44} r={8} fill={INKC} />
        </g>
        <text x={x - 34} y={y - 26} fill={WHITE} fontFamily={SANS} fontWeight={700} fontSize={50} textAnchor="end" opacity={k} stroke={NAVY0} strokeWidth={8} paintOrder="stroke">{label}</text>
      </g>
    );
  };
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <g transform={`translate(${tx} ${ty}) scale(${z}) translate(${-fx} ${-fy})`}>
        <g transform={`translate(${MX} ${MY}) scale(${MW / 1000})`}>
          <path d={AK_GEO_PATH} fill="#2B4066" fillOpacity={0.9 * fill} stroke="none" />
          {SUBS.map((d, i) => {
            const k = i === 0 ? mainK : clamp01(restK * 1.6 - (i - 1) / Math.max(1, n - 1) * 0.6);
            if (k <= 0) return null;
            return <path key={i} d={d} fill="none" stroke={WHITE} strokeWidth={2.8 * (1000 / MW) / z} pathLength={1} strokeDasharray={`${k} 1`} strokeLinejoin="round" />;
          })}
        </g>
      </g>
      {pin(w, pinW, 'WILLOW')}
      {pin(h, pinH, 'HEALY')}
      {id === 's2-a' && (
        <g opacity={aea} transform={`translate(0 ${12 * (1 - aea)})`}>
          <rect x={P(h)[0] - 220} y={P(h)[1] - 184} width={300} height={88} rx={14} fill={GOLD} />
          <text x={P(h)[0] - 70} y={P(h)[1] - 122} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={52} textAnchor="middle">AEA LINE</text>
        </g>
      )}
      {id === 's2-a' && (
        <text x={895} y={1090} fill={MUTED} fontFamily={SANS} fontWeight={600} fontSize={48} textAnchor="end">TOWNS FROM USGS GNIS</text>
      )}
    </svg>
  );
};

// ---------------------------------------------------------------- pages (still, no sway)
const Sheet: React.FC<{x: number; y: number; w: number; h: number}> = ({x, y, w, h}) => (
  <>
    <rect x={x + 4} y={y + 16} width={w} height={h} rx={10} fill="#000" opacity={0.3} />
    <rect x={x} y={y} width={w} height={h} rx={10} fill={PAPER} />
    <rect x={x} y={y} width={w} height={14} rx={4} fill={NAVY1} />
  </>
);
const Bars: React.FC<{x: number; y: number; ws: number[]; gap?: number}> = ({x, y, ws, gap = 30}) => (
  <>{ws.map((bw, i) => <rect key={i} x={x} y={y + i * gap} width={bw} height={14} rx={7} fill="#C9C2B4" />)}</>
);

const Stamp: React.FC<{x: number; y: number; k: number; text: string; size: number; rot?: number}> = ({x, y, k, text, size, rot = -7}) => {
  if (k <= 0) return null;
  const sc = 1.5 - 0.5 * EASE.decel(k);
  const half = text.length * size * 0.36 + 30;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sc})`} opacity={Math.min(1, k * 2.5)}>
      <rect x={-half} y={-size * 0.95} width={2 * half} height={size * 1.6} rx={10} fill="none" stroke={RED} strokeWidth={7} />
      <text x={0} y={size * 0.33} fill={RED} fontFamily={SANS} fontWeight={700} fontSize={size} textAnchor="middle" letterSpacing={4}>{text}</text>
    </g>
  );
};

const RulePage: React.FC<{film: FilmData; shot: NShot; f: number}> = ({film, shot, f}) => {
  const tm = T(film);
  const td = tm('l1', 'draft');
  const st = ramp(f, td, sec(0.2));
  // the push runs from the cut and settles before 'draft', so the stamp strikes a held page
  const z = 1 + 0.06 * EASE.decel(ramp(f, shot.from, sec(0.45)));
  const sx = 540;
  const sy = 860;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <g transform={`translate(${sx} ${sy}) scale(${z}) translate(${-sx} ${-sy})`}>
        <Sheet x={110} y={350} w={780} h={730} />
        <text x={175} y={460} fill={INKC} fontFamily={SERIF} fontWeight={700} fontSize={66}>PROPOSED RULE</text>
        <line x1={175} y1={500} x2={870} y2={500} stroke="#C9C2B4" strokeWidth={3} />
        {/* C90's exact words (proposed 10 CFR 964.2), elided only at the ends */}
        <text x={175} y={580} fill={INKC} fontFamily={SERIF} fontSize={50}>"...transmission lines</text>
        <text x={175} y={645} fill={INKC} fontFamily={SERIF} fontSize={50}>rated at 69,000 volts</text>
        <text x={175} y={710} fill={INKC} fontFamily={SERIF} fontSize={50}><tspan fontWeight={700}>(69 kilovolts)</tspan> or more</text>
        <text x={175} y={775} fill={INKC} fontFamily={SERIF} fontSize={50}>located in the contiguous</text>
        <text x={175} y={840} fill={INKC} fontFamily={SERIF} fontSize={50}>United States, <tspan fontWeight={700}>Alaska</tspan>, ..."</text>
        <Stamp x={540} y={965} k={st} text="DRAFT" size={92} />
      </g>
    </svg>
  );
};

const PreamblePage: React.FC<{film: FilmData; f: number}> = ({film, f}) => {
  const tm = T(film);
  const hk = EASE.inOut(ramp(f, tm('l3', 'Super', -0.05), sec(0.4)));
  // grey passage bars above and below; the middle passage is the term, lifted out in large type on 'Super'
  const top = [700, 640, 690];
  const bot = [680, 470];
  const txt = clamp01((hk - 0.25) / 0.5);
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <Sheet x={110} y={330} w={780} h={760} />
      <text x={175} y={440} fill={INKC} fontFamily={SERIF} fontWeight={700} fontSize={62}>DOE SAYS IN</text>
      <text x={175} y={515} fill={INKC} fontFamily={SERIF} fontWeight={700} fontSize={62}>THE PROPOSAL</text>
      <line x1={175} y1={555} x2={870} y2={555} stroke="#C9C2B4" strokeWidth={3} />
      {top.map((bw, i) => (
        <rect key={'t' + i} x={175} y={600 + i * 50} width={bw} height={20} rx={10} fill="#C9C2B4" />
      ))}
      {/* before 'Super' the term is two grey bars like the rest of the passage */}
      <rect x={175} y={790} width={420} height={20} rx={10} fill="#C9C2B4" opacity={1 - txt} />
      <rect x={175} y={880} width={680} height={20} rx={10} fill="#C9C2B4" opacity={1 - txt} />
      {hk > 0 && <rect x={160} y={748} width={700 * hk} height={200} rx={10} fill={GOLD} opacity={0.85} />}
      <g opacity={txt}>
        <text x={180} y={835} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={84}>SUPER</text>
        <text x={180} y={925} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={84}>INTELLIGENCE</text>
      </g>
      {bot.map((bw, i) => (
        <rect key={'b' + i} x={175} y={990 + i * 50} width={bw} height={20} rx={10} fill="#C9C2B4" />
      ))}
    </svg>
  );
};

// The shared bottom plate: frame 0 holds 69 kV in it, the last frame holds 60 DAYS in the same place and size.
const PX = 130;
const PY = 860;
const PW = 460;
const PH = 190;
const NumPlate: React.FC<{num: string; unit: string; k: number}> = ({num, unit, k}) => (
  <g opacity={k} transform={`translate(0 ${14 * (1 - k)})`}>
    <rect x={PX} y={PY} width={PW} height={PH} rx={16} fill={NAVY0} stroke={GOLD} strokeWidth={4} />
    <text x={PX + 26} y={PY + 150} fill={GOLD} fontFamily={SERIF} fontWeight={600} fontSize={150}>{num}</text>
    <text x={PX + 212} y={PY + 150} fill={WHITE} fontFamily={SERIF} fontWeight={600} fontSize={90}>{unit}</text>
  </g>
);

// frame 0: the draft federal rule page over the 69 kV plate and a small gauge whose needle locks on the floor tick
const GX = 745;
const GY = 1040;
const GR = 140;
const Opening: React.FC<{film: FilmData; f: number}> = ({film, f}) => {
  const tm = T(film);
  const dk = f - tm('l1', 'Sixty-nine');
  const v = dk < 0 ? 64 : 69 + 6 * Math.sin((2 * Math.PI * dk) / 9) * Math.exp(-dk / 6);
  const flash = dk < 0 ? 0 : Math.exp(-dk / 8);
  const gp = (val: number, r: number): [number, number] => {
    const a = Math.PI - (val / 150) * Math.PI;
    return [GX + r * Math.cos(a), GY - r * Math.sin(a)];
  };
  const ticks = [] as React.ReactNode[];
  for (let t = 0; t <= 150; t += 10) {
    const big = t % 50 === 0;
    const [x0, y0] = gp(t, GR - (big ? 26 : 14));
    const [x1, y1] = gp(t, GR - 2);
    ticks.push(<line key={t} x1={x0} y1={y0} x2={x1} y2={y1} stroke={MUTED} strokeWidth={big ? 5 : 3} strokeLinecap="round" />);
  }
  const [fx0, fy0] = gp(69, GR - 40);
  const [fx1, fy1] = gp(69, GR + 12);
  const [nx, ny] = gp(v, GR - 30);
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <Sheet x={110} y={320} w={780} h={520} />
      <text x={175} y={410} fill={INKC} fontFamily={SERIF} fontWeight={700} fontSize={56}>DRAFT FEDERAL RULE</text>
      <line x1={175} y1={440} x2={870} y2={440} stroke="#C9C2B4" strokeWidth={3} />
      <Bars x={175} y={492} ws={[700, 640, 690, 560, 680, 620]} gap={52} />
      <NumPlate num="69" unit="kV" k={1} />
      <path d={`M${GX - GR} ${GY} A${GR} ${GR} 0 0 1 ${GX + GR} ${GY}`} stroke="#2E4A7A" strokeWidth={4} fill="none" />
      {ticks}
      {flash > 0.02 && <line x1={fx0} y1={fy0} x2={fx1} y2={fy1} stroke={GOLD} strokeWidth={22} strokeLinecap="round" opacity={0.45 * flash} />}
      <line x1={fx0} y1={fy0} x2={fx1} y2={fy1} stroke={GOLD} strokeWidth={8} strokeLinecap="round" />
      <line x1={GX} y1={GY} x2={nx} y2={ny} stroke={WHITE} strokeWidth={10} strokeLinecap="round" />
      <circle cx={GX} cy={GY} r={18} fill={WHITE} />
      <circle cx={GX} cy={GY} r={7} fill={NAVY0} />
    </svg>
  );
};

// definitions page, shared by s4 and the payoff s5-b, same framing; same page shape and place as frame 0's page
const DefsPage: React.FC<{film: FilmData; shot: NShot; f: number}> = ({film, shot, f}) => {
  const tm = T(film);
  const payoff = shot.shot_id === 's5-b';
  const tl = tm('l4', 'list');
  const r1 = payoff ? 1 : EASE.decel(ramp(f, tl, sec(0.3)));
  const r2 = payoff ? 1 : EASE.decel(ramp(f, tl + sec(0.15), sec(0.3)));
  const head = payoff ? 1 : EASE.decel(ramp(f, shot.from, sec(0.25)));
  const r3 = payoff ? 1 : EASE.decel(ramp(f, tl + sec(0.3), sec(0.3)));
  const empty = payoff ? 1 : EASE.decel(ramp(f, tm('l4', 'terms'), sec(0.3)));
  const tn = tm('l4', 'never');
  // the search scans the list just before 'never' and finds no row; the stamp strikes the slip on 'never'
  const scan = payoff ? 0 : ramp(f, tn - sec(0.3), sec(0.3));
  const st = payoff ? 1 : ramp(f, tn, sec(0.2));
  const lit = payoff ? 1 : EASE.decel(ramp(f, tm('l4', 'Super'), sec(0.3)));
  const web = payoff ? EASE.decel(ramp(f, tm('l5', 'webinar', -0.05), sec(0.3))) : 0;
  const date = payoff ? ramp(f, tm('l5', 'January', -0.05), sec(0.25)) : 0;
  const chip = payoff ? EASE.decel(ramp(f, shot.from, sec(0.3))) : 0;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <Sheet x={110} y={320} w={780} h={520} />
      <g opacity={head}>
        <text x={175} y={400} fill={INKC} fontFamily={SERIF} fontWeight={700} fontSize={64}>DEFINITIONS</text>
        <line x1={175} y1={425} x2={870} y2={425} stroke="#C9C2B4" strokeWidth={3} />
      </g>
      {/* the one defined term the claims back (C90); the other rows are unreadable grey on purpose */}
      <g opacity={r1} transform={`translate(${16 * (1 - r1)} 0)`}>
        <text x={175} y={482} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={48}>BULK-POWER SYSTEM</text>
        <Bars x={175} y={500} ws={[640, 520]} gap={24} />
      </g>
      <g opacity={r2} transform={`translate(${16 * (1 - r2)} 0)`}>
        <rect x={175} y={548} width={330} height={26} rx={8} fill="#A9A294" />
        <Bars x={175} y={586} ws={[600]} />
      </g>
      <g opacity={r3} transform={`translate(${16 * (1 - r3)} 0)`}>
        <rect x={175} y={616} width={270} height={26} rx={8} fill="#A9A294" />
        <Bars x={175} y={654} ws={[560]} />
      </g>
      {/* scan: a gold rule runs down the list just before 'never' and lights no row */}
      {scan > 0 && scan < 1 && <rect x={160} y={440 + 230 * EASE.inOut(scan)} width={700} height={6} rx={3} fill={GOLD} opacity={0.9} />}
      {/* the search slip sits outside the list, hanging off the page: it looks for the term and finds no entry */}
      <g opacity={empty} transform={`translate(0 ${24 * (1 - empty)}) rotate(-1.5 500 768)`}>
        <rect x={146} y={693} width={712} height={166} rx={14} fill="#000" opacity={0.25} />
        <rect x={140} y={685} width={712} height={166} rx={14} fill="#E3EAF4" stroke={NAVY1} strokeWidth={4} />
        <circle cx={190} cy={727} r={17} fill="none" stroke={INKC} strokeWidth={6} />
        <line x1={202} y1={739} x2={218} y2={755} stroke={INKC} strokeWidth={7} strokeLinecap="round" />
        {lit > 0 && <rect x={232} y={703} width={560 * lit} height={52} rx={8} fill={GOLD} opacity={0.9} />}
        <text x={242} y={745} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={48}>SUPER INTELLIGENCE</text>
        <Stamp x={496} y={816} k={st} text="NOT DEFINED" size={48} rot={0} />
      </g>
      {payoff && (
        <>
          <NumPlate num="60" unit="DAYS" k={chip} />
          <g opacity={web} transform={`translate(0 ${14 * (1 - web)})`}>
            <rect x={600} y={860} width={280} height={84} rx={14} fill={GOLD} />
            <text x={740} y={918} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={50} textAnchor="middle">WEBINAR</text>
          </g>
          <g opacity={date} transform={`translate(0 ${10 * (1 - date)})`}>
            <text x={740} y={1000} fill={WHITE} fontFamily={SANS} fontWeight={700} fontSize={56} textAnchor="middle">JANUARY</text>
            <text x={740} y={1090} fill={GOLD} fontFamily={SERIF} fontWeight={600} fontSize={92} textAnchor="middle">27TH</text>
          </g>
        </>
      )}
    </svg>
  );
};


// ---------------------------------------------------------------- console
const Console: React.FC<{film: FilmData; shot: NShot; f: number}> = ({film, shot, f}) => {
  const tm = T(film);
  const si = EASE.decel(ramp(f, shot.from, sec(0.35)));
  const tc = tm('l3', 'controls');
  const run = ramp(f, tc, sec(0.35));
  // the hedge tag lands on 'may' so it reads for about 1.5 s before the cut under 'conditions'
  const cond = EASE.decel(ramp(f, tm('l3', 'may', -0.05), sec(0.3)));
  // the push runs once the chip is seated and settles before 'controls', so the lamps light on a held frame
  const z = 1 + 0.08 * EASE.decel(ramp(f, tm('l3', 'tools', 0.25), sec(0.55)));
  const ox = 430;
  const oy = 640;
  const lamps = [0, 1, 2, 3, 4];
  const live = run > 0;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <g transform={`translate(${ox} ${oy}) scale(${z}) translate(${-ox} ${-oy})`}>
        <rect x={120} y={370} width={620} height={410} rx={22} fill="#1F3A66" stroke="#4A6A9C" strokeWidth={4} />
        {/* the slot the tool goes into */}
        <rect x={220} y={400} width={420} height={128} rx={10} fill={NAVY0} stroke="#4A6A9C" strokeWidth={3} />
        <line x1={170} y1={560} x2={690} y2={560} stroke={live ? GOLD : '#4A6A9C'} strokeWidth={8} strokeLinecap="round" />
        {lamps.map((i) => {
          const x = 200 + i * 115;
          const on = ramp(f, tc + sec(0.07 * i), sec(0.12));
          const flip = on * 26;
          return (
            <g key={i}>
              <line x1={x} y1={560} x2={x} y2={620} stroke="#7F9BC6" strokeWidth={5} />
              <rect x={x - 28} y={620} width={56} height={74} rx={8} fill={NAVY0} stroke="#7F9BC6" strokeWidth={3} />
              <rect x={x - 13} y={666 - flip} width={26} height={20} rx={4} fill={on > 0.5 ? GOLD : '#7F9BC6'} />
              {on > 0.5 && <circle cx={x} cy={742} r={30} fill="#7BE0A0" opacity={0.3} />}
              <circle cx={x} cy={742} r={16} fill={on > 0.5 ? '#7BE0A0' : '#2E4A7A'} />
            </g>
          );
        })}
        <g opacity={si} transform={`translate(0 ${-130 * (1 - si)})`}>
          <rect x={228} y={408} width={404} height={112} rx={8} fill={GOLD} />
          <text x={430} y={456} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={48} textAnchor="middle">SUPER</text>
          <text x={430} y={506} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={48} textAnchor="middle">INTELLIGENCE</text>
        </g>
      </g>
      <g opacity={cond} transform={`translate(0 ${14 * (1 - cond) - 22})`}>
        <rect x={380} y={850} width={520} height={160} rx={16} fill={GOLD} />
        <text x={880} y={915} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={50} textAnchor="end">MAY QUALIFY,</text>
        <text x={880} y={980} fill={INKC} fontFamily={SANS} fontWeight={700} fontSize={50} textAnchor="end">WITH CONDITIONS</text>
        <text x={880} y={1058} fill={WHITE} fontFamily={SANS} fontWeight={600} fontSize={48} textAnchor="end">IF THE RULE'S OTHER</text>
        <text x={880} y={1112} fill={WHITE} fontFamily={SANS} fontWeight={600} fontSize={48} textAnchor="end">TESTS ARE MET</text>
      </g>
    </svg>
  );
};

// ---------------------------------------------------------------- the reader and the comment window
// a set with no layers, so a second World draws the actors alone
const BLANK = 'v147blank';
if (!SETS[BLANK]) SETS[BLANK] = () => [];
const Window: React.FC<{film: FilmData; f: number}> = ({film, f}) => {
  const tm = T(film);
  const k60 = EASE.decel(ramp(f, tm('l5', 'sixty', -0.05), sec(0.3)));
  const pub = EASE.decel(ramp(f, tm('l5', 'sixty', 0.1), sec(0.3)));
  const x0 = 540;
  const x1 = 870;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      {/* the card runs down to y 870, so the reader's hand lands on it, under its bar, when she taps on 'days' (24.42 s) */}
      <rect x={510} y={360} width={400} height={510} rx={18} fill={NAVY0} />
      <g opacity={k60} transform={`translate(0 ${18 * (1 - k60)})`}>
        <text x={x0} y={530} fill={GOLD} fontFamily={SERIF} fontWeight={600} fontSize={150}>60</text>
        <text x={x0} y={635} fill={WHITE} fontFamily={SERIF} fontWeight={600} fontSize={90}>DAYS</text>
      </g>
      <line x1={x0} y1={685} x2={x1} y2={685} stroke="#2E4A7A" strokeWidth={16} strokeLinecap="round" />
      <g opacity={pub}>
        <line x1={x0} y1={685} x2={x0 + 30} y2={685} stroke={GOLD} strokeWidth={16} strokeLinecap="round" />
        <line x1={x0} y1={655} x2={x0} y2={712} stroke={GOLD} strokeWidth={6} />
        <rect x={510} y={925} width={400} height={140} rx={16} fill={NAVY0} />
        <text x={x0} y={985} fill={WHITE} fontFamily={SANS} fontWeight={700} fontSize={48}>STARTS WHEN</text>
        <text x={x0} y={1043} fill={WHITE} fontFamily={SANS} fontWeight={700} fontSize={48}>PUBLISHED</text>
      </g>
    </svg>
  );
};

const Desk: React.FC = () => (
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    <rect x={0} y={1080} width={W} height={H - 1080} fill="#6B4A2E" />
    <rect x={0} y={1080} width={W} height={18} fill="#8A6440" />
    <rect x={0} y={1098} width={W} height={26} fill="#4E3420" opacity={0.6} />
  </svg>
);

const V147Grid: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const f = frame;
  const id = shot.shot_id;
  let body: React.ReactNode;
  if (id === 's1-a') body = (<><Board f={f} /><Opening film={film} f={f} /></>);
  else if (id === 's2-b' || id === 's2-c') body = (<><Board f={f} /><Dial film={film} shot={shot} f={f} /></>);
  else if (id === 's1-b' || id === 's2-a') body = (<><Board f={f} /><AkMap film={film} shot={shot} f={f} /></>);
  else if (id === 's1-c') body = (<><Board f={f} /><RulePage film={film} shot={shot} f={f} /></>);
  else if (id === 's3-a') body = (<><Board f={f} /><PreamblePage film={film} f={f} /></>);
  else if (id === 's3-b') body = (<><Board f={f} /><Console film={film} shot={shot} f={f} /></>);
  else if (id === 's4' || id === 's5-b') body = (<><Board f={f} /><DefsPage film={film} shot={shot} f={f} /></>);
  // s5-a: the reader at her desk, the comment window card beside her
  else body = (
    <>
      <World sc={scene} f={frame} cam={cam} angle={shot.angle} film={film} />
      <Desk />
      <Window film={film} f={f} />
      {/* the reader again with no set behind her, clipped to her reaching arm, so her hand draws over the card she taps */}
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, clipPath: 'inset(300px 0px 846px 470px)'}}>
        <World sc={{...scene, spec: {...scene.spec, set: BLANK}}} f={frame} cam={cam} angle={shot.angle} film={film} />
      </div>
    </>
  );
  // craft rule 7 (illustrative is labelled) at 52 px type; the kit's own tag is hidden (kit.tag "")
  return (
    <>
      {body}
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={470} y={246} width={432} height={66} rx={12} fill={NAVY0} opacity={0.88} />
        <text x={886} y={297} fill={WHITE} fontFamily={SANS} fontWeight={700} fontSize={52} textAnchor="end" letterSpacing={1}>ILLUSTRATION</text>
      </svg>
    </>
  );
};
export default V147Grid;
