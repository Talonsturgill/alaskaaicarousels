import React from 'react';
import {EASE, FPS, W, H, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {AlaskaOutline} from '../../lib/akgeo';

// Round 2 layout law: every text sits inside x 120 to 900, y 240 to 1248, at 48 px or more,
// key numbers at 90 px or more. The square cut is the window y 200 to 1280, so the story lives there.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const ORANGE = '#E2563E';
const NAVY = '#0F1C2E';
const CREAM = '#F3EEDF';
const INKC = '#1B1A22';
const GOLD = '#F2C94C';
const RED = '#C9302C';

const prog = (f: number, at: number, d: number, ease = EASE.standard) => ease(clamp01((f - at) / Math.max(1, sec(d))));

/* ---------- figures ---------- */

const Snowmachine: React.FC<{x: number; y: number; s?: number; bob?: number; spray?: number; look?: number; arm?: number; breath?: number}> = ({x, y, s = 1, bob = 0, spray = 0, look = 0, arm = 0, breath = 0}) => (
  <g transform={`translate(${x} ${y + bob}) scale(${s})`}>
    {spray > 0 && (
      <g opacity={spray}>
        {[0, 1, 2, 3, 4].map((i) => (
          <circle key={i} cx={-150 - i * 30} cy={-12 - (i % 2) * 18} r={16 + i * 5} fill="#FFFFFF" opacity={0.8 - i * 0.13} />
        ))}
      </g>
    )}
    <ellipse cx={10} cy={14} rx={170} ry={12} fill="#000" opacity={0.18} />
    <rect x={-130} y={-28} width={170} height={34} rx={14} fill="#23252E" />
    {[-110, -80, -50, -20, 10].map((cx) => <circle key={cx} cx={cx} cy={-11} r={9} fill="#4A4E5C" />)}
    <path d="M 40 8 L 150 8 Q 178 6 182 -16" stroke="#2C2F38" strokeWidth={9} fill="none" strokeLinecap="round" />
    <path d="M -120 -26 L 80 -26 Q 140 -30 150 -58 L 70 -70 L 30 -104 L -60 -104 L -110 -70 Z" fill={ORANGE} />
    <path d="M -110 -70 L -60 -104 L -20 -104 L -40 -70 Z" fill="#B8402C" />
    <path d="M 30 -104 L 62 -146 L 76 -142 L 58 -100 Z" fill="#A9D8F5" />
    <rect x={-70} y={-118} width={70} height={18} rx={8} fill="#2B2D36" />
    <g transform={`rotate(${-12 * Math.max(look, arm)} -30 -112)`}>
      <path d="M -50 -112 L -10 -112 L 20 -60 L 4 -52 L -22 -92 L -50 -92 Z" fill="#1F2F4D" />
      <path d="M -58 -110 Q -66 -170 -40 -200 L 0 -200 Q 18 -168 4 -112 Z" fill="#2E4A78" transform={`translate(0 ${-breath * 3})`} />
      {/* arm: forward on the bars at 0, raised toward the stamp at 1 */}
      <g transform={`rotate(${-118 * arm} -6 -186)`}>
        <path d="M -8 -186 Q 30 -170 50 -132" stroke="#2E4A78" strokeWidth={22} fill="none" strokeLinecap="round" />
        <circle cx={52} cy={-130} r={12} fill="#14161C" />
      </g>
      <g transform={`rotate(${-38 * look} -20 -210)`}>
        <circle cx={-20} cy={-228} r={32} fill="#1D2B4A" />
        <path d="M -6 -244 Q 16 -236 14 -214 L -4 -214 Z" fill="#7FB7E0" />
      </g>
    </g>
  </g>
);

const Robot: React.FC<{x: number; y: number; s?: number; spin: number}> = ({x, y, s = 1, spin}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={14} rx={120} ry={11} fill="#000" opacity={0.18} />
    <rect x={-110} y={-36} width={220} height={44} rx={20} fill="#2A2C34" />
    {[-80, -40, 0, 40, 80].map((cx) => <circle key={cx} cx={cx} cy={-14} r={12} fill="#555A66" transform={`rotate(${spin * 40} ${cx} -14)`} />)}
    <rect x={-96} y={-112} width={192} height={78} rx={12} fill="#D9DDE3" stroke="#2A2C34" strokeWidth={3} />
    <rect x={-96} y={-70} width={192} height={12} fill={ORANGE} />
    <rect x={-6} y={-168} width={12} height={58} fill="#8A909C" />
    <rect x={-26} y={-190} width={52} height={24} rx={8} fill="#2A2C34" />
    <rect x={-22 + ((spin * 40) % 40)} y={-186} width={8} height={16} rx={3} fill={ORANGE} />
    <circle cx={84} cy={-92} r={9} fill="#7FE0B0" />
  </g>
);

// solid body, both rotors always drawn (round 1 lost a rotor disc and read half transparent)
const Drone: React.FC<{x: number; y: number; s?: number; f: number; tilt?: number}> = ({x, y, s = 1, f, tilt = 0}) => (
  <g transform={`translate(${x} ${y}) rotate(${tilt}) scale(${s})`}>
    <path d="M -70 -6 L 70 -6" stroke="#23252E" strokeWidth={10} strokeLinecap="round" />
    <rect x={-32} y={-22} width={64} height={34} rx={11} fill="#E4E8EE" stroke="#23252E" strokeWidth={4} />
    <circle cx={0} cy={16} r={9} fill="#23252E" />
    <circle cx={22} cy={-6} r={4} fill="#7FE0B0" />
    {[-70, 70].map((cx, i) => (
      <g key={cx}>
        <rect x={cx - 4} y={-24} width={8} height={20} fill="#23252E" />
        <ellipse cx={cx} cy={-26} rx={34 + 14 * Math.abs(Math.sin(f * 1.3 + i * 1.7))} ry={6} fill="#5C6472" />
        <rect x={cx - 3} y={-31} width={6} height={10} fill="#23252E" />
      </g>
    ))}
  </g>
);

const Ambulance: React.FC<{x: number; y: number; s?: number; lights: number; f: number}> = ({x, y, s = 1, lights, f}) => {
  const blink = Math.floor(f / 5) % 2 === 0;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={10} rx={190} ry={13} fill="#000" opacity={0.2} />
      <path d="M -180 -10 L -180 -170 L 70 -170 L 120 -110 L 180 -96 L 180 -10 Z" fill="#F7F7F4" stroke="#2A2C34" strokeWidth={3} />
      <path d="M 76 -160 L 116 -112 L 76 -112 Z" fill="#A9D8F5" />
      <rect x={-180} y={-70} width={360} height={18} fill={RED} />
      <rect x={-110} y={-150} width={22} height={64} fill={RED} />
      <rect x={-131} y={-129} width={64} height={22} fill={RED} />
      <circle cx={-110} cy={-8} r={30} fill="#23252E" />
      <circle cx={110} cy={-8} r={30} fill="#23252E" />
      <circle cx={-110} cy={-8} r={12} fill="#9097A3" />
      <circle cx={110} cy={-8} r={12} fill="#9097A3" />
      <rect x={-40} y={-190} width={36} height={20} rx={5} fill={lights && blink ? '#FF3B30' : '#6B2A28'} />
      <rect x={0} y={-190} width={36} height={20} rx={5} fill={lights && !blink ? '#3B8BFF' : '#26406B'} />
      {lights > 0 && <circle cx={blink ? -22 : 18} cy={-180} r={70} fill={blink ? '#FF3B30' : '#3B8BFF'} opacity={0.2} />}
    </g>
  );
};

const Wheelchair: React.FC<{x: number; y: number; s?: number; roll: number}> = ({x, y, s = 1, roll}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={8} rx={90} ry={9} fill="#000" opacity={0.18} />
    <g transform={`rotate(${roll} -10 -52)`}>
      <circle cx={-10} cy={-52} r={56} fill="none" stroke="#2A2C34" strokeWidth={10} />
      <path d="M -10 -104 L -10 0 M -62 -52 L 42 -52" stroke="#555A66" strokeWidth={4} />
    </g>
    <circle cx={64} cy={-14} r={14} fill="#2A2C34" />
    <rect x={10} y={-66} width={46} height={30} rx={6} fill="#3B6EA8" />
    <path d="M -46 -160 L -40 -64 L 40 -64" stroke="#2A2C34" strokeWidth={9} fill="none" />
    <path d="M -36 -150 Q -38 -96 -20 -78 L 30 -78 L 34 -94 L -6 -100 Q -4 -140 -12 -160 Z" fill="#5B7FA8" />
    <path d="M 30 -84 L 52 -40 L 70 -40" stroke="#1F2F4D" strokeWidth={16} fill="none" strokeLinecap="round" />
    <circle cx={-18} cy={-186} r={26} fill="#C68F6A" />
    <path d="M -44 -192 Q -18 -226 8 -194 Q -16 -206 -44 -192 Z" fill="#3A2A20" />
  </g>
);

const Worker: React.FC<{x: number; y: number; s?: number; step: number; plant: number}> = ({x, y, s = 1, step, plant}) => {
  const a = Math.sin(step) * 18;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={6} rx={60} ry={8} fill="#000" opacity={0.18} />
      <g transform={`rotate(${a} 0 -100)`}><rect x={-12} y={-100} width={24} height={100} rx={10} fill="#1F2F4D" /></g>
      <g transform={`rotate(${-a} 0 -100)`}><rect x={-12} y={-100} width={24} height={100} rx={10} fill="#2A3B5C" /></g>
      <path d="M -34 -100 L -30 -200 Q 0 -214 30 -200 L 34 -100 Z" fill="#E9C232" />
      <rect x={-34} y={-160} width={68} height={10} fill="#F4F4F0" />
      <circle cx={0} cy={-232} r={26} fill="#C68F6A" />
      <path d="M -32 -238 Q 0 -280 32 -238 L 38 -232 L -38 -232 Z" fill={ORANGE} />
      {/* round 3: the staff leans away from his face (out to the right) and comes upright as he plants it */}
      <g transform={`translate(64 ${(1 - plant) * -30}) rotate(${(1 - plant) * 14} 0 0)`}>
        <rect x={-5} y={-300} width={10} height={300} fill="#F4F4F0" />
        {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={-5} y={-300 + i * 50} width={10} height={25} fill={RED} />)}
      </g>
      <path d="M 24 -190 L 50 -150" stroke="#E9C232" strokeWidth={20} strokeLinecap="round" />
      {plant > 0 && plant < 1 && <ellipse cx={52} cy={4} rx={40 * plant} ry={8 * plant} fill="none" stroke="#FFFFFF" strokeWidth={4} opacity={1 - plant} />}
    </g>
  );
};

/* ---------- backdrops ---------- */

const FieldSky: React.FC<{road?: boolean; horizon?: number; sun?: [number, number, number]}> = ({road = false, horizon = 760, sun}) => (
  <g>
    <defs>
      <linearGradient id="v1sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#0B1626" />
        <stop offset="1" stopColor="#35507A" />
      </linearGradient>
      <linearGradient id="v1snow" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#DCE5EE" />
        <stop offset="1" stopColor="#9FB0C4" />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={W} height={horizon} fill="url(#v1sky)" />
    {[[160, 380], [300, 450], [600, 360], [760, 420], [940, 380], [860, 520], [210, 560], [640, 500]].map(([sx, sy], i) => (
      <circle key={i} cx={sx} cy={sy} r={2.5} fill="#FFFFFF" opacity={0.6} />
    ))}
    {sun && <circle cx={sun[0]} cy={sun[1]} r={sun[2]} fill={GOLD} />}
    {sun && <circle cx={sun[0]} cy={sun[1]} r={sun[2] * 1.9} fill={GOLD} opacity={0.18} />}
    <path d={`M 0 ${horizon} L 0 ${horizon - 120} L 140 ${horizon - 210} L 260 ${horizon - 130} L 420 ${horizon - 240} L 560 ${horizon - 150} L 700 ${horizon - 190} L 860 ${horizon - 120} L 1080 ${horizon - 200} L 1080 ${horizon} Z`} fill="#3A5276" />
    <path d={`M 420 ${horizon - 240} L 470 ${horizon - 190} L 440 ${horizon - 185} L 395 ${horizon - 215} Z`} fill="#C9D6E4" opacity={0.7} />
    <rect x={0} y={horizon} width={W} height={H - horizon} fill="url(#v1snow)" />
    {road && <path d={`M 0 ${horizon + 150} L 1080 ${horizon + 150} L 1080 ${horizon + 260} L 0 ${horizon + 260} Z`} fill="#7D8794" />}
    {road && [0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={40 + i * 190} y={horizon + 202} width={90} height={8} fill="#E9C232" />)}
  </g>
);

const Snowfall: React.FC<{f: number; n?: number; op?: number}> = ({f, n = 26, op = 0.55}) => (
  <g opacity={op}>
    {Array.from({length: n}).map((_, i) => {
      const x0 = (i * 397) % 1080;
      const sp = 1.2 + (i % 5) * 0.35;
      const y = (((i * 211) % 1100) + f * sp) % 1100 + 200;
      return <circle key={i} cx={x0 + Math.sin(f / 20 + i) * 14} cy={y} r={3 + (i % 3)} fill="#FFFFFF" />;
    })}
  </g>
);

const Paper: React.FC<{x: number; y: number; w: number; h: number}> = ({x, y, w, h}) => (
  <g>
    <rect x={x + 14} y={y + 18} width={w} height={h} fill="#000" opacity={0.35} />
    <rect x={x} y={y} width={w} height={h} fill={CREAM} />
  </g>
);

const Bars: React.FC<{x: number; y: number; w: number; n: number; gap?: number; seed?: number}> = ({x, y, w, n, gap = 34, seed = 1}) => (
  <g>
    {Array.from({length: n}).map((_, i) => (
      <rect key={i} x={x} y={y + i * gap} width={w * (0.72 + 0.28 * Math.abs(Math.sin(i * 2.3 + seed)))} height={12} rx={6} fill="#C9C2AE" />
    ))}
  </g>
);

// mono text, about 0.6 em per glyph; boxes are sized from that and kept inside x 120 to 900
const Label: React.FC<{x: number; y: number; text: string; k: number; size?: number; color?: string; bg?: string}> = ({x, y, text, k, size = 52, color = '#FFFFFF', bg}) => {
  if (k <= 0) return null;
  const wdt = text.length * size * 0.62 + 36;
  return (
    <g opacity={Math.min(1, k * 1.5)} transform={`translate(0 ${(1 - k) * 14})`}>
      {bg && <rect x={x - wdt / 2} y={y - size * 0.92} width={wdt} height={size * 1.3} rx={10} fill={bg} />}
      <text x={x} y={y} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={size} fill={color} letterSpacing={1}>{text}</text>
    </g>
  );
};

// the corner tag, drawn by this shot at a readable 48 px (kit tag hidden)
const Tag: React.FC = () => (
  <g>
    <rect x={120} y={244} width={400} height={66} rx={12} fill="#0B1626" opacity={0.92} stroke="#C9D6E4" strokeWidth={2} />
    <text x={140} y={293} fontFamily={MONO} fontWeight={700} fontSize={48} fill={CREAM} letterSpacing={1}>ILLUSTRATION</text>
  </g>
);

/* ---------- the map, shared by frame 0 and the payoff ---------- */

const MAPX = 200;
const MAPY = 530;
const MAPW = 680;
// Round 4 (final fact check): no claim gives Alaska's total area or where BLM land lies, so the 70 million
// acres show as an even, visibly non-geographic hatch across the whole outline (no share, no located blob),
// under the ILLUSTRATION tag. No label, no boundary.
// Round 3 (credit and payoff): the ground line sits at y 1060, clear of the music credit band (y 1083 to 1248)
const GROUND = 1060;
const RS = 0.68;

const MapScene: React.FC<{f: number; lit: number; riderX: number; spray: number; look: number; arm: number; breath: number; stamp: number; snow?: number}> = ({f, lit, riderX, spray, look, arm, breath, stamp, snow = 0}) => (
  <g>
    <rect x={0} y={0} width={W} height={H} fill={NAVY} />
    <rect x={0} y={GROUND} width={W} height={H - GROUND} fill="#1A2C45" />
    <text x={510} y={434} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={116} fill={ORANGE}>70 MILLION</text>
    <text x={510} y={500} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={52} fill="#DCE5EE">ACRES BLM MANAGES</text>
    <AlaskaOutline x={MAPX} y={MAPY} w={MAPW} fill="#E7E2D2" stroke="#1B1A22" strokeWidth={3} shadow={6} />
    <defs>
      <pattern id="v1hatch" width={26} height={26} patternUnits="userSpaceOnUse" patternTransform={`rotate(45) translate(${(f * 0.9) % 26} 0)`}>
        <rect x={0} y={0} width={7} height={26} fill={ORANGE} />
      </pattern>
    </defs>
    {/* frame 0 already shows the hatch, pale; on "seventy" it saturates and the outline rim flashes */}
    <g opacity={lerp(0.45, 1, lit)}>
      <AlaskaOutline x={MAPX} y={MAPY} w={MAPW} fill="url(#v1hatch)" stroke="none" strokeWidth={0} />
    </g>
    {lit > 0 && lit < 1 && <g opacity={1 - lit}><AlaskaOutline x={MAPX} y={MAPY} w={MAPW} fill="none" stroke="#FFFFFF" strokeWidth={8 * (1 - lit) + 2} /></g>}
    <rect x={60} y={GROUND} width={960} height={6} fill="#2C4060" />
    {snow > 0 && <Snowfall f={f} n={22} op={0.35 * snow} />}
    <Snowmachine x={riderX} y={GROUND - 4} s={RS} spray={spray} look={look} arm={arm} breath={breath} bob={Math.sin(f / 3) * (spray > 0 ? 2 : 0)} />
    {breath > 0.6 && <ellipse cx={riderX + 14 + (breath - 0.6) * 50} cy={GROUND - 4 - RS * 232 - (breath - 0.6) * 30} rx={7 + (breath - 0.6) * 30} ry={5 + (breath - 0.6) * 18} fill="#FFFFFF" opacity={(1 - breath) * 1.2} />}
    {/* the deadline stamp lands beside the rider, below the map, so the frame 0 map echo stays whole */}
    {stamp > 0 && (
      <g transform={`translate(306 992) rotate(-3) scale(${lerp(1.5, 1, stamp)})`} opacity={Math.min(1, stamp * 1.6)}>
        <rect x={-190} y={-88} width={380} height={160} rx={14} fill={CREAM} stroke={RED} strokeWidth={8} />
        <text x={0} y={-38} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={48} fill={RED}>COMMENTS DUE</text>
        <text x={0} y={50} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={100} fill={RED}>FEB 26</text>
      </g>
    )}
  </g>
);

/* ---------- the one key metaphor: one tundra line, one definition bracket ---------- */

const Bracket: React.FC<{k: number; y0?: number; y1?: number; label?: string}> = ({k, y0 = 640, y1 = 1060, label = 'OFF-HIGHWAY VEHICLE'}) => (
  <g opacity={k}>
    <rect x={110} y={y0} width={860} height={y1 - y0} rx={24} fill="none" stroke={GOLD} strokeWidth={8} strokeDasharray="30 16" />
    <rect x={510 - 340} y={y0 - 50} width={680} height={78} rx={12} fill="#0B1626" />
    <text x={510} y={y0 + 6} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={54} fill={GOLD}>{label}</text>
  </g>
);

const LeftOutside: React.FC<{k: number}> = ({k}) => (
  <g opacity={k}>
    <rect x={468} y={708} width={420} height={74} rx={12} fill="#0B1626" stroke={CREAM} strokeWidth={3} />
    <text x={678} y={764} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={54} fill={CREAM} letterSpacing={0}>LEFT OUTSIDE</text>
  </g>
);

/* ---------- the component ---------- */

const V1Ohv: React.FC<Props> = ({film, shot, frame: f}) => {
  const at = (line: string, word: string, occurrence = 1) => resolveAt({line, word, occurrence}, film.timing);
  const id = shot.shot_id;
  const s0 = shot.from;
  const s1 = shot.from + shot.dur;
  const life = clamp01((f - s0) / Math.max(1, s1 - s0));
  let push = 1;
  const mv = String(shot.move || '');
  if (/push|creep/.test(mv)) push = lerp(1, 1.04, EASE.inOut(life));
  let body: React.ReactNode = null;

  if (id === 's1a' || id === 's6b') {
    const first = id === 's1a';
    const tR = at('l1', 'riders');
    const t70 = at('l1', 'seventy');
    const tC = at('l6', 'comment');
    const tF = at('l6', 'February');
    // the share saturates on "seventy", complete by about 1.4 s (judge first_change_1_5s)
    const lit = first ? prog(f, t70 - sec(0.2), 0.3, EASE.decel) : 1;
    // frame 0: the rider is already riding (E1), throttles on "riders"
    const riderX = first ? lerp(560, 690, prog(f, 0, 2.4, EASE.decel)) : 690;
    const spray = first ? Math.max(0.35, 1 - Math.abs(f - tR) / sec(0.8)) : 0;
    // one focal motion at a time: the stamp lands on "February", the rider looks and raises his arm a beat later
    const tArm = tF + sec(0.6);
    const look = first ? 0 : prog(f, tC, 0.5) * 0.4 + prog(f, tArm - sec(0.2), 0.3) * 0.6;
    const arm = first ? 0 : prog(f, tArm, 0.35, EASE.decel);
    const breath = first ? 0 : f > tArm + sec(0.6) ? ((f - tArm) / sec(1.3)) % 1 : 0;
    const stamp = first ? 0 : prog(f, tF - sec(0.12), 0.16, EASE.decel);
    body = <MapScene f={f} lit={lit} riderX={riderX} spray={spray} look={look} arm={arm} breath={breath} stamp={stamp} snow={first ? 0 : 1} />;
  } else if (id === 's1b') {
    const tP = at('l1', 'proposed');
    const tF = at('l1', 'federal');
    const drop = prog(f, s0, 0.35, EASE.decel);
    const rin = prog(f, tF, 0.3);
    const py = lerp(-900, 0, drop);
    body = (
      <g>
        <MapScene f={f} lit={1} riderX={690} spray={0} look={0} arm={0} breath={0} stamp={0} />
        <rect x={0} y={0} width={W} height={H} fill="#000" opacity={0.35 * drop} />
        <g transform={`translate(0 ${py}) rotate(${lerp(-4, -1.5, drop)} 540 720)`}>
          <Paper x={130} y={340} w={820} h={760} />
          <text x={170} y={420} fontFamily={MONO} fontWeight={700} fontSize={48} fill="#4E4A3E" letterSpacing={2}>FEDERAL REGISTER</text>
          <rect x={170} y={440} width={460} height={4} fill={INKC} />
          <text x={170} y={510} fontFamily={SERIF} fontSize={48} fill={INKC}>Bureau of Land Management</text>
          {rin > 0 && <rect x={158} y={540} width={436} height={70} rx={8} fill="#E9C232" opacity={0.6 * rin} />}
          <text x={170} y={592} fontFamily={MONO} fontWeight={700} fontSize={52} fill={INKC}>RIN 1004-AF55</text>
          <text x={170} y={710} fontFamily={SERIF} fontWeight={800} fontSize={96} fill={INKC}>Off-Highway</text>
          <text x={170} y={810} fontFamily={SERIF} fontWeight={800} fontSize={96} fill={INKC}>Vehicles</text>
          <Bars x={170} y={850} w={700} n={3} gap={36} seed={2} />
        </g>
        {(() => {
          const k = prog(f, tP - sec(0.1), 0.15, EASE.decel);
          if (k <= 0) return null;
          return (
            <g transform={`translate(520 1010) rotate(-6) scale(${lerp(1.7, 1, k)})`} opacity={Math.min(1, k * 1.6)}>
              <rect x={-280} y={-60} width={560} height={96} rx={12} fill={CREAM} stroke={RED} strokeWidth={8} />
              <text x={0} y={8} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={60} fill={RED}>PROPOSED RULE</text>
            </g>
          );
        })()}
      </g>
    );
  } else if (id === 's2a') {
    const tD = at('l2', 'definition');
    const tFi = at('l2', 'filed');
    const hl = prog(f, tD - sec(0.15), 0.6, EASE.inOut);
    const lines = ['Off-highway vehicle means', 'any manned and unmanned', 'motorized vehicle capable', 'of, or designed for, travel', 'on or immediately over', 'land, water, or other', 'natural terrain'];
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#1B1E26" />
        <Paper x={90} y={340} w={900} h={780} />
        <text x={150} y={420} fontFamily={SERIF} fontWeight={700} fontSize={56} fill={INKC}>Definitions</text>
        <rect x={150} y={442} width={300} height={4} fill={INKC} />
        <rect x={142} y={522} width={660 * clamp01(hl * 2)} height={60} fill="#F2D64B" opacity={0.8} />
        <rect x={142} y={592} width={640 * clamp01(hl * 2 - 1)} height={60} fill="#F2D64B" opacity={0.8} />
        {lines.map((l, i) => (
          <text key={i} x={150} y={570 + i * 70} fontFamily={SERIF} fontSize={50} fill={INKC}>{l}</text>
        ))}
        {(() => {
          const k = prog(f, tFi - sec(0.1), 0.15, EASE.decel);
          if (k <= 0) return null;
          return (
            <g transform={`translate(640 1060) rotate(-5) scale(${lerp(1.7, 1, k)})`} opacity={Math.min(1, k * 1.6)}>
              <rect x={-220} y={-56} width={440} height={88} rx={12} fill={CREAM} stroke="#2A4C8C" strokeWidth={8} />
              <text x={0} y={6} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={56} fill="#2A4C8C">FILED DEC 23</text>
            </g>
          );
        })()}
      </g>
    );
  } else if (id === 's2b') {
    const tM = at('l2', 'manned');
    const tU = at('l2', 'unmanned');
    const tMo = at('l2', 'motorized');
    const tV = at('l2', 'vehicle');
    // all three already on the line at the cut (E1): the rider rides, the robot creeps, the drone sits
    const rx = lerp(240, 300, prog(f, s0, (tM - s0) / FPS + 0.4, EASE.decel));
    // round 3: one signal per word. The drone is already climbing at the cut and hovers by "covers";
    // "unmanned" moves the robot, "motorized" lands AIRCRAFT INCLUDED, "vehicle" closes the bracket.
    const bx = lerp(700, 595, prog(f, tU - sec(0.5), 0.6, EASE.decel));
    const lift = prog(f, s0, 0.9, EASE.decel);
    const dy = lerp(900, 640, lift) + Math.sin(f / 9) * 5 * lift;
    const br = prog(f, tV + sec(0.15), 0.35);
    const air = prog(f, tMo - sec(0.05), 0.2, EASE.decel);
    void tMo;
    body = (
      <g>
        <FieldSky />
        <Snowmachine x={rx} y={1000} s={0.95} spray={0.6} bob={Math.sin(f / 3) * 2} />
        <Robot x={bx} y={1000} s={0.9} spin={f / 6} />
        <Drone x={790} y={dy} s={1.2} f={f} tilt={lift > 0 && lift < 1 ? -6 : 0} />
        {lift < 0.98 && <ellipse cx={790} cy={1004} rx={90 * (1 - lift * 0.5)} ry={10} fill="#000" opacity={0.15} />}
        <Label x={510} y={430} text="AIRCRAFT INCLUDED" k={air} size={52} color={GOLD} bg="#0B1626" />
        <Bracket k={br} y0={560} y1={1060} label="ONE DEFINITION" />
      </g>
    );
  } else if (id === 's3a') {
    const tS = at('l3', 'self-driving');
    const y = lerp(980, 640, EASE.inOut(life));
    const ring = (f - (tS - sec(0.15))) / sec(0.8);
    const steer = prog(f, tS, 0.45, EASE.inOut);
    const x = lerp(540, 690, steer);
    const seen = ring > 0.35 ? 1 : 0;
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#E9EEF4" />
        {Array.from({length: 14}).map((_, i) => (
          <path key={i} d={`M 0 ${240 + i * 80} Q 540 ${210 + i * 80 + (i % 3) * 20} 1080 ${250 + i * 80}`} stroke="#D3DCE7" strokeWidth={5} fill="none" />
        ))}
        <path d={`M 440 1300 L 440 ${y + 110} Q 440 560 ${440 + (x - 540)} 380`} stroke="#C6D1DE" strokeWidth={26} fill="none" />
        <path d={`M 640 1300 L 640 ${y + 110} Q 640 560 ${640 + (x - 540)} 380`} stroke="#C6D1DE" strokeWidth={26} fill="none" />
        {/* the obstacle: a boulder on the survey track, no driver aboard to see it */}
        <g transform="translate(520 470)">
          <ellipse cx={0} cy={30} rx={110} ry={34} fill="#000" opacity={0.12} />
          <path d="M -100 30 Q -110 -40 -40 -70 Q 30 -95 90 -40 Q 120 0 100 30 Z" fill="#6E7682" />
          <path d="M -40 -70 Q 10 -80 40 -50 Q 0 -40 -30 -45 Z" fill="#A2AAB5" />
          {seen > 0 && <circle r={150} fill="none" stroke={ORANGE} strokeWidth={10} strokeDasharray="20 12" />}
        </g>
        {[0, 1, 2].map((i) => {
          const r = ring - i * 0.3;
          if (r <= 0 || r > 1.4) return null;
          return <circle key={i} cx={x} cy={y - 70} r={60 + r * 320} fill="none" stroke={ORANGE} strokeWidth={8} opacity={Math.max(0, 1 - r / 1.4)} />;
        })}
        <g transform={`translate(${x} ${y}) rotate(${steer * (1 - steer) * 40})`}>
          <rect x={-130} y={-150} width={50} height={300} rx={18} fill="#2A2C34" />
          <rect x={80} y={-150} width={50} height={300} rx={18} fill="#2A2C34" />
          <rect x={-90} y={-170} width={180} height={320} rx={22} fill="#D9DDE3" stroke="#2A2C34" strokeWidth={3} />
          <rect x={-90} y={-30} width={180} height={18} fill={ORANGE} />
          <circle cx={0} cy={-70} r={40} fill="#2A2C34" />
          <circle cx={0} cy={-70} r={14} fill={ring > 0 ? ORANGE : '#555A66'} />
          <rect x={-60} y={40} width={120} height={70} rx={10} fill="#BFC5CE" />
        </g>
      </g>
    );
  } else if (id === 's3b' || id === 's4a') {
    // the line-up: the rider's machine, an ATV, the robot and the drone inside one definition
    const s3 = id === 's3b';
    const tVe = at('l3', 'vehicles');
    const tMa = at('l3', 'machines');
    const tPr = at('l3', 'proposal');
    const t7 = at('l4', 'seven');
    const tX = at('l4', 'exclusions');
    const robotX = s3 ? lerp(930, 640, prog(f, s0, (tVe - s0) / FPS + 0.5, EASE.decel)) : 640;
    const droneY = s3 ? lerp(420, 880, prog(f, tMa - sec(0.45), 0.5, EASE.decel)) : 880;
    const look = s3 ? prog(f, at('l3', 'among') - sec(0.2), 0.4) : 1;
    const shrink = s3 ? 0 : prog(f, s0, 0.45, EASE.inOut);
    const sc = lerp(1, 0.62, shrink);
    const ty = lerp(0, -230, shrink);
    const pulse = s3 ? prog(f, tPr - sec(0.1), 0.3) : 1;
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={NAVY} />
        <g transform={`translate(${540 * (1 - sc)} ${ty + 700 * (1 - sc)}) scale(${sc})`}>
          <rect x={110} y={980} width={860} height={8} fill="#2C4060" />
          <Snowmachine x={260} y={980} s={0.72} spray={0} look={look * 0.4} bob={Math.sin(f / 3) * 1.5} />
          <g transform="translate(470 980) scale(0.62)">
            {/* ATV */}
            <ellipse cx={0} cy={10} rx={150} ry={12} fill="#000" opacity={0.2} />
            <circle cx={-90} cy={-30} r={42} fill="#23252E" /><circle cx={90} cy={-30} r={42} fill="#23252E" />
            <path d="M -130 -70 L 130 -70 L 110 -120 L -110 -120 Z" fill="#3F7D4E" />
            <rect x={-40} y={-150} width={80} height={30} rx={8} fill="#2B2D36" />
            <path d="M 60 -120 L 90 -175" stroke="#2B2D36" strokeWidth={10} strokeLinecap="round" />
          </g>
          <Robot x={robotX} y={980} s={0.62} spin={f / 6} />
          <Drone x={840} y={droneY} s={0.95} f={f} />
          <rect x={110} y={600} width={860} height={420} rx={24} fill="none" stroke={GOLD} strokeWidth={8} strokeDasharray="30 16" opacity={0.75 + 0.25 * pulse} />
          <g opacity={1 - shrink}>
            <rect x={170} y={550} width={680} height={78} rx={12} fill="#0B1626" stroke={GOLD} strokeWidth={pulse * 4} />
            <text x={510} y={606} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={54} fill={GOLD}>OFF-HIGHWAY VEHICLE</text>
          </g>
        </g>
        {shrink > 0 && (
          <g opacity={shrink}>
            <rect x={170} y={350} width={680} height={78} rx={12} fill="#0B1626" stroke={GOLD} strokeWidth={4} />
            <text x={510} y={406} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={54} fill={GOLD}>OFF-HIGHWAY VEHICLE</text>
          </g>
        )}
        {!s3 && (
          <g>
            {Array.from({length: 7}).map((_, i) => {
              // round 3: the seven tiles fall out of the bracket together on "seven" (no strike-outs:
              // an exclusion is not counted, not banned)
              const k = prog(f, t7 - sec(0.12) + sec(0.03) * i, 0.25, EASE.decel);
              const col = i % 4;
              const row = Math.floor(i / 4);
              const x = 150 + col * 200 + row * 100;
              const y = 800 + row * 170;
              return (
                <g key={i} opacity={k} transform={`translate(${x} ${y + (1 - k) * -200})`}>
                  <rect x={0} y={0} width={170} height={140} rx={16} fill="#34507A" stroke="#9FB0C4" strokeWidth={4} />
                  <g transform="translate(85 108)">
                    {i === 0 && <g transform="scale(0.34)"><Ambulance x={0} y={0} lights={0} f={f} /></g>}
                    {i === 1 && <g transform="scale(0.36)"><path d="M -180 -10 L -180 -110 L 40 -110 L 80 -60 L 180 -50 L 180 -10 Z" fill="#E4E8EE" /><circle cx={-110} cy={-6} r={30} fill="#23252E" /><circle cx={110} cy={-6} r={30} fill="#23252E" /><path d="M -60 -90 L -50 -60 L -80 -80 L -40 -80 L -70 -60 Z" fill={GOLD} /></g>}
                    {i === 2 && <g transform="scale(0.42)"><circle cx={-80} cy={-40} r={40} fill="none" stroke="#E4E8EE" strokeWidth={10} /><circle cx={80} cy={-40} r={40} fill="none" stroke="#E4E8EE" strokeWidth={10} /><path d="M -80 -40 L -20 -110 L 50 -110 L 80 -40 M -20 -110 L 10 -40 L 50 -110" stroke={GOLD} strokeWidth={10} fill="none" /><rect x={-10} y={-90} width={34} height={22} fill="#7FE0B0" /></g>}
                    {i === 3 && <g transform="scale(0.42)"><Wheelchair x={0} y={0} roll={0} /></g>}
                  </g>
                </g>
              );
            })}
            <text x={150} y={772} fontFamily={MONO} fontWeight={800} fontSize={96} fill={CREAM} opacity={prog(f, t7 - sec(0.1), 0.2)}>SEVEN</text>
            {/* T5: solid, cream on near-black, 54 px, from "exclusions" and carried into s4b */}
            {f >= tX - sec(0.05) && <LeftOutside k={prog(f, tX - sec(0.05), 0.1, EASE.decel)} />}
          </g>
        )}
      </g>
    );
  } else if (id === 's4b') {
    const tE = at('l4', 'emergency', 2);
    const tW = at('l4', 'wheelchairs');
    const tPo = at('l4', 'powered');
    const tN = at('l4', 'and', 1);
    const ax = lerp(250, 320, life);
    const lights = f >= tE - sec(0.05) ? 1 : 0;
    const cx = lerp(1200, 760, prog(f, tPo - sec(0.9), 0.9, EASE.decel));
    const r1 = prog(f, tE + sec(0.3), 0.3);
    const r2 = prog(f, tW + sec(0.1), 0.3);
    body = (
      <g>
        <FieldSky road />
        <Ambulance x={ax} y={1000} s={0.9} lights={lights} f={f} />
        <Wheelchair x={cx} y={1000} s={1.0} roll={(1200 - cx) * 0.9} />
        {r1 > 0 && <ellipse cx={ax} cy={915} rx={240 * lerp(1.2, 1, r1)} ry={140 * lerp(1.2, 1, r1)} fill="none" stroke={CREAM} strokeWidth={6} strokeDasharray="22 14" opacity={r1} />}
        {r2 > 0 && <circle cx={760} cy={905} r={150 * lerp(1.2, 1, r2)} fill="none" stroke={CREAM} strokeWidth={6} strokeDasharray="22 14" opacity={r2} />}
        {/* LEFT OUTSIDE carries over the cut from s4a so it reads for three seconds, then gives way */}
        {f < tN + sec(0.2) && <LeftOutside k={1 - prog(f, tN, 0.2)} />}
        <Label x={510} y={430} text="NOT COUNTED AS OHVS" k={prog(f, tN, 0.3)} size={52} bg="#0B1626" />
      </g>
    );
  } else if (id === 's5a') {
    // round 4 (final fact check, C19 is a plan: BLM "will send" the offer by electronic mail). s4b's dashed
    // ring turns solid into BLM's seal on an OFFER TO CONSULT card with a PLANNED chip. On "email" dashed
    // routes reach toward the row of offices and stop short: nothing lands, no window lights, nothing answers.
    const tE = at('l5', 'email');
    const shrink = prog(f, s0, 0.4, EASE.inOut);
    const cardIn = prog(f, s0 + sec(0.2), 0.3, EASE.decel);
    const chipIn = prog(f, s0 + sec(0.45), 0.25, EASE.decel);
    const route = prog(f, tE - sec(0.1), 0.5, EASE.decel);
    const ringX = lerp(760, 540, shrink);
    const ringY = lerp(905, 540, shrink);
    const lift = lerp(0, -16, route);
    const offices = [190, 365, 540, 715, 890];
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={NAVY} />
        <rect x={0} y={1060} width={W} height={H - 1060} fill="#1A2C45" />
        <rect x={60} y={1060} width={960} height={6} fill="#2C4060" />
        {offices.map((ox, i) => {
          const w = 124;
          const h = 160;
          return (
            <g key={i} transform={`translate(${ox} 1060)`}>
              <rect x={-w / 2} y={-h} width={w} height={h} rx={6} fill="#2A3B5C" stroke="#9FB0C4" strokeWidth={3} />
              {Array.from({length: 6}).map((_, j) => (
                <rect key={j} x={-w / 2 + 18 + (j % 2) * (w / 2 - 6)} y={-h + 22 + Math.floor(j / 2) * 40} width={w / 2 - 30} height={22} rx={3} fill="#3A4F70" />
              ))}
              <rect x={-16} y={-44} width={32} height={44} fill="#1B2840" />
            </g>
          );
        })}
        {/* planned routes: dashed, drawn only part way, never reaching an office */}
        {route > 0 && offices.map((ox, i) => {
          const x0 = 540;
          const y0 = 800 + lift;
          const x1 = lerp(x0, ox, 0.6 * route);
          const y1 = lerp(y0, 880, 0.6 * route);
          return <line key={`r${i}`} x1={x0} y1={y0} x2={x1} y2={y1} stroke={GOLD} strokeWidth={5} strokeDasharray="14 12" strokeDashoffset={-f * 2} strokeLinecap="round" opacity={0.9} />;
        })}
        {/* the ring, turning from a dashed cream exclusion line into the solid BLM seal */}
        {shrink < 1 && (
          <circle cx={ringX} cy={ringY} r={lerp(150, 50, shrink)} fill="none" stroke={shrink > 0.7 ? '#2A4C8C' : CREAM} strokeWidth={6} strokeDasharray={shrink > 0.7 ? '0' : '22 14'} />
        )}
        <g transform={`translate(540 ${620 + lift + Math.sin(f / 6) * 6}) rotate(${-3 * (1 - cardIn) + Math.sin(f / 9) * 1.2})`} opacity={cardIn}>
          <rect x={-224} y={-150} width={448} height={320} rx={14} fill={CREAM} stroke="#C9C2AE" strokeWidth={5} />
          <circle cx={0} cy={-80} r={50} fill="#2A4C8C" />
          <text x={0} y={-63} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={48} fill={CREAM}>BLM</text>
          <text x={0} y={50} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={48} fill="#2A4C8C">OFFER</text>
          <text x={0} y={112} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={48} fill="#2A4C8C">TO CONSULT</text>
          <g transform={`translate(150 -168) rotate(6) scale(${lerp(1.3, 1, chipIn)})`} opacity={chipIn}>
            <rect x={-130} y={-40} width={260} height={70} rx={10} fill={NAVY} stroke={GOLD} strokeWidth={5} strokeDasharray="16 10" />
            <text x={0} y={12} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={48} fill={GOLD}>PLANNED</text>
          </g>
        </g>
      </g>
    );
  } else if (id === 's5b') {
    const tH = at('l5', 'hundred');
    const tA = at('l5', 'Alaska');
    const tC = at('l5', 'Corporations');
    const lit = prog(f, tA, (tC - tA) / FPS + 0.3, EASE.inOut);
    const fade = prog(f, tC + sec(0.9), 0.8);
    const grow = prog(f, tC + sec(1.2), 0.8, EASE.inOut);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={NAVY} />
        <Label x={510} y={450} text="ABOUT 200" k={prog(f, tH, 0.3)} size={110} color={GOLD} />
        {Array.from({length: 200}).map((_, i) => {
          const col = i % 20;
          const row = Math.floor(i / 20);
          const cx = 168 + col * 36;
          const cy = 540 + row * 36;
          const key = col === 15 && row === 0;
          const order = i / 200;
          const on = lit >= order && lit > 0;
          const op = key ? 1 : 1 - fade * 0.75;
          return <circle key={i} cx={cx} cy={cy} r={key ? lerp(on ? 13 : 11, 40, grow) : on ? 13 : 11} fill={on ? GOLD : '#2C4060'} opacity={op} />;
        })}
        <text x={510} y={960} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#A9B8CC">DOTS ARE ILLUSTRATIVE</text>
      </g>
    );
  } else if (id === 's6a') {
    const tR = at('l6', 'rides');
    const tFl = at('l6', 'flies');
    const tWk = at('l6', 'works');
    // everyone is already at work at the cut (E1); each one's action peaks on its own verb
    const rx = lerp(200, 380, prog(f, s0, (tR - s0) / FPS + 0.3, EASE.inOut));
    const climb = prog(f, tFl - sec(0.35), 0.6, EASE.inOut);
    const dX = lerp(520, 590, climb);
    const dY = lerp(720, 640, climb) + Math.sin(f / 9) * 6;
    const walking = f < tWk - sec(0.15);
    const wx = lerp(930, 860, prog(f, s0, (tWk - s0) / FPS, EASE.decel));
    body = (
      <g>
        <FieldSky horizon={760} sun={[708, 540, 40]} />
        <Snowmachine x={rx} y={1010} s={0.95} spray={Math.max(0.3, 1 - Math.abs(f - tR) / sec(0.6))} bob={Math.sin(f / 3) * 2} />
        <Drone x={dX} y={dY} s={1.2} f={f} tilt={climb > 0 && climb < 1 ? -8 : 0} />
        <Worker x={wx} y={1010} s={0.95} step={walking ? f / 3 : 0} plant={prog(f, tWk - sec(0.1), 0.3)} />
      </g>
    );
  }

  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <g transform={`translate(540 700) scale(${push}) translate(-540 -700)`}>{body}</g>
      <Tag />
    </svg>
  );
};

export default V1Ohv;
