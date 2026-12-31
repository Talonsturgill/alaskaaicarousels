import React from 'react';
import {Img, staticFile} from 'remotion';
import {EASE, H, W, clamp01, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// SILT NOON, THE CHAIN OF CUSTODY. Deck Reel No.149 (2026-12-30), replan after the judge's look 1.
// Every label is centred on x 510, inside x 120 to 900, between y 340 and 1110, at least 48 px.
// The deck's own renders are plates (public/v0plates): the surface, the drawer of fifteen cards, the mooring.
const CX = 510;
const SILT = '#2E2A24';
const STEEL = '#57524A';
const STEEL_D = '#46413A';
const PAPER = '#E7DCC3';
const PAPER_D = '#D6C9AC';
const CARD = '#EFE7D4';
const MANILA = '#CDAA6C';
const MANILA_D = '#A9874E';
const TWINE = '#8A5A3C';
const INK = '#2B2620';
const RED = '#7A2418';
const WHITE = '#ECE8DC';
const BAND = '#1E1B17';
const GOLD = '#E9C77E';

const Defs: React.FC = () => (
  <defs>
    <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="14" />
    </filter>
    <filter id="blur6" x="-10%" y="-10%" width="120%" height="120%">
      <feGaussianBlur stdDeviation="6" />
    </filter>
    <linearGradient id="wat" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#7E7459" />
      <stop offset="0.5" stopColor="#554D3C" />
      <stop offset="1" stopColor="#2E2921" />
    </linearGradient>
    <linearGradient id="sand" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#5E5442" />
      <stop offset="1" stopColor="#3A3329" />
    </linearGradient>
    <linearGradient id="bel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#F3F0E7" />
      <stop offset="0.65" stopColor="#E2DDD0" />
      <stop offset="1" stopColor="#BDB5A2" />
    </linearGradient>
    <linearGradient id="win" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#A79B7E" />
      <stop offset="0.42" stopColor="#857A60" />
      <stop offset="0.43" stopColor="#5E5544" />
      <stop offset="1" stopColor="#3C352B" />
    </linearGradient>
    <radialGradient id="pool" cx="0.5" cy="0.4" r="0.7">
      <stop offset="0" stopColor="#F2D7A0" stopOpacity={0.4} />
      <stop offset="1" stopColor="#000" stopOpacity={0} />
    </radialGradient>
  </defs>
);

// The house tag, drawn here at 48 px inside the safe zone (the kit chip is hidden).
const Tag: React.FC = () => (
  <g>
    <rect x={520} y={250} width={380} height={70} rx={10} fill={BAND} opacity={0.85} />
    <text x={710} y={302} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={GOLD}>ILLUSTRATION</text>
  </g>
);

const Label: React.FC<{y: number; text: string; size?: number; k?: number; color?: string; serif?: boolean; italic?: boolean; band?: string}> = ({
  y, text, size = 52, k = 1, color = PAPER, serif = false, italic = false, band,
}) => {
  const w = Math.min(780, text.length * size * (serif ? 0.5 : 0.6) + 50);
  return (
    <g opacity={k} transform={`translate(0,${16 * (1 - k)})`}>
      {band ? <rect x={CX - w / 2} y={y - size * 0.95} width={w} height={size * 1.35} rx={8} fill={band} opacity={0.9} /> : null}
      <text x={CX} y={y} textAnchor="middle" fontFamily={serif ? SERIF : MONO} fontStyle={italic ? 'italic' : 'normal'} fontSize={size} fill={color}>{text}</text>
    </g>
  );
};

const Plate: React.FC<{src: string; zoom: number; zc: number[]; children?: React.ReactNode}> = ({src, zoom, zc, children}) => (
  <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, transformOrigin: `${zc[0]}px ${zc[1]}px`, transform: `scale(${zoom})`}}>
    <Img src={staticFile(`v0plates/${src}`)} style={{position: 'absolute', left: 0, top: 0, width: W, height: H}} />
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      {children}
    </svg>
  </div>
);

const Silt: React.FC<{f: number; n?: number; top?: number; bottom?: number}> = ({f, n = 70, top = 0, bottom = 1900}) => (
  <g>
    {Array.from({length: n}, (_, i) => {
      const x = ((i * 151 + f * (1.0 + (i % 4) * 0.7)) % 1180) - 50;
      const y = top + ((i * 97) % (bottom - top)) + 22 * Math.sin(f / 18 + i);
      return <circle key={i} cx={1080 - x} cy={y} r={2 + (i % 4)} fill="#C9BD9A" opacity={0.26} />;
    })}
  </g>
);

const Water: React.FC<{f: number}> = ({f}) => (
  <g>
    <rect x={0} y={0} width={W} height={H} fill="url(#wat)" />
    {[0, 1, 2, 3].map((i) => (
      <polygon key={i} points={`${120 + i * 260 + 40 * Math.sin(f / 25 + i)},0 ${230 + i * 260 + 40 * Math.sin(f / 25 + i)},0 ${380 + i * 230},1400 ${200 + i * 230},1400`}
        fill="#EEDDAA" opacity={0.07 + 0.04 * Math.sin(f / 16 + i * 2)} />
    ))}
    <rect x={0} y={1180} width={W} height={760} fill="url(#sand)" />
    {Array.from({length: 22}, (_, i) => {
      const y = 1200 + i * 32 + i * i * 0.9;
      const a = 6 + i * 0.6;
      const d = Array.from({length: 23}, (_, j) => `${j === 0 ? 'M' : 'L'} ${j * 50 - 10} ${y + a * Math.sin(j * 0.9 + i * 1.7)}`).join(' ');
      return <path key={i} d={d} fill="none" stroke={i % 2 ? '#7A6E57' : '#2F2A22'} strokeWidth={3 + i * 0.25} opacity={0.55} />;
    })}
    <Silt f={f} />
  </g>
);

// The beluga, facing left. Extents about -330 to 450 in x and -115 to 135 in y, times s.
const Beluga: React.FC<{x: number; y: number; s: number; f: number; rot?: number; flick?: number}> = ({x, y, s, f, rot = 0, flick = 0}) => (
  <g transform={`translate(${x},${y}) rotate(${rot + 2 * Math.sin(f / 10 + 1)}) scale(${s})`}>
    <ellipse cx={0} cy={150} rx={300} ry={26} fill="#000" opacity={0.12} filter="url(#blur6)" />
    <path d="M -300 18 C -312 -30 -290 -78 -235 -92 C -170 -110 -60 -112 60 -86 C 160 -64 240 -34 300 -14 L 300 16 C 240 34 150 70 40 80 C -80 90 -200 84 -262 58 C -282 50 -296 36 -300 18 Z" fill="url(#bel)" />
    <path d="M -250 -86 C -240 -122 -190 -128 -168 -100" fill="#EFEBE1" />
    <path d="M -300 18 C -320 22 -330 30 -322 40 C -310 50 -286 48 -270 42" fill="#E2DED2" />
    <path d="M -60 66 C 40 70 160 46 280 6" fill="none" stroke="#C9C2AF" strokeWidth={8} opacity={0.7} />
    <path d="M -120 -100 C 0 -104 120 -80 240 -40" fill="none" stroke="#FFFFFF" strokeWidth={6} opacity={0.35} />
    <g transform={`translate(300,0) rotate(${14 * Math.sin(f / 5) + 26 * flick})`}>
      <path d="M 0 -14 C 30 -18 50 -12 60 -4 L 60 4 C 50 12 30 18 0 14 Z" fill={WHITE} />
      <path d="M 50 -4 C 80 -30 120 -40 150 -36 C 130 -16 118 -4 116 0 C 118 4 130 16 150 36 C 120 40 80 30 50 4 Z" fill="#E6E2D6" />
    </g>
    <circle cx={-232} cy={2} r={7} fill="#3A372F" />
    <path d="M -296 30 C -280 36 -262 36 -246 30" fill="none" stroke="#BDB7A6" strokeWidth={4} />
    <g transform={`rotate(${10 * Math.sin(f / 7)} -130 66)`}>
      <path d="M -150 62 C -130 110 -100 132 -78 130 C -86 104 -100 80 -112 66 Z" fill="#D6CFBE" />
    </g>
  </g>
);

const Desk: React.FC<{f: number}> = ({f}) => (
  <g>
    <rect x={-20} y={-20} width={1120} height={1960} fill={STEEL} />
    {Array.from({length: 78}, (_, i) => (
      <rect key={i} x={-20} y={i * 25} width={1120} height={2} fill={i % 2 ? STEEL_D : '#615B52'} opacity={0.35} />
    ))}
    <ellipse cx={540 + 90 * Math.sin(f / 70)} cy={760 + 40 * Math.sin(f / 55)} rx={700} ry={820} fill="url(#pool)" />
    {Array.from({length: 22}, (_, i) => (
      <circle key={i} cx={(i * 137 + f * 0.6) % 1080} cy={(i * 263) % 1800 + 80 + 30 * Math.sin(f / 30 + i)} r={2 + (i % 3)} fill="#F3E2BC" opacity={0.2} />
    ))}
  </g>
);

const Rows: React.FC<{x: number; y: number; w: number; n: number; gap?: number; seed?: number; color?: string; h?: number}> = ({x, y, w, n, gap = 30, seed = 1, color = '#AFA38B', h = 10}) => (
  <g>
    {Array.from({length: n}, (_, i) => (
      <rect key={i} x={x} y={y + i * gap} width={w * (0.6 + 0.38 * (((i + seed) * 37) % 11) / 11)} height={h} fill={color} />
    ))}
  </g>
);

const FTag: React.FC<{f: number; x: number; y: number}> = ({f, x, y}) => (
  <g transform={`translate(${x},${y}) rotate(${-6 + 5 * Math.sin(f / 11)})`}>
    <path d="M 0 0 C 0 20 -6 36 -12 50" stroke={TWINE} strokeWidth={4} fill="none" />
    <g transform="translate(-260,50)">
      <path d="M 0 0 L 300 0 L 300 76 L 0 76 L -26 38 Z" fill="#E1C38A" stroke={MANILA_D} strokeWidth={2} />
      <circle cx={-4} cy={38} r={8} fill={SILT} />
      <text x={150} y={55} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK}>FISH AND GAME</text>
    </g>
  </g>
);

// The protagonist: the one Fish and Game comment, a manila folder of fifteen cards with its tag.
const Folder: React.FC<{x: number; y: number; s?: number; rot?: number; f: number; clip?: number; tag?: boolean; wet?: number}> = ({x, y, s = 1, rot = 0, f, clip = 0, tag = true, wet = 0}) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`}>
    <rect x={-250} y={-150} width={520} height={340} fill="#000" opacity={0.35} filter="url(#soft)" />
    <rect x={-260} y={-170} width={520} height={340} rx={8} fill={MANILA} stroke={MANILA_D} strokeWidth={3} />
    <rect x={-260} y={-200} width={180} height={40} rx={8} fill={MANILA} />
    {Array.from({length: 5}, (_, i) => (
      <rect key={i} x={-232 + i * 3} y={-150 + i * 4} width={470} height={290} fill={i % 2 ? PAPER : PAPER_D} stroke="#B7A988" strokeWidth={1} />
    ))}
    <Rows x={-200} y={-100} w={380} n={7} gap={34} seed={2} color="#A79C86" />
    {wet > 0 ? <rect x={-260} y={60} width={520} height={110} fill="#6E6046" opacity={0.35 * wet} /> : null}
    {clip > 0 ? (
      <g transform={`translate(0,${-158 - 40 * (1 - clip)})`} opacity={clip}>
        <path d="M -70 0 L 70 0 L 56 34 L -56 34 Z" fill="#24211D" />
        <path d="M -40 0 C -44 -40 -20 -58 0 -58 C 20 -58 44 -40 40 0" fill="none" stroke="#B9B4AA" strokeWidth={6} />
      </g>
    ) : null}
    {tag ? <g transform={`translate(200,150) scale(${1 / s}) translate(-200,-150)`}><FTag f={f} x={200} y={150} /></g> : null}
  </g>
);

// A page seen low across the desk: a trapezoid, flat text drawn over it at full size.
const LowPage: React.FC<{top: number; bottom: number; tw: number; bw: number}> = ({top, bottom, tw, bw}) => (
  <g>
    <polygon points={`${CX - bw / 2 + 30},${bottom + 40} ${CX + bw / 2 + 30},${bottom + 40} ${CX + tw / 2 + 20},${top + 20} ${CX - tw / 2 + 20},${top + 20}`} fill="#000" opacity={0.35} filter="url(#soft)" />
    <polygon points={`${CX - bw / 2},${bottom} ${CX + bw / 2},${bottom} ${CX + tw / 2},${top} ${CX - tw / 2},${top}`} fill={PAPER} />
  </g>
);

const Chain: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const at = (line: string, word: string, occurrence?: number) => resolveAt({line, word, occurrence} as never, film.timing);
  const ease = (a: number, d: number) => EASE.standard(clamp01((f - a) / sec(d)));
  const dec = (a: number, d: number) => EASE.decel(clamp01((f - a) / sec(d)));
  const local = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const id = shot.shot_id;
  let body: React.ReactNode = null;
  let plate: string | null = null;
  let zoom = 1;
  let zc = [540, 760];

  if (id === 's1-a') {
    // Frame 0 underwater: a whole beluga swims over the sand; the question is up; the comment sinks in on its word.
    const bx = 540 - (f / 45) * 60;
    const tc = at('l1', 'comment');
    const fall = EASE.decel(clamp01(f / Math.max(1, tc)));
    const fy = 60 + 390 * fall + Math.max(0, f - tc) * 0.9;
    const te = at('l1', 'endangered');
    const flick = Math.sin(Math.PI * clamp01((f - te + sec(0.1)) / sec(0.45)));
    const bubbles = clamp01((f - tc) / sec(0.8));
    zoom = 1 + 0.025 * local;
    body = (
      <g>
        <Water f={f} />
        <Beluga x={bx} y={720} s={1.1} f={f} rot={-3 * flick} flick={flick} />
        <g transform={`translate(330,${fy}) rotate(${-14 + 10 * fall + 3 * Math.sin(f / 9)})`}>
          <Folder x={0} y={0} s={0.5} f={f} wet={1} />
        </g>
        {bubbles > 0 && bubbles < 1 ? [0, 1, 2, 3, 4].map((i) => (
          <circle key={i} cx={300 + i * 18 + 8 * Math.sin(f / 4 + i)} cy={fy - 60 - bubbles * (120 + i * 40)} r={5 + (i % 3) * 3} fill="none" stroke="#EDE3C6" strokeWidth={3} opacity={(1 - bubbles) * 0.8} />
        )) : null}
        <rect x={150} y={940} width={720} height={160} rx={10} fill={BAND} opacity={0.86} />
        <text x={CX} y={1004} textAnchor="middle" fontFamily={MONO} fontSize={52} fill={PAPER}>WHAT WILL THE STATE</text>
        <text x={CX} y={1072} textAnchor="middle" fontFamily={MONO} fontSize={52} fill={GOLD}>DO WITH IT?</text>
      </g>
    );
  } else if (id === 's1-b') {
    // The deck's surface plate: the stake band on Cook, the beluga's back arcs on belugas.
    plate = 'v0_surface.jpg';
    const tb = at('l1', 'belugas');
    const up = clamp01((f - tb + sec(0.55)) / sec(1.1));
    const arc = Math.sin(Math.PI * up);
    const c1 = ease(at('l1', 'Cook') - sec(0.05), 0.25);
    zoom = 1 + 0.025 * local;
    zc = [540, 1000];
    body = (
      <g>
        <clipPath id="above">
          <rect x={0} y={0} width={W} height={1062} />
        </clipPath>
        <g clipPath="url(#above)">
          <g transform={`translate(${560 + 160 * (0.5 - up)},${1150 - 150 * arc}) scale(1.25)`}>
            <path d="M -280 60 C -200 -30 130 -46 280 40 L 280 140 L -280 140 Z" fill="url(#bel)" />
            <path d="M 60 -18 C 90 -40 120 -38 140 -16" fill="#E9E5DA" />
          </g>
        </g>
        {[0, 1, 2].map((i) => (
          <ellipse key={i} cx={420 + i * 150 + 160 * (0.5 - up)} cy={1062} rx={110 + 50 * arc} ry={9} fill="#DCD3BC" opacity={0.6 * arc} />
        ))}
        <Label y={560} text="COOK INLET AREAWIDE" size={52} k={c1} band={BAND} />
      </g>
    );
  } else if (id === 's1-c') {
    // Low across the desk: the wet comment folder lands on the oil and gas division's decision page.
    const td = at('l1', 'decision');
    const d = dec(td - sec(0.35), 0.35);
    const wet = clamp01((f - td) / sec(0.2));
    zoom = 1 + 0.03 * local;
    body = (
      <g>
        <Desk f={f} />
        <rect x={0} y={0} width={W} height={340} fill={SILT} />
        <ellipse cx={540} cy={340} rx={700} ry={40} fill="#3A352D" />
        <LowPage top={380} bottom={1560} tw={620} bw={1060} />
        <text x={CX} y={480} textAnchor="middle" fontFamily={MONO} fontSize={56} fill={INK}>DIVISION OF</text>
        <text x={CX} y={548} textAnchor="middle" fontFamily={MONO} fontSize={56} fill={INK}>OIL AND GAS</text>
        <text x={CX} y={618} textAnchor="middle" fontFamily={MONO} fontSize={48} fill="#5A4F40">2027 LEASE SALES</text>
        <text x={CX} y={770} textAnchor="middle" fontFamily={SERIF} fontSize={130} fontWeight={700} fill={INK}>Decision</text>
        {Array.from({length: 9}, (_, i) => (
          <rect key={i} x={CX - 300 - i * 18} y={840 + i * 70} width={(600 + i * 36) * (0.6 + 0.38 * ((i * 37) % 11) / 11)} height={12 + i} fill="#AFA38B" />
        ))}
        {[[-120, 80], [40, 150], [170, 60]].map(([dx, dy], i) => (
          <ellipse key={i} cx={560 + dx} cy={980 + dy} rx={46 + i * 8} ry={22 + i * 3} fill="#9C8E72" opacity={0.5 * wet} />
        ))}
        <g transform={`translate(${560 - 260 * (1 - d)},${930 - 640 * (1 - d)}) rotate(${-6 + 22 * (1 - d)}) scale(${0.72 + 0.2 * (1 - d)})`}>
          <Folder x={0} y={0} f={f} wet={1} />
        </g>
        {d < 1 ? [0, 1, 2].map((i) => (
          <circle key={i} cx={430 + i * 140} cy={930 - 640 * (1 - d) + 200 + ((f * 9 + i * 40) % 120)} r={6} fill="#B8AE96" opacity={0.7} />
        )) : null}
      </g>
    );
  } else if (id === 's2-a') {
    // The deck's drawer plate from above: fifteen cards light one by one; whose papers they are.
    plate = 'v0_drawer.jpg';
    const t0 = at('l2', 'decision');
    const t1 = at('l2', 'fifteen');
    const rows = [[636, 735], [795, 906], [975, 1095]];
    const cols = [[90, 270], [294, 474], [513, 690], [729, 909], [930, 1080]];
    const pu = ease(at('l2', 'publications') - sec(0.05), 0.25);
    zoom = 1 + 0.03 * local;
    zc = [540, 860];
    body = (
      <g>
        {rows.map(([y0, y1], r) => cols.map(([x0, x1], c) => {
          const i = r * 5 + c;
          const k = clamp01((f - (t0 + (t1 - t0) * (i / 14))) / sec(0.08));
          return (
            <g key={i} opacity={k}>
              <rect x={x0 - 4} y={y0 - 4} width={x1 - x0 + 8} height={y1 - y0 + 8} rx={4} fill="#F6D58A" opacity={0.2} />
              <rect x={x0 - 4} y={y0 - 4} width={x1 - x0 + 8} height={y1 - y0 + 8} rx={4} fill="none" stroke="#F2C66A" strokeWidth={6} />
            </g>
          );
        }))}
        <Label y={440} text="NEW ADF&G PUBLICATIONS" size={48} k={pu} band={BAND} />
      </g>
    );
  } else if (id === 's2-b') {
    // Eye level on two cards: a journal card ticked, then a federal review card ticked.
    const tj = at('l2', 'journal');
    const tf = at('l2', 'federal');
    const tick = (a: number) => clamp01((f - a) / sec(0.2));
    const lj = ease(tj - sec(0.05), 0.25);
    zoom = 1.0 + 0.03 * local;
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#5E4C34" />
        {Array.from({length: 160}, (_, i) => (
          <circle key={i} cx={(i * 211) % 1080} cy={(i * 337) % 1920} r={2 + (i % 3)} fill="#3E3224" opacity={0.5} />
        ))}
        <g filter="url(#blur6)" opacity={0.6}>
          {[0, 1, 2, 3].map((i) => <rect key={i} x={-80 + i * 320} y={1300} width={280} height={190} fill={CARD} />)}
          {[0, 1, 2, 3].map((i) => <rect key={i} x={-40 + i * 320} y={140} width={280} height={150} fill={CARD} />)}
        </g>
        <g transform="rotate(-1.5 510 560)">
          <rect x={100 + 14} y={380 + 20} width={820} height={330} fill="#000" opacity={0.35} filter="url(#soft)" />
          <rect x={100} y={380} width={820} height={330} rx={6} fill={CARD} />
          <g opacity={lj}>
            <text x={CX} y={500} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontSize={64} fill={INK}>Marine Mammal Science</text>
          </g>
          <rect x={250} y={560} width={520} height={14} fill="#B3A78F" />
          <rect x={250} y={600} width={380} height={14} fill="#C4B89E" />
          <path d="M 150 640 l 22 26 l 42 -58" fill="none" stroke={RED} strokeWidth={11} strokeDasharray="130" strokeDashoffset={130 * (1 - tick(tj))} />
        </g>
        <g transform="rotate(1.2 510 960)">
          <rect x={100 + 14} y={800 + 20} width={820} height={300} fill="#000" opacity={0.35} filter="url(#soft)" />
          <rect x={100} y={800} width={820} height={300} rx={6} fill={CARD} />
          <circle cx={290} cy={950} r={80} fill="none" stroke="#6E6450" strokeWidth={10} />
          <circle cx={290} cy={950} r={52} fill="none" stroke="#6E6450" strokeWidth={4} />
          <path d="M 260 950 l 30 -40 l 30 40 Z" fill="#6E6450" />
          <rect x={410} y={910} width={420} height={22} fill="#8F8470" />
          <rect x={410} y={956} width={300} height={16} fill="#B3A78F" />
          <path d="M 150 1060 l 22 26 l 42 -58" fill="none" stroke={RED} strokeWidth={11} strokeDasharray="130" strokeDashoffset={130 * (1 - tick(tf))} />
        </g>
      </g>
    );
  } else if (id === 's3-a') {
    // One card of the fifteen rises and turns: its title is about listening, unlike the rest.
    const t1 = at('l3', 'one');
    const td = at('l3', 'describes');
    const up = ease(t1 - sec(0.25), 0.4);
    const turn = EASE.inOut(clamp01((f - td + sec(0.1)) / sec(0.3)));
    const tagk = ease(t1 - sec(0.05), 0.2);
    zoom = 1 + 0.04 * local;
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#4E3F2C" />
        <g filter="url(#blur6)" opacity={0.75}>
          {Array.from({length: 18}, (_, i) => (
            <g key={i} transform={`translate(${60 + (i % 4) * 260},${200 + Math.floor(i / 4) * 360})`}>
              <rect x={0} y={0} width={220} height={150} fill={CARD} opacity={0.8} />
              <Rows x={20} y={30} w={170} n={4} gap={26} seed={i} color="#B3A78F" />
            </g>
          ))}
        </g>
        <g transform={`translate(${CX},${720 + 300 * (1 - up)}) scale(${(0.7 + 0.3 * up) * (0.25 + 0.75 * turn)},${0.7 + 0.3 * up}) rotate(${-2 + 4 * (1 - up)})`}>
          <rect x={-380 + 20} y={-330 + 30} width={760} height={660} fill="#000" opacity={0.5} filter="url(#soft)" />
          <rect x={-380} y={-330} width={760} height={660} rx={6} fill={CARD} />
          <g opacity={turn}>
            <text x={0} y={-160} textAnchor="middle" fontFamily={SERIF} fontSize={74} fontWeight={700} fill={INK}>ADAPTIVE</text>
            <text x={0} y={-80} textAnchor="middle" fontFamily={SERIF} fontSize={74} fontWeight={700} fill={INK}>ACOUSTIC</text>
            <text x={0} y={0} textAnchor="middle" fontFamily={SERIF} fontSize={74} fontWeight={700} fill={INK}>MONITORING</text>
            <rect x={-300} y={60} width={600} height={190} fill="#2A2620" />
            {Array.from({length: 30}, (_, c) => (
              <rect key={c} x={-296 + c * 20} y={210 - 40 * Math.abs(Math.sin(c * 0.7)) - (c > 12 && c < 18 ? 80 : 0)} width={16} height={12} fill={c > 12 && c < 18 ? WHITE : '#9C9078'} />
            ))}
          </g>
        </g>
        <g opacity={tagk} transform={`translate(0,${20 * (1 - tagk)})`}>
          <rect x={250} y={355} width={520} height={78} rx={8} fill={MANILA} stroke={MANILA_D} strokeWidth={2} />
          <text x={CX} y={410} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK}>ONE OF FIFTEEN</text>
        </g>
      </g>
    );
  } else if (id === 's3-b') {
    // The deck's mooring plate: the framework at work on the hydrophone's sound, boxing each beluga call.
    plate = 'v0_mooring.jpg';
    const th = at('l3', 'hear');
    const tw = at('l3', 'whales');
    const speed = 240 / 30;
    const calls = [th, tw + sec(0.17)];
    const noiseAt = at('l3', 'endangered') + sec(0.3);
    const head = 420;
    const xOf = (t0: number) => head + (t0 - f) * speed;
    const top = 620;
    const x0 = 130;
    const x1 = 600;
    const cols = Array.from({length: 30}, (_, c) => {
      const gc = Math.floor((f * speed) / 16) + c;
      const x = x0 + c * 16 - ((f * speed) % 16);
      if (x < x0 || x > x1 - 16) return null;
      return Array.from({length: 18}, (_, r) => {
        const low = Math.max(0, (r - 11) / 7);
        const v = 0.1 + 0.45 * low + 0.14 * (0.5 + 0.5 * Math.sin(gc * 0.37 + r * 0.9)) * (0.5 + 0.5 * Math.sin(gc * 1.31 - r * 0.21));
        return <rect key={`${c}-${r}`} x={x} y={top + r * 16} width={16} height={16} fill="#C9B98E" opacity={Math.min(0.85, v)} />;
      });
    });
    const nx = xOf(noiseAt);
    zoom = 1 + 0.03 * local;
    zc = [540, 800];
    body = (
      <g>
        <Silt f={f} n={40} />
        <g opacity={0.8}>
          <Beluga x={900 - ((f - shot.from) / 30) * 50} y={1040} s={0.3} f={f} rot={-3} />
        </g>
        <path d="M 700 760 C 660 780 640 760 600 770" stroke="#2F2C27" strokeWidth={7} fill="none" />
        <rect x={x0 - 14} y={top - 14} width={x1 - x0 + 28} height={18 * 16 + 28} rx={10} fill="#1F1C17" opacity={0.92} />
        <g>{cols}</g>
        {[0, 1, 2].map((i) => (
          nx > x0 - 200 && nx < x1 + 200 ? <rect key={i} x={Math.max(x0, nx - 120)} y={top + 200 + i * 24} width={Math.max(0, Math.min(240, x1 - Math.max(x0, nx - 120)))} height={8} rx={4} fill="#E2D3A8" opacity={0.5} /> : null
        ))}
        {calls.map((t0) => {
          const x = xOf(t0);
          return x > x0 + 40 && x < x1 - 40 ? <path key={`c${t0}`} d={`M ${x - 45} ${top + 170} C ${x - 20} ${top + 140} ${x + 10} ${top + 70} ${x + 45} ${top + 40}`} fill="none" stroke={WHITE} strokeWidth={9} strokeLinecap="round" /> : null;
        })}
        {calls.map((t0) => {
          const k = clamp01((f - t0) / sec(0.12));
          const x = xOf(t0);
          return k > 0 && x > x0 + 60 && x < x1 - 60 ? (
            <rect key={`b${t0}`} x={x - 70 - 20 * (1 - k)} y={top + 20 - 20 * (1 - k)} width={140 + 40 * (1 - k)} height={180 + 40 * (1 - k)} fill="none" stroke={MANILA} strokeWidth={7} />
          ) : null;
        })}
        <rect x={head - 2} y={top - 8} width={4} height={18 * 16 + 16} fill="#B5452F" />
        <Label y={1060} text="BELUGA CALL" size={52} k={clamp01((f - th) / sec(0.15))} color={GOLD} band={BAND} />
        <Label y={420} text="ILLUSTRATIVE," size={48} band={BAND} />
        <Label y={486} text="NOT STUDY DATA" size={48} band={BAND} />
      </g>
    );
  } else if (id === 's4-a') {
    // Overhead on the desk: the decision's four pages, read in order with a lens.
    const tr = at('l4', 'read');
    const p = clamp01((f - tr) / sec(0.9));
    const pages = [[330, 620], [690, 620], [330, 1000], [690, 1000]];
    const seg = Math.min(3, Math.floor(p * 4));
    const sp = p * 4 - seg;
    const [px, py] = pages[seg];
    const lens = {x: px - 70 + 140 * sp, y: py - 90 + 180 * sp};
    const k0 = ease(tr - sec(0.15), 0.2);
    zoom = 1 + 0.02 * local;
    body = (
      <g>
        <Desk f={f} />
        <Label y={400} text="THE DECISION" size={56} band={BAND} />
        {pages.map(([x, y], i) => (
          <g key={i} transform={`translate(${x},${y}) rotate(${[-2, 1.5, 1, -1.5][i]})`}>
            <rect x={-150 + 12} y={-170 + 18} width={300} height={340} fill="#000" opacity={0.35} filter="url(#soft)" />
            <rect x={-150} y={-170} width={300} height={340} fill={PAPER} />
            <Rows x={-120} y={-135} w={240} n={9} gap={30} seed={i * 4} />
          </g>
        ))}
        {[0, 1].map((i) => <rect key={i} x={-20} y={1300 + i * 230} width={1120} height={14} fill="#3E3A33" opacity={0.6} />)}
        <g opacity={k0} transform={`translate(${lens.x},${lens.y})`}>
          <circle r={95} fill="#F3E6C4" opacity={0.25} stroke="#2A2622" strokeWidth={14} />
          <rect x={64} y={64} width={140} height={28} rx={14} transform="rotate(45 64 64)" fill="#2A2622" />
        </g>
      </g>
    );
  } else if (id === 's4-b') {
    // One search card, one build: each term searched across the four pages, each not found.
    const terms: [string, string | null, number][] = [
      ['AI', 'ARTIFICIAL INTELLIGENCE', at('l4', 'AI')],
      ['MACHINE LEARNING', null, at('l4', 'machine')],
      ['DEEP LEARNING', null, at('l4', 'deep')],
    ];
    const ys = [535, 760, 905];
    const hd = ease(at('l4', 'find') - sec(0.1), 0.3);
    const pg = ease(at('l4', 'pages') - sec(0.1), 0.3);
    zoom = 1 + 0.05 * EASE.inOut(local);
    zc = [510, 700];
    const sweeps = terms.map(([, , a]) => clamp01((f - a - sec(0.05)) / sec(0.3)));
    const active = sweeps.findIndex((s) => s > 0 && s < 1);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={SILT} />
        <rect x={0} y={1180} width={W} height={760} fill="#5C4630" />
        {Array.from({length: 12}, (_, i) => <rect key={i} x={0} y={1200 + i * 60} width={W} height={3} fill="#4A3826" />)}
        <rect x={130 + 14} y={360 + 20} width={760} height={750} fill="#000" opacity={0.4} filter="url(#soft)" />
        <rect x={130} y={360} width={760} height={750} rx={10} fill={CARD} stroke="#BCAE8F" strokeWidth={3} />
        <circle cx={510} cy={378} r={10} fill={SILT} />
        <path d="M 510 378 C 500 300 530 240 520 150 C 515 100 525 60 520 0" stroke={TWINE} strokeWidth={4} fill="none" />
        <g opacity={hd}>
          <text x={CX} y={445} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK}>THE DECISION'S TEXT</text>
          <rect x={170} y={468} width={680} height={4} fill="#BCAE8F" />
        </g>
        {terms.map(([t, sub, a], i) => {
          const k = EASE.decel(clamp01((f - a + sec(0.1)) / sec(0.2)));
          const v = clamp01((f - a - sec(0.38)) / sec(0.12));
          const y = ys[i];
          return (
            <g key={t} opacity={k} transform={`translate(${-50 * (1 - k)},0)`}>
              <text x={CX} y={y} textAnchor="middle" fontFamily={MONO} fontSize={i === 0 ? 64 : 56} fill={INK}>{t}</text>
              {sub ? <text x={CX} y={y + 58} textAnchor="middle" fontFamily={MONO} fontSize={48} fill="#4A4136">{sub}</text> : null}
              <text x={CX} y={y + (sub ? 116 : 60)} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={RED} opacity={v}>NOT FOUND</text>
            </g>
          );
        })}
        <g opacity={pg}>
          {[0, 1, 2, 3].map((i) => {
            const x = 255 + i * 150;
            return (
              <g key={i}>
                <rect x={x} y={975} width={110} height={60} fill="#FFFFFF" stroke="#8F8470" strokeWidth={3} />
                <Rows x={x + 12} y={985} w={86} n={4} gap={12} seed={i} color="#B3A78F" h={5} />
              </g>
            );
          })}
          {active >= 0 ? <rect x={255 + 560 * sweeps[active] - 3} y={965} width={6} height={80} fill="#B5452F" /> : null}
          <text x={CX} y={1092} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK}>PAGES ONE TO FOUR</text>
        </g>
      </g>
    );
  } else if (id === 's5-a') {
    // Close on page four: the director's drawn hand signs the answer.
    const tw = at('l5', 'wrote');
    const sig = clamp01((f - tw + sec(0.08)) / sec(0.5));
    const dk = ease(at('l5', 'director') - sec(0.05), 0.25);
    const pen = {x: 250 + 520 * sig, y: 905 - 30 * Math.sin(sig * 14) * (1 - sig * 0.3)};
    zoom = 1 + 0.035 * local;
    zc = [520, 900];
    const sigPath = Array.from({length: 40}, (_, i) => {
      const t = i / 39;
      return `${i ? 'L' : 'M'} ${250 + 520 * t} ${905 - 30 * Math.sin(t * 14) * (1 - t * 0.3)}`;
    }).join(' ');
    body = (
      <g>
        <Desk f={f} />
        <rect x={60 + 16} y={340 + 24} width={960} height={1400} fill="#000" opacity={0.35} filter="url(#soft)" />
        <rect x={60} y={340} width={960} height={1400} fill={PAPER} />
        <rect x={60} y={340} width={960} height={1400} fill="url(#pool)" />
        <Rows x={140} y={600} w={760} n={5} gap={40} seed={7} color="#A89C84" h={12} />
        <rect x={230} y={940} width={580} height={4} fill={INK} />
        <path d={sigPath} fill="none" stroke="#1F2A44" strokeWidth={7} strokeLinecap="round" strokeDasharray="1400" strokeDashoffset={1400 * (1 - sig)} />
        <Rows x={140} y={1030} w={760} n={6} gap={40} seed={3} color="#B3A78F" h={12} />
        <g transform={`translate(${pen.x},${pen.y})`}>
          <path d="M 0 0 L 16 -12 L 210 220 L 188 240 Z" fill="#23211E" />
          <path d="M 120 140 C 180 120 260 150 290 210 C 310 260 280 320 220 330 C 160 340 110 300 100 240 C 95 200 100 160 120 140 Z" fill="#B88F6A" />
          <path d="M 120 150 C 100 120 92 100 104 90 C 118 82 140 110 150 140" fill="#B88F6A" />
          <path d="M 230 300 L 520 640 L 760 640 L 760 900 L 330 900 L 160 330 Z" fill="#2B2D33" />
          <path d="M 200 300 C 230 290 260 300 280 320" stroke="#E7DCC3" strokeWidth={10} fill="none" />
        </g>
        <Label y={470} text="HALEY PAINE, DIRECTOR" size={52} k={dk} band={BAND} />
      </g>
    );
  } else if (id === 's5-b') {
    // The open folder: fifteen loose cards gather and one clip closes on them for the first time.
    const tw = at('l5', 'whole');
    const g = ease(tw - sec(0.35), 0.35);
    const c = ease(tw - sec(0.08), 0.12);
    const q = ease(at('l5', 'strengthen') - sec(0.05), 0.3);
    zoom = 1 + 0.03 * local;
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={SILT} />
        <rect x={0} y={700} width={W} height={1240} fill={STEEL} />
        {Array.from({length: 50}, (_, i) => <rect key={i} x={0} y={700 + i * 25} width={W} height={2} fill={i % 2 ? STEEL_D : '#615B52'} opacity={0.35} />)}
        <rect x={0} y={700} width={W} height={10} fill="#6B655B" />
        <rect x={130 + 18} y={720 + 24} width={760} height={420} fill="#000" opacity={0.35} filter="url(#soft)" />
        <rect x={130} y={720} width={760} height={420} rx={8} fill={MANILA} stroke={MANILA_D} strokeWidth={3} />
        {Array.from({length: 15}, (_, i) => {
          const a = (i - 7) * 7;
          const r = a * (1 - g);
          const dx = (i - 7) * 26 * (1 - g);
          return (
            <g key={i} transform={`translate(${CX + dx},${900 - i * 2 * g}) rotate(${r})`}>
              <rect x={-170} y={-260} width={340} height={300} fill={i % 2 ? PAPER : PAPER_D} stroke="#B7A988" strokeWidth={1.5} />
              <rect x={-130} y={-220} width={200 + ((i * 37) % 60)} height={9} fill="#A79C86" />
              <rect x={-130} y={-196} width={140 + ((i * 53) % 90)} height={9} fill="#B8AD95" />
            </g>
          );
        })}
        <g transform={`translate(${CX},${612 - 80 * (1 - c)})`} opacity={c}>
          <path d="M -90 0 L 90 0 L 72 44 L -72 44 Z" fill="#24211D" />
          <path d="M -50 0 C -56 -50 -26 -72 0 -72 C 26 -72 56 -50 50 0" fill="none" stroke="#B9B4AA" strokeWidth={7} />
        </g>
        <g transform={`translate(${CX + 160},1000) rotate(${-4 + 4 * Math.sin(f / 11)})`}>
          <rect x={-180} y={0} width={360} height={76} rx={6} fill="#E1C38A" stroke={MANILA_D} strokeWidth={2} />
          <text x={0} y={55} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK}>FISH AND GAME</text>
        </g>
        <Label y={440} text="ALL FIFTEEN, ONE ANSWER" size={48} k={q} band={BAND} />
      </g>
    );
  } else if (id === 's5-c') {
    // Low angle on page four: the stamp presses NO SUPPLEMENT and lifts clear of a plain gloss.
    const ts = at('l5', 'supplement');
    const down = EASE.accel(clamp01((f - ts + sec(0.22)) / sec(0.22)));
    const inked = f >= ts ? 1 : 0;
    const up = EASE.decel(clamp01((f - ts - sec(0.03)) / sec(0.2)));
    const gl = ease(ts + sec(0.35), 0.3);
    zoom = 1 + 0.02 * local;
    body = (
      <g>
        <Desk f={f} />
        <rect x={0} y={0} width={W} height={330} fill={SILT} />
        <LowPage top={360} bottom={1600} tw={700} bw={1080} />
        <text x={CX} y={450} textAnchor="middle" fontFamily={MONO} fontSize={56} fill={INK}>THE DECISION</text>
        {Array.from({length: 3}, (_, i) => <rect key={i} x={CX - 280 - i * 10} y={490 + i * 34} width={(560 + i * 20) * (0.7 + 0.25 * ((i * 37) % 11) / 11)} height={11} fill="#9E927B" />)}
        <g opacity={inked} transform="translate(510,690) rotate(-4)">
          <rect x={-380} y={-95} width={760} height={170} rx={10} fill="none" stroke="#8E2A1C" strokeWidth={10} />
          <text x={0} y={30} textAnchor="middle" fontFamily={MONO} fontSize={92} fontWeight={700} fill="#8E2A1C">NO SUPPLEMENT</text>
        </g>
        <g opacity={gl}>
          <text x={CX} y={880} textAnchor="middle" fontFamily={MONO} fontSize={52} fill={INK}>NO UPDATE TO THE</text>
          <text x={CX} y={948} textAnchor="middle" fontFamily={MONO} fontSize={52} fill={INK}>2018 FINAL FINDING</text>
        </g>
        {Array.from({length: 5}, (_, i) => <rect key={i} x={CX - 400 - i * 12} y={1010 + i * 60} width={(800 + i * 24) * (0.6 + 0.35 * ((i * 53) % 11) / 11)} height={13} fill="#B3A78F" />)}
        <g transform={`translate(840,${1300 + (inked ? 6 : 0)}) rotate(8) scale(0.4)`}>
          <Folder x={0} y={0} f={f} clip={1} tag={false} />
        </g>
        <g transform={`translate(${510 + 380 * up},${690 - 760 * (1 - down) - 300 * up}) rotate(${-4 + 20 * up})`} opacity={up < 1 ? 1 : 0}>
          <rect x={-220} y={-250} width={440} height={130} rx={12} fill="#3A2E24" />
          <rect x={-60} y={-430} width={120} height={190} rx={40} fill="#5B4632" />
          <rect x={-395} y={-120} width={790} height={200} rx={10} fill="#2A2622" />
        </g>
      </g>
    );
  } else if (id === 's6-a' || id === 's6-b') {
    // Eye level at the file shelf: the comment is lowered and drops into the box; then the lid closes on it.
    const close = id === 's6-b';
    const tf = at('l6', 'file');
    const lower = clamp01((f - shot.from) / Math.max(1, tf - shot.from));
    const d = clamp01((f - tf) / sec(0.22));
    const bounce = f > tf + sec(0.22) ? 10 * Math.exp(-(f - tf - sec(0.22)) / 4) * Math.sin((f - tf) / 2) : 0;
    const hangY = close ? 900 : 420 + 80 * EASE.inOut(lower) + 400 * EASE.accel(d) + bounce;
    const lid = close ? EASE.inOut(clamp01((f - at('l6', 'drafts') + sec(0.3)) / sec(0.4))) : 0;
    const tagk = close ? ease(at('l6', 'drafts') + sec(0.34), 0.25) : 0;
    const tc = at('l6', 'Cook');
    const swim = close ? clamp01((f - tc + sec(0.6)) / sec(2.6)) : 0;
    const rise = close ? EASE.decel(clamp01((f - tc + sec(0.6)) / sec(0.6))) : 0;
    if (close) {
      zoom = 1.08 + 0.03 * local;
      zc = [510, 800];
    } else {
      zoom = 1 + 0.02 * local;
    }
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={SILT} />
        {close ? (
          <g>
            <rect x={120} y={330} width={780} height={330} fill="url(#win)" />
            <clipPath id="winclip"><rect x={120} y={330} width={780} height={330} /></clipPath>
            <g clipPath="url(#winclip)">
              {Array.from({length: 8}, (_, i) => <rect key={i} x={((i * 173 + f * 1.5) % 900) + 80} y={480 + i * 20} width={120} height={4} rx={2} fill="#C9BB98" opacity={0.35} />)}
              <clipPath id="surf"><rect x={120} y={330} width={780} height={142} /></clipPath>
              <g clipPath="url(#surf)">
                <g transform={`translate(${260 + 420 * swim},${560 - 120 * rise})`}>
                  <path d="M -200 60 C -140 -10 100 -24 200 40 L 200 140 L -200 140 Z" fill="url(#bel)" />
                </g>
              </g>
              <ellipse cx={260 + 420 * swim} cy={472} rx={150 * rise} ry={6} fill="#E3DAC3" opacity={0.5 * rise} />
            </g>
            <rect x={110} y={320} width={800} height={350} fill="none" stroke="#4A3A28" strokeWidth={20} />
            <rect x={505} y={320} width={10} height={350} fill="#4A3A28" />
          </g>
        ) : (
          [300].map((y, j) => (
            <g key={j}>
              <rect x={0} y={y} width={W} height={26} fill="#6B5A42" />
              {[0, 1, 2, 3].map((i) => (
                <rect key={i} x={-60 + i * 330} y={y - 210} width={250} height={210} fill={MANILA_D} opacity={0.75} />
              ))}
            </g>
          ))
        )}
        <rect x={0} y={1120} width={W} height={26} fill="#6B5A42" />
        {[0, 1, 2, 3].map((i) => (
          <rect key={i} x={-60 + i * 330} y={1146} width={250} height={230} fill="#7E6440" opacity={0.75} />
        ))}
        <rect x={0} y={1376} width={W} height={26} fill="#6B5A42" />
        <rect x={0} y={1402} width={W} height={540} fill="#3A3128" />
        {[0, 1, 2, 3].map((i) => (
          <rect key={i} x={-20 + i * 300} y={1430} width={230} height={260} fill="#6E5638" opacity={0.6} />
        ))}
        {!close ? <line x1={510} y1={0} x2={510 + 8 * Math.sin(f / 9)} y2={hangY - 150} stroke={TWINE} strokeWidth={4} opacity={1 - d} /> : null}
        {!close || lid < 1 ? (
          <g transform={`translate(${510 + (close ? 0 : 8 * Math.sin(f / 9) * (1 - d))},${hangY})`}>
            <Folder x={0} y={0} s={0.8} f={f} clip={1} tag={false} />
          </g>
        ) : null}
        <g>
          <path d="M 170 700 L 850 700 L 850 1120 L 170 1120 Z" fill={MANILA} />
          <path d="M 170 700 L 850 700 L 850 740 L 170 740 Z" fill={MANILA_D} />
          <rect x={210} y={800} width={600} height={170} fill={PAPER} stroke={MANILA_D} strokeWidth={4} />
          <text x={CX} y={872} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK}>NEW BEST INTEREST</text>
          <text x={CX} y={936} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK}>FINDING</text>
        </g>
        {close ? (
          <g transform={`translate(0,${-260 * (1 - lid)})`} opacity={clamp01(lid * 3)}>
            <path d="M 150 640 L 870 640 L 870 760 L 150 760 Z" fill="#B8955A" stroke={MANILA_D} strokeWidth={3} />
          </g>
        ) : null}
        {close ? (
          <g opacity={tagk} transform={`translate(0,${20 * (1 - tagk)}) rotate(${1.5 * Math.sin(f / 13)} 510 700)`}>
            <rect x={215} y={652} width={590} height={90} rx={8} fill="#E1C38A" stroke={MANILA_D} strokeWidth={2} />
            <text x={CX} y={714} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK}>RETAINED FOR REVIEW</text>
          </g>
        ) : null}
      </g>
    );
  }

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, background: SILT}}>
      {plate ? (
        <Plate src={plate} zoom={zoom} zc={zc}>{body}</Plate>
      ) : (
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
          <Defs />
          <rect x={0} y={0} width={W} height={H} fill={SILT} />
          <g transform={`translate(${zc[0]},${zc[1]}) scale(${zoom}) translate(${-zc[0]},${-zc[1]})`}>{body}</g>
        </svg>
      )}
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
        <Tag />
      </svg>
    </div>
  );
};

export default Chain;
