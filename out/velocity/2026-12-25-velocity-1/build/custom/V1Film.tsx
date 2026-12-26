import React from 'react';
import {EASE, FPS, H, W, bareWord, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';

// 2026-12-25-velocity-1, "The Second Flag". One component draws every shot; the switch is the shot id.
type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const NAVY = '#0f1a2b';
const NAVY2 = '#16263d';
const SLATE = '#1b2a40';
const CREAM = '#f3ead8';
const RED = '#d64532';
const AMBER = '#e8a33a';
const MUTED = '#7f8ea6';
const INK = '#0a1220';

const backOut = (x: number) => {
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};

const Chip: React.FC<{x: number; y: number; text: string; k: number; color?: string; fill?: string; size?: number}> =
  ({x, y, text, k, color = CREAM, fill = INK, size = 50}) => {
    if (k <= 0) return null;
    const w = text.length * size * 0.62 + 44;
    const h = size + 30;
    return (
      <g opacity={clamp01(k * 1.4)} transform={`translate(${x},${y + (1 - k) * 18})`}>
        <rect x={0} y={0} width={w} height={h} rx={12} fill={fill} opacity={0.92} stroke={color} strokeWidth={3} />
        <text x={22} y={h / 2 + size * 0.36} fontFamily={MONO} fontWeight={700} fontSize={size} letterSpacing={2} fill={color}>{text}</text>
      </g>
    );
  };

// A webcam still of a test taker: a figure at a kitchen table, never a face.
const Photo: React.FC<{x: number; y: number; w: number; h: number; v: number; tint?: string; tintK?: number}> =
  ({x, y, w, h, v, tint, tintK = 0}) => {
    const b = Math.max(5, w * 0.03);
    const iw = w - 2 * b, ih = h - 2 * b;
    const hx = x + b + iw * (0.5 + 0.05 * Math.sin(v * 1.7));
    const hy = y + b + ih * (0.42 + 0.03 * Math.cos(v * 2.3));
    const r = ih * 0.17;
    return (
      <g>
        <rect x={x} y={y} width={w} height={h} rx={4} fill={CREAM} />
        <rect x={x + b} y={y + b} width={iw} height={ih} fill="#3a4a5e" />
        <rect x={x + b + iw * 0.62} y={y + b + ih * 0.1} width={iw * 0.3} height={ih * 0.36} fill="#55708c" />
        <path d={`M${x + b + iw * 0.62} ${y + b + ih * 0.42} l${iw * 0.1} ${-ih * 0.14} l${iw * 0.08} ${ih * 0.08} l${iw * 0.12} ${-ih * 0.12} v${ih * 0.18} z`} fill="#c9d4df" opacity={0.75} />
        <path d={`M${hx - iw * 0.3} ${y + b + ih} C${hx - iw * 0.28} ${hy + r * 1.3} ${hx - r * 1.2} ${hy + r * 1.05} ${hx} ${hy + r * 1.05} C${hx + r * 1.2} ${hy + r * 1.05} ${hx + iw * 0.28} ${hy + r * 1.3} ${hx + iw * 0.3} ${y + b + ih} Z`} fill="#202a38" />
        <circle cx={hx} cy={hy} r={r} fill="#202a38" />
        <rect x={x + b} y={y + b + ih * 0.86} width={iw} height={ih * 0.14} fill="#6a5040" />
        {tint && tintK > 0 && <rect x={x + b} y={y + b} width={iw} height={ih} fill={tint} opacity={0.35 * tintK} />}
      </g>
    );
  };

const Flag: React.FC<{x: number; top: number; bottom: number; raise: number; color?: string; filled?: boolean; size?: number}> =
  ({x, top, bottom, raise, color = CREAM, filled = false, size = 1}) => {
    const fh = 54 * size, fw = 84 * size;
    const py = lerp(bottom - fh - 8, top, raise);
    return (
      <g>
        <line x1={x} y1={top - 10} x2={x} y2={bottom} stroke={CREAM} strokeWidth={6 * size} strokeLinecap="round" />
        <circle cx={x} cy={top - 12} r={8 * size} fill={CREAM} />
        <path d={`M${x + 3} ${py} L${x + fw} ${py + fh / 2} L${x + 3} ${py + fh} Z`} fill={filled ? color : 'none'}
          stroke={color} strokeWidth={5 * size} strokeLinejoin="round" />
      </g>
    );
  };

// The strip of webcam stills along the bottom of frame 0 and of the last shot (the loop).
const Strip: React.FC<{off: number; flags: number}> = ({off, flags}) => {
  const y0 = 830, h = 230;
  const cells = [];
  for (let i = -1; i < 6; i++) {
    const x = 60 + i * 250 + (((off % 250) + 250) % 250) - 250;
    cells.push(<Photo key={i} x={x} y={y0 + 22} w={226} h={h - 44} v={i - Math.floor(off / 250)} />);
  }
  const holes = [];
  for (let i = -1; i < 24; i++) {
    const x = i * 50 + (((off % 50) + 50) % 50) - 50;
    holes.push(<rect key={`a${i}`} x={x + 16} y={y0 + 6} width={20} height={11} rx={3} fill={NAVY} />);
    holes.push(<rect key={`b${i}`} x={x + 16} y={y0 + h - 17} width={20} height={11} rx={3} fill={NAVY} />);
  }
  return (
    <g>
      <rect x={0} y={y0} width={W} height={h} fill="#05080e" />
      {holes}
      {cells}
      <Flag x={402} top={540} bottom={y0} raise={flags} />
      <Flag x={652} top={540} bottom={y0} raise={flags} />
    </g>
  );
};

const Bg: React.FC<{c1?: string; c2?: string; id: string}> = ({c1 = NAVY2, c2 = NAVY, id}) => (
  <>
    <defs>
      <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={c1} />
        <stop offset="1" stopColor={c2} />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={W} height={H} fill={`url(#${id})`} />
  </>
);

const Mountains: React.FC<{x: number; y: number; w: number; h: number}> = ({x, y, w, h}) => (
  <g>
    <path d={`M${x} ${y + h} L${x + w * 0.18} ${y + h * 0.45} L${x + w * 0.3} ${y + h * 0.62} L${x + w * 0.5} ${y + h * 0.2} L${x + w * 0.68} ${y + h * 0.55} L${x + w * 0.82} ${y + h * 0.38} L${x + w} ${y + h * 0.7} L${x + w} ${y + h} Z`} fill="#cfd9e4" />
    <path d={`M${x + w * 0.5} ${y + h * 0.2} L${x + w * 0.58} ${y + h * 0.36} L${x + w * 0.52} ${y + h * 0.33} L${x + w * 0.46} ${y + h * 0.38} L${x + w * 0.42} ${y + h * 0.33} Z`} fill="#ffffff" />
    {[0.05, 0.14, 0.24, 0.66, 0.78, 0.9].map((p, i) => {
      const tx = x + w * p, th = h * (0.42 + 0.12 * ((i * 7) % 3) / 2);
      return <path key={i} d={`M${tx} ${y + h - th} L${tx + 22} ${y + h} L${tx - 22} ${y + h} Z`} fill="#0d1a22" />;
    })}
  </g>
);

const Tester: React.FC<{x: number; y: number; s: number; lean: number}> = ({x, y, s, lean}) => (
  <g transform={`translate(${x + lean * 14},${y + lean * 10}) scale(${s})`}>
    <path d="M-210 340 C-200 150 -120 110 0 105 C120 110 200 150 210 340 Z" fill="#141c28" />
    <rect x={-30} y={60} width={60} height={60} fill="#101722" />
    <ellipse cx={0} cy={0} rx={82} ry={92} fill="#1a2330" />
    <path d="M-80 -10 C-80 -80 80 -80 80 -10 C60 -50 -60 -50 -80 -10 Z" fill="#0c121b" />
  </g>
);

const CAPS: Record<string, [number, string, number?]> = {
  s1a: [1, 'two'], s1b: [1, 'fail'], s1c: [1, 'wrote'], s2a: [2, 'more'], s2b: [2, 'a'], s3a: [3, 'a'],
  s3b: [3, 'twenty'], s4a: [4, 'in'], s4b: [4, 'a'], s5a: [5, 'the'], s5b: [5, 'online'], s6a: [6, 'the'], s6b: [6, 'when'],
};

const Caption: React.FC<{text: string; k: number}> = ({text, k}) => {
  if (k <= 0 || !text) return null;
  const fs = 64;
  const w = Math.min(900, text.length * fs * 0.6 + 64);
  return (
    <g opacity={k} transform={`translate(0,${(1 - k) * 8})`}>
      <rect x={510 - w / 2} y={1130} width={w} height={104} rx={18} fill="#0A1418" stroke="#F4EEE0" strokeWidth={3} />
      <text x={510} y={1204} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={fs} fill="#F4EEE0">{text}</text>
    </g>
  );
};

const V1Film: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const wt = (line: number, word: string, occ = 1): number => {
    const L = film.timing.lines.find((x) => x.line_id === `l${line}`);
    let n = 0;
    for (const x of L ? L.words : []) if (bareWord(x.w) === word && ++n === occ) return x.s;
    throw new Error(`V1Film: no word ${word} in l${line}`);
  };
  const lines = film.timing.lines;
  const END = (film.plan as any).length_s as number;
  const r = (a: number, d: number) => clamp01((t - a) / d);
  const e = (a: number, d: number) => EASE.standard(r(a, d));
  const st = shot.from / FPS, sd = shot.dur / FPS;
  const u = clamp01((t - st) / sd);
  const id = shot.shot_id;
  let body: React.ReactNode = null;
  const cw = CAPS[id];
  let capAt = st;
  if (cw) {
    try { capAt = Math.max(st, wt(cw[0], cw[1], cw[2] ?? 1) - 0.02); } catch (err) { capAt = st; }
  }
  const capK = EASE.decel(clamp01((t - capAt) / 0.12));

  if (id === 's1a') {
    const raise = backOut(r(0.36, 0.3));
    body = (
      <>
        <Bg id="g1a" />
        <Chip x={270} y={330} text="AT HOME DMV TEST" k={1} />
        <Strip off={-24 * t} flags={raise} />
      </>
    );
  } else if (id === 's1b') {
    const push = 1 + 0.06 * EASE.inOut(u);
    const lean = e(1.92, 0.3);
    const sk = r(2.72, 0.13);
    const sc = lerp(1.9, 1, EASE.decel(sk));
    const shake = sk >= 1 ? Math.sin((t - 2.85) * 60) * 7 * Math.max(0, 1 - (t - 2.85) / 0.3) : 0;
    const stars = [[600, 360], [700, 410], [840, 350], [910, 430], [640, 470], [780, 380]];
    body = (
      <>
        <Bg id="g1b" c1="#1f3446" c2="#122030" />
        <g transform={`translate(${540 + shake},700) scale(${push}) translate(-540,-700)`}>
          <rect x={560} y={320} width={400} height={360} fill="#0b1830" stroke="#3b2c22" strokeWidth={18} />
          {stars.map(([sx, sy], i) => <circle key={i} cx={sx} cy={sy} r={3 + (i % 2)} fill="#ffffff" opacity={0.5 + 0.4 * Math.sin(t * 3 + i)} />)}
          <Mountains x={569} y={500} w={382} h={171} />
          <line x1={760} y1={320} x2={760} y2={680} stroke="#3b2c22" strokeWidth={10} />
          <rect x={0} y={880} width={W} height={H} fill="#5a3e2b" />
          <rect x={0} y={880} width={W} height={14} fill="#6e4d36" />
          <rect x={300} y={540} width={480} height={330} rx={14} fill="#202634" />
          <rect x={318} y={558} width={444} height={294} rx={4} fill="#e9eef4" />
          <circle cx={540} cy={549} r={5} fill="#0a0d12" />
          <rect x={340} y={580} width={400} height={40} rx={6} fill="#2d4a6b" />
          <rect x={350} y={640} width={360} height={16} rx={8} fill="#9aa8b8" />
          <rect x={350} y={666} width={300} height={16} rx={8} fill="#9aa8b8" />
          {[0, 1, 2].map((i) => (
            <g key={i}>
              <rect x={350} y={700 + i * 48} width={380} height={36} rx={18} fill="#ffffff" stroke="#b7c2cf" strokeWidth={3} />
              <circle cx={372} cy={718 + i * 48} r={9} fill="none" stroke="#2d4a6b" strokeWidth={3} />
            </g>
          ))}
          <path d="M270 870 L810 870 L850 900 L230 900 Z" fill="#2a303d" />
          {sk > 0 && (
            <g transform={`translate(540,715) rotate(-9) scale(${sc})`} opacity={clamp01(sk * 1.5)}>
              <rect x={-190} y={-78} width={380} height={156} rx={14} fill="none" stroke={RED} strokeWidth={14} />
              <text x={0} y={46} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={130} letterSpacing={10} fill={RED}>FAIL</text>
            </g>
          )}
          <Tester x={230} y={860} s={1.15} lean={lean} />
        </g>
      </>
    );
  } else if (id === 's1c') {
    const push = 1 + 0.08 * EASE.inOut(u);
    const hl = e(4.7, 0.36);
    const sk = r(5.27, 0.1);
    body = (
      <>
        <Bg id="g1c" c1="#2a2420" c2="#18130f" />
        <g transform={`translate(540,760) scale(${push}) translate(-540,-760) rotate(-2 540 700)`}>
          <rect x={150} y={300} width={780} height={820} fill="#f6f0e2" />
          <rect x={150} y={300} width={780} height={820} fill="none" stroke="#d8ccb4" strokeWidth={2} />
          <text x={200} y={378} fontFamily={MONO} fontWeight={700} fontSize={34} letterSpacing={3} fill="#3a3a3a">STATE OF ALASKA</text>
          <text x={200} y={422} fontFamily={MONO} fontWeight={700} fontSize={26} letterSpacing={2} fill="#6a6a6a">DEPT. OF ADMINISTRATION</text>
          <line x1={200} y1={446} x2={880} y2={446} stroke="#3a3a3a" strokeWidth={3} />
          <g opacity={e(3.62, 0.25)} transform={`translate(0,${(1 - e(3.62, 0.25)) * 14})`}>
            <text x={200} y={530} fontFamily={SERIF} fontWeight={700} fontSize={72} fill="#1a1a1a">AMENDMENT ONE</text>
          </g>
          {[590, 626, 662].map((yy, i) => <rect key={i} x={200} y={yy} width={i === 2 ? 420 : 660} height={16} rx={8} fill="#c9c1b2" />)}
          <rect x={192} y={712} width={680 * hl} height={130} fill={AMBER} opacity={0.5} />
          <text x={204} y={764} fontFamily={SERIF} fontSize={50} fill="#1a1a1a">"the second violation</text>
          <text x={204} y={824} fontFamily={SERIF} fontSize={50} fill="#1a1a1a">is an automatic failure."</text>
          {[880, 916, 952, 988].map((yy, i) => <rect key={i} x={200} y={yy} width={i === 3 ? 360 : 660} height={16} rx={8} fill="#c9c1b2" />)}
          {sk > 0 && (
            <g transform={`translate(700,1010) rotate(8) scale(${lerp(1.6, 1, EASE.decel(sk))})`} opacity={0.88 * clamp01(sk * 1.5)}>
              <rect x={-150} y={-62} width={300} height={124} rx={10} fill="none" stroke={RED} strokeWidth={9} />
              <text x={0} y={30} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={84} letterSpacing={4} fill={RED}>DEC 23</text>
            </g>
          )}
        </g>
      </>
    );
  } else if (id === 's2a') {
    const push = 1 + 0.12 * EASE.inOut(u);
    const iris = lerp(78, 54, e(wt(2, 'watching') - 0.05, 0.5));
    const led = e(wt(2, 'recorded'), 0.1);
    const rot = (t - st) * 14;
    body = (
      <>
        <Bg id="g2a" c1="#0d121b" c2="#07090e" />
        <defs>
          <radialGradient id="glass" cx="0.42" cy="0.38" r="0.7">
            <stop offset="0" stopColor="#3a5a86" />
            <stop offset="0.55" stopColor="#0f1d33" />
            <stop offset="1" stopColor="#03060b" />
          </radialGradient>
          <filter id="ledglow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation={14} /></filter>
        </defs>
        <g transform={`translate(540,700) scale(${push}) translate(-540,-700)`}>
          <rect x={-40} y={470} width={1160} height={460} rx={60} fill="#171a21" />
          <rect x={-40} y={890} width={1160} height={60} fill="#e9eef4" opacity={0.9} />
          <circle cx={540} cy={690} r={180} fill="#22262f" />
          <circle cx={540} cy={690} r={150} fill="#0c0f14" stroke="#363b46" strokeWidth={6} />
          <g transform={`rotate(${rot} 540 690)`}>
            {Array.from({length: 12}).map((_, i) => (
              <line key={i} x1={540 + Math.cos(i * Math.PI / 6) * (iris + 6)} y1={690 + Math.sin(i * Math.PI / 6) * (iris + 6)}
                x2={540 + Math.cos(i * Math.PI / 6) * 128} y2={690 + Math.sin(i * Math.PI / 6) * 128} stroke="#2a303b" strokeWidth={4} />
            ))}
          </g>
          <circle cx={540} cy={690} r={128} fill="none" stroke="#2c3442" strokeWidth={4} />
          <circle cx={540} cy={690} r={iris} fill="url(#glass)" />
          <ellipse cx={515} cy={662} rx={iris * 0.32} ry={iris * 0.2} fill="#ffffff" opacity={0.35} transform="rotate(-30 515 662)" />
          <circle cx={800} cy={690} r={16} fill="#3a1e1e" />
          {led > 0 && <circle cx={800} cy={690} r={30} fill={RED} opacity={0.8 * led} filter="url(#ledglow)" />}
          <circle cx={800} cy={690} r={16} fill={RED} opacity={led} />
        </g>
        <Chip x={120} y={1000} text="WEBCAM" k={EASE.decel(r(wt(2, 'watching') + 0.12, 0.22))} />
      </>
    );
  } else if (id === 's2b') {
    const ang = -13 * backOut(r(wt(2, 'human') - 0.35, 0.43));
    const a = ang * Math.PI / 180;
    const cx = 540, cy = 560, L = 340;
    const lx = cx - Math.cos(a) * L, ly = cy - Math.sin(a) * L;
    const rx = cx + Math.cos(a) * L, ry = cy + Math.sin(a) * L;
    const pan = (x: number, y: number, kids: React.ReactNode) => (
      <g>
        <line x1={x} y1={y} x2={x - 110} y2={y + 220} stroke={CREAM} strokeWidth={3} opacity={0.8} />
        <line x1={x} y1={y} x2={x + 110} y2={y + 220} stroke={CREAM} strokeWidth={3} opacity={0.8} />
        <path d={`M${x - 140} ${y + 220} Q${x} ${y + 290} ${x + 140} ${y + 220} Z`} fill="#c9a86a" />
        <g transform={`translate(${x},${y + 220})`}>{kids}</g>
      </g>
    );
    body = (
      <>
        <Bg id="g2b" />
        <path d={`M${cx} ${cy} L${cx - 90} 1000 L${cx + 90} 1000 Z`} fill="#c9a86a" />
        <rect x={cx - 160} y={990} width={320} height={26} rx={8} fill="#a8894f" />
        {pan(lx, ly, (
          <g>
            <rect x={-80} y={-110} width={160} height={110} rx={18} fill="#22262f" stroke={CREAM} strokeWidth={4} />
            <circle cx={0} cy={-55} r={34} fill="#0c1424" stroke="#5a6a86" strokeWidth={6} />
            <circle cx={52} cy={-90} r={8} fill={RED} />
          </g>
        ))}
        {pan(rx, ry, (
          <g>
            <circle cx={0} cy={-105} r={30} fill={MUTED} />
            <path d="M-55 0 C-55 -55 -30 -70 0 -70 C30 -70 55 -55 55 0 Z" fill={MUTED} />
          </g>
        ))}
        <line x1={lx} y1={ly} x2={rx} y2={ry} stroke={CREAM} strokeWidth={14} strokeLinecap="round" />
        <circle cx={cx} cy={cy} r={18} fill={AMBER} />
      </>
    );
  } else if (id === 's3a') {
    const pk = wt(3, 'photo') + 0.1;
    const fl = t < pk - 0.077 ? 0 : Math.max(0, 1 - (t - pk) / 0.22) * (t < pk ? (t - pk + 0.077) / 0.077 : 1);
    const k = EASE.standard(r(pk, 0.2));
    const s = lerp(1, 0.8, k);
    body = (
      <>
        <Bg id="g3a" />
        <g transform={`translate(540,690) scale(${s}) translate(-540,-690)`}>
          {k > 0 && <rect x={70} y={270} width={940} height={840} fill={CREAM} />}
          <g style={{filter: `saturate(${1 - 0.7 * k})`}}>
            <rect x={100} y={300} width={880} height={780} fill="#3d4f66" />
            <rect x={620} y={360} width={300} height={300} fill="#284a72" stroke="#2a2018" strokeWidth={12} />
            <Mountains x={626} y={520} w={288} h={134} />
            <path d="M210 1080 C230 860 380 820 540 815 C700 820 850 860 870 1080 Z" fill="#202a38" />
            <rect x={505} y={740} width={70} height={90} fill="#1b2430" />
            <ellipse cx={540 + Math.sin(t * 2) * 4} cy={650} rx={110} ry={126} fill="#222c3a" />
            <path d="M432 640 C430 540 650 540 648 640 C620 580 460 580 432 640 Z" fill="#141b26" />
            <rect x={100} y={1000} width={880} height={80} fill="#6a5040" opacity={0.9} />
            <rect x={100} y={300} width={880} height={780} fill="#9fc3ff" opacity={0.08} />
          </g>
          <circle cx={820} cy={355} r={14} fill={RED} opacity={0.6 + 0.4 * Math.sin(t * 8)} />
          <text x={846} y={372} fontFamily={MONO} fontWeight={700} fontSize={48} fill={CREAM}>REC</text>
        </g>
        {fl > 0 && <rect x={0} y={0} width={W} height={H} fill="#ffffff" opacity={0.85 * fl} />}
      </>
    );
  } else if (id === 's3b' || id === 's4a') {
    const s3b0 = film.plan.beats[2].lines[0].shots[1].start_s;
    const off = -120 * (t - s3b0);
    const big = id === 's4a';
    const sc = big ? 1.55 : 1;
    const fx = (i: number) => 90 + i * 300 + off;
    const plant = backOut(r(wt(3, 'answer') - 0.08, 0.15));
    const rk = wt(4, 'still') + 0.12;
    const red = r(rk - 0.15, 0.15);
    const shake = big && red >= 1 ? Math.sin((t - rk) * 70) * 9 * Math.max(0, 1 - (t - rk) / 0.35) : 0;
    const cxFocus = big ? (fx(2) + fx(3) + 260) / 2 : 540;
    const frames = [];
    for (let i = -1; i < 8; i++) {
      const x = fx(i);
      if (x < -320 || x > 1100) continue;
      const birth = clamp01((x - 700) / 200);
      frames.push(
        <g key={i}>
          <Photo x={x} y={640} w={260} h={200} v={i} tint={i === 3 ? RED : undefined} tintK={i === 3 ? red : 0} />
          {birth > 0 && birth < 1 && <rect x={x} y={640} width={260} height={200} fill="#ffffff" opacity={0.5 * (1 - birth)} />}
        </g>,
      );
    }
    const holes = [];
    for (let i = -2; i < 26; i++) {
      const x = i * 50 + (((off % 50) + 50) % 50);
      holes.push(<rect key={`a${i}`} x={x} y={604} width={22} height={14} rx={3} fill={NAVY} />);
      holes.push(<rect key={`b${i}`} x={x} y={862} width={22} height={14} rx={3} fill={NAVY} />);
    }
    const b1 = fx(1) + 130, b2 = fx(2) + 130;
    const bk = EASE.decel(r(wt(3, 'thirty') - 0.1, 0.12));
    body = (
      <>
        <Bg id="g3b" />
        <g transform={`translate(${540 + shake},740) scale(${sc}) translate(${-cxFocus},-740)`}>
          <rect x={-400} y={590} width={2000} height={300} fill="#05080e" />
          {holes}
          {frames}
          {!big && bk > 0 && (
            <g opacity={bk}>
              <path d={`M${b1} 585 L${b1} 560 L${b2} 560 L${b2} 585`} fill="none" stroke={AMBER} strokeWidth={5} />
              <line x1={(b1 + b2) / 2} y1={560} x2={(b1 + b2) / 2} y2={545} stroke={AMBER} strokeWidth={5} />
            </g>
          )}
          {plant > 0 && (
            <g transform={`translate(0,${(1 - Math.min(1, plant)) * -260})`}>
              <Flag x={fx(2) + 40} top={470} bottom={642} raise={1} color={AMBER} filled />
            </g>
          )}
          {red > 0 && (
            <g transform={`translate(0,${(1 - EASE.accel(red)) * -320})`}>
              <Flag x={fx(3) + 40} top={470} bottom={642} raise={1} color={RED} filled />
            </g>
          )}
        </g>
        {!big && <Chip x={120} y={960} text="STILLS, NOT VIDEO" k={backOut(r(wt(3, 'thirty') - 0.05, 0.22))} />}
        {!big && <Chip x={fx(2) + 150} y={440} text="WARNING" k={backOut(r(wt(3, 'questions') + 0.0, 0.22))} color={AMBER} />}
        {big && <Chip x={120} y={960} text="AUTOMATIC FAILURE" k={backOut(r(wt(4, 'update') + 0.0, 0.1))} color={RED} />}
      </>
    );
  } else if (id === 's4b') {
    const turn = e(wt(4, 'person') - 0.2, 0.3);
    const draw = e(wt(4, 'review') - 0.33, 0.45);
    const onMon = backOut(r(wt(4, 'review') + 0.07, 0.25));
    const path = 'M265 500 C265 330 520 290 650 320 C760 350 790 420 790 530';
    body = (
      <>
        <Bg id="g4b" />
        <defs>
          <mask id="loopmask">
            <path d={path} fill="none" stroke="#fff" strokeWidth={20} pathLength={1} strokeDasharray={`${draw} 1`} />
          </mask>
        </defs>
        <rect x={0} y={900} width={W} height={H} fill="#3b3f48" />
        <rect x={0} y={900} width={W} height={12} fill="#50555f" />
        <Photo x={110} y={520} w={310} h={240} v={3} tint={RED} tintK={1} />
        <Flag x={150} top={420} bottom={522} raise={1} color={RED} filled size={0.8} />
        <rect x={600} y={530} width={380} height={290} rx={12} fill="#1d222b" />
        <rect x={616} y={546} width={348} height={258} rx={4} fill="#d9e2ec" />
        {onMon > 0 && (
          <g transform={`translate(790,675) scale(${onMon}) translate(-790,-675)`}>
            <Photo x={665} y={580} w={250} h={192} v={3} tint={RED} tintK={1} />
          </g>
        )}
        <rect x={770} y={820} width={40} height={60} fill="#1d222b" />
        <rect x={720} y={876} width={140} height={18} rx={6} fill="#1d222b" />
        <path d={path} fill="none" stroke={AMBER} strokeWidth={8} strokeDasharray="4 22" strokeLinecap="round" mask="url(#loopmask)" />
        {draw > 0.95 && <path d="M772 508 L790 540 L808 508" fill="none" stroke={AMBER} strokeWidth={8} strokeLinecap="round" />}
        <g transform={`translate(${lerp(700, 760, turn)},935) rotate(${lerp(-6, 6, turn)})`}>
          <path d="M-190 300 C-180 120 -110 90 0 85 C110 90 180 120 190 300 Z" fill="#141c28" />
          <ellipse cx={lerp(-10, 14, turn)} cy={0} rx={74} ry={84} fill="#1a2330" />
          <path d="M-72 -12 C-72 -76 72 -76 72 -12 C54 -48 -54 -48 -72 -12 Z" fill="#0c121b" />
        </g>
        <Chip x={120} y={300} text="NEW IN AMENDMENT ONE" k={backOut(r(wt(4, 'disqualified') + 0.05, 0.22))} color={AMBER} />
      </>
    );
  } else if (id === 's5a' || id === 's5b') {
    const cols = 28, rows = 22, pitch = 30, x0 = 120, y0 = 330;
    const big = id === 's5b';
    const crane = big ? 1 : lerp(1.3, 1, EASE.inOut(u));
    const tiles = [];
    for (let rI = 0; rI < rows; rI++) {
      for (let c = 0; c < cols; c++) {
        const on = r(wt(5, 'counts') + 0.02 + (c + rI) * 0.028, 0.18);
        const tw = big ? 0.55 + 0.45 * Math.sin(t * 3 + (c * 13 + rI * 7) % 17) : 1;
        const x = x0 + c * pitch, y = y0 + rI * pitch;
        tiles.push(
          <g key={`${rI}-${c}`} opacity={(0.18 + 0.82 * on) * tw}>
            <rect x={x + 3} y={y + 3} width={22} height={15} rx={2} fill={on > 0.5 ? CREAM : MUTED} />
            <rect x={x} y={y + 19} width={28} height={4} rx={1} fill={on > 0.5 ? AMBER : MUTED} />
          </g>,
        );
      }
    }
    const land = r(wt(5, 'five') - 0.02, 0.09);
    body = (
      <>
        <Bg id="g5" />
        <g transform={`translate(540,660) scale(${crane}) translate(-540,-660)`} opacity={big ? 0.28 : 1}>{tiles}</g>
        {!big && <Chip x={120} y={1010} text="NOT TO SCALE" k={1} size={48} />}
        {big && land > 0 && (
          <g transform={`translate(540,690) scale(${lerp(1.25, 1, EASE.decel(land))})`} opacity={clamp01(land * 2)}>
            <text x={0} y={60} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={240} fill={CREAM}>9,645</text>
            <text x={0} y={150} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={52} letterSpacing={4} fill={CREAM}>KNOWLEDGE TESTS</text>
          </g>
        )}
        {big && <Chip x={420} y={900} text="IN 2026" k={backOut(r(wt(5, 'twenty') + 0.03, 0.22))} color={AMBER} />}
      </>
    );
  } else if (id === 's6a' || id === 's6b') {
    const pay = id === 's6b';
    const strike = e(wt(6, 'step') - 0.04, 0.14);
    const flip = r(wt(6, '4th') + 0.03, 0.2);
    const sy = pay ? Math.abs(Math.cos(Math.PI * Math.min(1, flip))) : 1;
    const showNew = pay && flip >= 0.5;
    body = (
      <>
        <Bg id="g6" />
        <Chip x={270} y={330} text="AT HOME DMV TEST" k={1} />
        <Strip off={24 * (END - t)} flags={0} />
        <g transform={`translate(540,540) scale(1,${Math.max(0.02, sy)}) translate(-540,-540)`}>
          {!showNew ? (
            <g>
              <rect x={230} y={300} width={620} height={480} rx={22} fill={CREAM} />
              <rect x={230} y={300} width={620} height={110} rx={22} fill={RED} />
              <rect x={230} y={380} width={620} height={30} fill={RED} />
              <text x={540} y={382} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={66} letterSpacing={8} fill={CREAM}>DEC</text>
              <text x={540} y={660} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={250} fill="#1a1a1a">29</text>
              <text x={540} y={742} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={36} letterSpacing={3} fill="#5a5a5a">OLD BID DEADLINE</text>
              {strike > 0 && <line x1={270} y1={690} x2={270 + 540 * strike} y2={690 - 330 * strike} stroke={RED} strokeWidth={22} strokeLinecap="round" />}
            </g>
          ) : (
            <g>
              <rect x={190} y={290} width={700} height={500} rx={22} fill={SLATE} stroke={CREAM} strokeWidth={4} />
              <rect x={190} y={290} width={700} height={106} rx={22} fill={RED} />
              <rect x={190} y={370} width={700} height={26} fill={RED} />
              <text x={540} y={368} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={62} letterSpacing={6} fill={CREAM}>BIDS DUE</text>
              <text x={540} y={590} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={190} fill={CREAM}>JAN 4</text>
              <text x={540} y={680} textAnchor="middle" fontFamily={SERIF} fontWeight={700} fontSize={84} fill={AMBER}>2027</text>
              <g opacity={backOut(r(wt(6, 'bids') + 0.03, 0.22))}>
                <text x={540} y={760} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} letterSpacing={3} fill={CREAM}>2 PM ALASKA TIME</text>
              </g>
            </g>
          )}
        </g>
      </>
    );
  }

  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      {body}
      <Caption text={(shot.plan as any).caption_chunk} k={capK} />
    </svg>
  );
};

export default V1Film;
