// 2026-12-30-velocity-2: PHONE GLOW AT HOME. Every shot is drawn here, keyed by shot_id.
// Times are the room's locked word times (room/voice_timing.json), in seconds of the film.
// No map. The phone interface is invented and plain (no app logo, ghost, copy or brand yellow).
// No skin, no nudity, no suggestive image: the detection is a plain gray blurred tile with a warning mark.
// Every text is 48 px or more, inside x 120 to 900, light on dark or dark on paper.
import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const NAVY = '#141C2B', WALL = '#1D2738', WALL2 = '#253247', SNOW = '#C9D8EC', GLASS = '#5F7FA8';
const SPRUCE = '#0E1A1F', WARM = '#F2B35E', WARM2 = '#C9803A', CREAM = '#F4EFE2', INKD = '#10141C';
const PAPER = '#ECE5D3', INK = '#1E1A14', GLOW = '#D8E8FF', TEAL = '#4FC1A8', ALERT = '#F0A23A';
const SANS = "Inter, 'DejaVu Sans', sans-serif";

// locked word times (s)
const T = {
  treasury: 0.94, due: 1.98, million: 3.29, paid: 4.99, eight: 5.78, years: 6.04,
  catch: 7.46, teens: 7.89, predicted: 8.64, beat: 9.71, birth: 10.14, typed: 10.79,
  parents: 11.95, check: 12.83, too: 13.05, models: 14.69, eighteen: 15.79,
  says: 17.99, nw: 18.53, check4: 19.59, phones: 20.40, flag: 21.20, lot: 21.73, mistake: 22.27,
  courts: 23.74, state: 24.92, approve: 25.40, february: 27.42, first: 28.13, twenty: 28.49, seven: 29.43,
  end: 31.5,
};

const E = (x: number) => EASE.standard(clamp01(x));
const ramp = (t: number, a: number, d: number) => E((t - a) / d);
// lands ON the word: starts d before it and is complete at the word
const land = (t: number, w: number, d = 0.25) => E((t - (w - d)) / d);
const bump = (t: number, w: number, up = 0.12, down = 0.7) =>
  t < w - up ? 0 : t < w ? E((t - (w - up)) / up) : 1 - E((t - w) / down);
function rng(seed: number) {
  let s = seed >>> 0;
  return () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let q = s;
    q = Math.imul(q ^ (q >>> 15), q | 1);
    q ^= q + Math.imul(q ^ (q >>> 7), q | 61);
    return ((q ^ (q >>> 14)) >>> 0) / 4294967296;
  };
}

let PIN = false;

// ---------- text plates (48 px or more) ----------
const cw = (s: string, size: number) =>
  [...s].reduce((a, c) => a + (c === ' ' ? 0.3 : /[.,']/.test(c) ? 0.32 : /[$0-9]/.test(c) ? 0.66 : /[MW]/.test(c) ? 0.9 : 0.72), 0) * size;
const Plate: React.FC<{x?: number; y: number; lines: string[]; k: number; size?: number; fill?: string; color?: string}> =
  ({x = 510, y, lines, k, size = 54, fill = INKD, color = CREAM}) => {
    if (k <= 0 || PIN) return null;
    const w = Math.max(...lines.map((l) => cw(l, size))) + 56;
    const lh = size * 1.18;
    const h = lh * lines.length + 30;
    return (
      <g opacity={k} transform={`translate(0 ${(1 - k) * 14})`}>
        <rect x={x - w / 2} y={y} width={w} height={h} rx={16} fill={fill} opacity={1} />
        {lines.map((l, i) => (
          <text key={i} x={x} y={y + 15 + lh * i + size * 0.92} textAnchor="middle" fontFamily={SANS} fontWeight={800}
            fontSize={size} letterSpacing={1} fill={color}>{l}</text>
        ))}
      </g>
    );
  };

const Tag: React.FC = () => (
  <g>
    <rect x={130} y={250} width={400} height={66} rx={33} fill={INKD} opacity={0.88} />
    <text x={330} y={299} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} letterSpacing={2} fill={CREAM}>ILLUSTRATION</text>
  </g>
);

const zoomAt = (cx: number, cy: number, s: number) => `translate(${cx} ${cy}) scale(${s}) translate(${-cx} ${-cy})`;

// ---------- snow ----------
const FLAKES = (() => {
  const r = rng(5);
  return Array.from({length: 140}, () => ({x: r() * 1300 - 100, y: r() * 2100, s: 2 + r() * 5, v: 60 + r() * 90, w: r() * 6}));
})();
const Snow: React.FC<{t: number; o?: number; scale?: number}> = ({t, o = 0.9, scale = 1}) => (
  <g opacity={o}>
    {FLAKES.map((f, i) => {
      const y = ((f.y + t * f.v) % 2100) - 100;
      const x = f.x + Math.sin(t * 0.8 + f.w) * 18;
      return <circle key={i} cx={x} cy={y} r={f.s * scale} fill={SNOW} />;
    })}
  </g>
);

// ---------- the teen, rim-lit by the window and lit from below by her phone ----------
const Teen: React.FC<{x: number; y: number; lift?: number; look?: number; glow: number; flash?: number}> =
  ({x, y, lift = 0, look = 0, glow, flash = 0}) => {
    const py = -150 - lift * 46, px = 96 - lift * 6;
    const headRot = 16 - look * 30 - lift * 4;
    return (
      <g transform={`translate(${x} ${y})`}>
        {/* hoodie torso */}
        <path d="M -96 30 C -110 -60 -100 -190 -60 -250 C -30 -280 40 -282 70 -250 C 104 -200 112 -80 100 30 Z" fill="#3B2C3E" />
        <path d="M -96 30 C -110 -60 -100 -190 -60 -250 C -48 -262 -36 -268 -24 -272 C -70 -200 -80 -80 -70 30 Z" fill={SNOW} opacity={0.22} />
        <path d="M -40 -262 C -20 -240 30 -240 50 -262" stroke="#2A1F2C" strokeWidth={14} fill="none" strokeLinecap="round" />
        {/* hood behind the neck */}
        <path d="M -62 -250 C -70 -300 -20 -318 10 -312 C 50 -306 74 -280 64 -248 Z" fill="#33253A" />
        {/* head */}
        <g transform={`rotate(${headRot} 4 -300)`}>
          <ellipse cx={8} cy={-352} rx={50} ry={58} fill="#2A1E1C" />
          <path d="M 30 -380 C 58 -366 62 -330 50 -306 C 38 -296 20 -298 14 -310 C 26 -330 28 -356 30 -380 Z" fill="#B88A74" />
          <path d="M 30 -380 C 58 -366 62 -330 50 -306 C 44 -301 36 -299 30 -300 C 40 -320 40 -350 30 -380 Z" fill={GLOW} opacity={0.35 + glow * 0.25} />
          <path d="M -44 -360 C -50 -410 0 -428 34 -406 C 52 -394 58 -378 56 -364 C 40 -386 10 -392 -20 -380 Z" fill="#1F1614" />
          <path d="M -44 -350 C -60 -330 -58 -300 -40 -290" stroke="#1F1614" strokeWidth={16} fill="none" strokeLinecap="round" />
          <path d="M 40 -344 L 48 -342" stroke="#5A3E36" strokeWidth={4} strokeLinecap="round" />
        </g>
        {/* arms to the phone */}
        <path d={`M -50 -220 C -40 -150 10 ${py + 40} ${px - 20} ${py + 16}`} stroke="#3B2C3E" strokeWidth={42} fill="none" strokeLinecap="round" />
        <path d={`M 64 -224 C 90 -180 ${px + 34} ${py + 50} ${px + 14} ${py + 20}`} stroke="#33263A" strokeWidth={40} fill="none" strokeLinecap="round" />
        {/* phone and its glow */}
        <circle cx={px} cy={py} r={170 + glow * 40 + flash * 90} fill="url(#v2glow)" opacity={0.55 + glow * 0.3 + flash * 0.25} />
        <g transform={`rotate(-18 ${px} ${py})`}>
          <rect x={px - 26} y={py - 46} width={52} height={92} rx={9} fill="#0B0E14" />
          <rect x={px - 21} y={py - 40} width={42} height={80} rx={6} fill={GLOW} opacity={0.75 + glow * 0.2 + flash * 0.05} />
        </g>
        <ellipse cx={px - 18} cy={py + 22} rx={18} ry={14} fill="#A27965" />
        <ellipse cx={px + 18} cy={py + 18} rx={16} ry={13} fill="#A27965" />
      </g>
    );
  };

// ---------- the bedroom ----------
function Room({t, flip, look, flash, lift = 0, cal = true}: {t: number; flip: number; look: number; flash: number; lift?: number; cal?: boolean}) {
  const glow = 0.85 + 0.08 * Math.sin(t * 2.3) + 0.05 * Math.sin(t * 5.1);
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={WALL} />
      <rect x={0} y={0} width={W} height={H} fill="url(#v2wall)" />
      {/* window with spruce and falling snow */}
      <g>
        <rect x={110} y={350} width={420} height={500} fill="url(#v2glass)" />
        <clipPath id="v2win"><rect x={110} y={350} width={420} height={500} /></clipPath>
        <g clipPath="url(#v2win)">
          <path d="M 110 780 C 220 760 380 770 530 755 L 530 850 L 110 850 Z" fill="#AFC3DD" />
          {[[170, 780, 1.0], [260, 760, 1.3], [380, 790, 0.9], [470, 770, 1.2]].map(([sx, sy, s], i) => (
            <path key={i} d={`M ${sx} ${sy - 260 * s} L ${sx + 60 * s} ${sy - 120 * s} L ${sx + 34 * s} ${sy - 124 * s} L ${sx + 80 * s} ${sy} L ${sx - 80 * s} ${sy} L ${sx - 34 * s} ${sy - 124 * s} L ${sx - 60 * s} ${sy - 120 * s} Z`} fill={SPRUCE} />
          ))}
          <Snow t={t} o={0.95} />
        </g>
        <rect x={110} y={350} width={420} height={500} fill="none" stroke="#2E3A4E" strokeWidth={22} />
        <line x1={320} y1={350} x2={320} y2={850} stroke="#2E3A4E" strokeWidth={14} />
        <line x1={110} y1={600} x2={530} y2={600} stroke="#2E3A4E" strokeWidth={14} />
        <rect x={90} y={850} width={460} height={26} fill="#2E3A4E" />
      </g>
      {/* snowlight falling across the wall and bed */}
      <path d="M 110 850 L 530 850 L 820 1300 L 0 1300 L 0 1000 Z" fill={SNOW} opacity={0.07} />
      {/* wall calendar */}
      {cal && <g transform="translate(600 470)">
        <rect x={0} y={0} width={200} height={230} rx={6} fill={PAPER} opacity={0.82} />
        <rect x={0} y={0} width={200} height={62} rx={6} fill="#7A2E2E" />
        {flip < 0.5 ? (
          <g opacity={1 - flip * 2}>
            <text x={100} y={50} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill={CREAM}>DEC</text>
            {Array.from({length: 20}, (_, i) => (
              <rect key={i} x={18 + (i % 5) * 34} y={80 + Math.floor(i / 5) * 34} width={26} height={24} fill="#8C8577" opacity={0.5} />
            ))}
          </g>
        ) : (
          <g opacity={(flip - 0.5) * 2}>
            <text x={100} y={50} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill={CREAM}>FEB</text>
            <text x={100} y={200} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={140} fill={INK}>1</text>
          </g>
        )}
        {flip > 0 && flip < 1 && (
          <path d={`M 0 62 L 200 62 L 200 ${62 + 168 * (1 - Math.abs(flip * 2 - 1))} L 0 ${62 + 120 * (1 - Math.abs(flip * 2 - 1))} Z`} fill="#D8D0BC" />
        )}
      </g>}
      {/* the open door to the warm hall */}
      <g>
        <rect x={840} y={330} width={240} height={760} fill="#4A3320" />
        <rect x={840} y={330} width={240} height={760} fill="url(#v2hall)" />
        <path d="M 930 520 L 1010 520 L 1030 600 L 910 600 Z" fill={WARM} />
        <circle cx={970} cy={580} r={140} fill="url(#v2lamp)" />
        <path d="M 840 330 L 800 300 L 800 1120 L 840 1090 Z" fill="#141A26" />
        <path d="M 840 1090 L 1080 1090 L 1080 1300 L 640 1300 Z" fill={WARM} opacity={0.12} />
      </g>
      {/* floor */}
      <rect x={0} y={1090} width={W} height={H - 1090} fill="#171310" />
      <ellipse cx={600} cy={1500} rx={520} ry={150} fill="#2A2230" opacity={0.8} />
      {/* bed */}
      <path d="M 0 900 L 0 1400 L 760 1400 L 760 1040 C 700 1000 600 980 520 990 L 300 990 C 200 960 80 920 0 900 Z" fill="#26324A" />
      <path d="M 0 1180 L 760 1180 L 760 1400 L 0 1400 Z" fill="#1B2438" />
      <rect x={-20} y={700} width={60} height={500} fill="#2B2230" />
      <ellipse cx={120} cy={900} rx={110} ry={56} fill="#C5CEDF" opacity={0.55} />
      <Teen x={360} y={990} glow={glow} look={look} flash={flash} lift={lift} />
      {/* blanket over her knees */}
      <path d="M 220 1000 C 320 930 430 900 520 860 C 600 840 690 900 720 1000 C 740 1080 740 1160 700 1190 L 160 1190 C 170 1100 180 1040 220 1000 Z" fill="#33456A" />
      <path d="M 420 900 C 480 870 560 850 610 860" stroke={SNOW} strokeOpacity={0.18} strokeWidth={10} fill="none" />
      {/* the phone glow spilling onto the blanket */}
      <ellipse cx={470} cy={930} rx={240} ry={90} fill={GLOW} opacity={0.08 + flash * 0.08} />
    </g>
  );
}

// ---------- the treasury ledger ----------
const ROWS = ['FIRST', 'SECOND', 'THIRD', 'FOURTH', 'FIFTH', 'SIXTH', 'SEVENTH', 'EIGHTH'];
function Ledger({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.02, E((t - from) / dur));
  const tot = land(t, T.million, 0.18);
  const yr = land(t, T.years, 0.22);
  const rowAt = (i: number) => T.paid + (i * (T.eight - T.paid)) / 7;
  return (
    <g>
    <g transform={zoomAt(540, 700, z)}>
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="#1E2A24" />
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="url(#v2desk)" />
      <g transform="rotate(-1.2 540 760)">
        <rect x={80} y={330} width={920} height={1080} rx={8} fill="#000" opacity={0.35} transform="translate(14 16)" />
        <rect x={80} y={330} width={920} height={1080} rx={8} fill={PAPER} />
        <line x1={540} y1={330} x2={540} y2={360} stroke="#B9AE95" strokeWidth={2} />
        <text x={540} y={392} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>STATE OF ALASKA</text>
        <text x={540} y={448} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>TREASURY</text>
        <line x1={140} y1={472} x2={940} y2={472} stroke="#7A2E2E" strokeWidth={4} />
        {tot > 0 && (
          <g opacity={tot} transform={zoomAt(540, 535, lerp(1.25, 1, tot))}>
            <text x={540} y={566} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={90} fill="#7A2E2E">$1,690,455.26</text>
          </g>
        )}
        <line x1={140} y1={598} x2={940} y2={598} stroke="#B9AE95" strokeWidth={3} />
        {ROWS.map((r, i) => {
          const k = ramp(t, rowAt(i) - 0.18, 0.18);
          const y = 650 + i * 52;
          return (
            <g key={r}>
              <line x1={140} y1={y + 12} x2={940} y2={y + 12} stroke="#CFC5AE" strokeWidth={2} />
              {k > 0 && (
                <g>
                  <clipPath id={`v2row${i}`}><rect x={140} y={y - 50} width={800 * k} height={66} /></clipPath>
                  <g clipPath={`url(#v2row${i})`}>
                    <text x={150} y={y} fontFamily={SANS} fontWeight={800} fontSize={48} fill={INK}>{r}</text>
                    <text x={880} y={y} textAnchor="end" fontFamily={SANS} fontWeight={800} fontSize={48} fill={INK}>{i === 0 ? '$208,622.25' : '$211,690.43'}</text>
                  </g>
                </g>
              )}
            </g>
          );
        })}
      </g>
    </g>
      <Plate y={1030} lines={['EIGHT YEARLY PAYMENTS']} k={yr} size={48} />
    </g>
  );
}

// ---------- a phone held in two hands (point of view) ----------
const PhoneBody: React.FC<{children: React.ReactNode; warm?: boolean}> = ({children, warm = false}) => (
  <g>
    <rect x={170} y={300} width={740} height={1000} rx={64} fill="#07090D" />
    <rect x={196} y={326} width={688} height={948} rx={48} fill={warm ? '#221C18' : '#161D29'} />
    {children}
    <path d="M 120 1320 C 130 1180 170 1100 220 1060 C 250 1040 270 1060 262 1100 L 236 1240 L 300 1400 L 60 1500 Z" fill={warm ? '#8E6650' : '#7C6A78'} />
    <path d="M 960 1320 C 950 1180 910 1100 860 1060 C 830 1040 810 1060 818 1100 L 844 1240 L 780 1400 L 1020 1500 Z" fill={warm ? '#8E6650' : '#7C6A78'} />
    <path d="M -40 1500 L 300 1380 L 380 1920 L -40 1920 Z" fill={warm ? '#5C4A3C' : '#3B2C3E'} />
    <path d="M 1120 1500 L 780 1380 L 700 1920 L 1120 1920 Z" fill={warm ? '#5C4A3C' : '#3B2C3E'} />
  </g>
);

function AgeCard({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.03, E((t - from) / dur));
  const pred = land(t, T.predicted, 0.3);
  const mv = land(t, T.beat, 0.22);
  const diff = land(t, T.birth, 0.22);
  const chipY = lerp(0, 270, mv);
  return (
    <g transform={zoomAt(540, 800, z)}>
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="#121826" />
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="url(#v2bedblur)" />
      <PhoneBody>
        <rect x={196} y={326} width={688} height={70} rx={30} fill="#1E2738" />
        <rect x={460} y={352} width={160} height={14} rx={7} fill="#3A4660" />
        {/* birth date field */}
        <g opacity={lerp(1, 0.42, mv)}>
          <rect x={226} y={420} width={628} height={230} rx={24} fill="#222C3E" />
          <text x={254} y={490} fontFamily={SANS} fontWeight={800} fontSize={48} fill={CREAM}>BIRTH DATE TYPED</text>
          <text x={254} y={610} fontFamily={SANS} fontWeight={800} fontSize={60} letterSpacing={8} fill="#9FB0C8">•• / •• / ••••</text>
          {mv > 0 && <line x1={248} y1={590} x2={248 + 560 * mv} y2={590} stroke="#9FB0C8" strokeWidth={6} />}
        </g>
        {/* predicted age card */}
        <rect x={226} y={690} width={628} height={240} rx={24} fill="#222C3E" stroke={TEAL} strokeWidth={lerp(0, 6, mv)} />
        <text x={254} y={760} fontFamily={SANS} fontWeight={800} fontSize={48} fill={CREAM}>PREDICTED AGE</text>
        <rect x={254} y={800} width={330} height={26} rx={13} fill="#33405A" />
        <rect x={254} y={800} width={330 * pred} height={26} rx={13} fill={TEAL} />
        {[0, 1, 2].map((i) => (
          <circle key={i} cx={290 + i * 40} cy={880} r={10} fill={TEAL} opacity={pred * (0.4 + 0.6 * Math.abs(Math.sin(t * 4 + i)))} />
        ))}
        {/* the DECIDES mark jumps from the typed date to the predicted age */}
        <g transform={`translate(0 ${chipY})`}>
          <rect x={612} y={560} width={222} height={66} rx={33} fill={TEAL} />
          <text x={723} y={610} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={48} fill={INKD}>DECIDES</text>
        </g>
      </PhoneBody>
      <Plate y={960} lines={['ONLY WHEN', 'THEY DIFFER']} k={diff} size={54} />
    </g>
  );
}

// ---------- the warm hall and the parent ----------
const Parent: React.FC<{x: number; y: number; raise: number}> = ({x, y, raise}) => {
  const py = lerp(-300, -470, raise), px = lerp(70, 64, raise);
  return (
    <g transform={`translate(${x} ${y})`}>
      <path d="M -130 400 L -120 -200 C -110 -300 -60 -340 0 -344 C 60 -340 110 -300 120 -200 L 130 400 Z" fill="#5A4636" />
      <path d="M -130 400 L -120 -200 C -112 -280 -80 -320 -40 -336 C -80 -260 -96 -100 -90 400 Z" fill={WARM} opacity={0.25} />
      <path d="M -20 -330 L 0 -200 L 20 -330" stroke="#3C2E24" strokeWidth={10} fill="none" />
      <ellipse cx={0} cy={-420} rx={62} ry={72} fill="#3A2A22" />
      <path d="M -40 -440 C -50 -380 -10 -350 30 -356 C 56 -370 62 -410 50 -450 C 20 -420 -10 -440 -40 -440 Z" fill="#B78A6E" />
      <path d="M -50 -444 C -44 -470 0 -500 50 -450" stroke={WARM} strokeOpacity={0.45} strokeWidth={8} fill="none" />
      <circle cx={-46} cy={-490} r={34} fill="#6E655E" />
      <path d="M -60 -460 C -60 -510 40 -520 62 -450 C 30 -480 -20 -486 -60 -460 Z" fill="#6E655E" />
      <path d={`M 90 -250 C 120 -170 ${px + 40} ${py + 120} ${px + 8} ${py + 30}`} stroke="#5A4636" strokeWidth={46} fill="none" strokeLinecap="round" />
      <path d={`M -90 -250 C -60 -150 ${px - 60} ${py + 140} ${px - 24} ${py + 40}`} stroke="#4E3C2F" strokeWidth={44} fill="none" strokeLinecap="round" />
      <circle cx={px - 10} cy={py} r={150 + raise * 60} fill="url(#v2glow)" opacity={0.35 + raise * 0.4} />
      <rect x={px - 30} y={py - 52} width={60} height={104} rx={10} fill="#0B0E14" />
      <rect x={px - 24} y={py - 46} width={48} height={92} rx={6} fill={GLOW} opacity={0.6 + raise * 0.35} />
      <ellipse cx={px - 10} cy={py + 40} rx={22} ry={16} fill="#A57E66" />
    </g>
  );
};
function Hall({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.04, E((t - from) / dur));
  const raise = land(t, T.check, 0.35);
  const gk = land(t, T.too, 0.2);
  return (
    <g transform={zoomAt(540, 800, z)}>
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="#4A3424" />
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="url(#v2hallwall)" />
      {/* the teen's door at the right, blue glow inside */}
      <rect x={820} y={360} width={300} height={840} fill="#2A3550" />
      <rect x={820} y={360} width={300} height={840} fill={GLOW} opacity={0.12} />
      <rect x={800} y={340} width={30} height={880} fill="#2B1E15" />
      {/* lamp on a hall table */}
      <rect x={60} y={980} width={300} height={24} fill="#2B1E15" />
      <rect x={90} y={1004} width={16} height={260} fill="#2B1E15" />
      <rect x={314} y={1004} width={16} height={260} fill="#2B1E15" />
      <rect x={196} y={820} width={22} height={160} fill="#6B4A2A" />
      <path d="M 130 700 L 290 700 L 330 830 L 90 830 Z" fill={WARM} />
      <circle cx={210} cy={770} r={260} fill="url(#v2lamp)" />
      <rect x={-60} y={1260} width={W + 120} height={700} fill="#24170F" />
      <Parent x={560} y={1000} raise={raise} />
      <Plate y={350} lines={['PARENT OR GUARDIAN']} k={gk} size={54} />
    </g>
  );
}

// ---------- the age prediction model at work on the parent's phone ----------
function Model({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.035, E((t - from) / dur));
  const run = ramp(t, T.models - 0.1, 0.3);
  const settle = land(t, T.eighteen, 0.3);
  const sweep = 0.5 + 0.45 * Math.sin((t - T.models) * 5.2);
  const pos = run <= 0 ? 0.08 : lerp(lerp(0.08, sweep, run), 0.8, settle);
  const x0 = 250, x1 = 830, zone = 470;
  const nx = lerp(x0, x1, pos);
  return (
    <g transform={zoomAt(540, 800, z)}>
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="#3E2B1E" />
      <circle cx={180} cy={420} r={520} fill="url(#v2lamp)" />
      <PhoneBody warm>
        <text x={540} y={430} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={CREAM}>AGE PREDICTION</text>
        <text x={540} y={492} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={CREAM}>MODEL</text>
        {/* three reading bars: the model reading its signals */}
        {[0, 1, 2].map((i) => {
          const v = run * (0.35 + 0.6 * Math.abs(Math.sin(t * (3.1 + i * 1.3) + i))) * (1 - settle * 0.5) + settle * 0.5;
          return (
            <g key={i}>
              <rect x={260} y={560 + i * 60} width={560} height={30} rx={15} fill="#3A3029" />
              <rect x={260} y={560 + i * 60} width={560 * v} height={30} rx={15} fill={lerp(0, 1, settle) > 0.5 ? TEAL : '#C9A27A'} />
            </g>
          );
        })}
        {/* the age scale */}
        <rect x={x0} y={860} width={x1 - x0} height={40} rx={20} fill="#3A3029" />
        <rect x={zone} y={860} width={x1 - zone} height={40} rx={20} fill={TEAL} opacity={0.25 + settle * 0.75} />
        {Array.from({length: 11}, (_, i) => (
          <line key={i} x1={x0 + i * 58} y1={912} x2={x0 + i * 58} y2={936} stroke="#9C8D7E" strokeWidth={4} />
        ))}
        <line x1={zone} y1={840} x2={zone} y2={960} stroke={CREAM} strokeWidth={6} />
        <text x={(zone + x1) / 2} y={1010} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={settle > 0.5 ? TEAL : '#B9AA98'}>18 OR OLDER</text>
        {/* the needle */}
        <path d={`M ${nx} 846 L ${nx - 18} 816 L ${nx + 18} 816 Z`} fill={CREAM} />
        <line x1={nx} y1={846} x2={nx} y2={912} stroke={CREAM} strokeWidth={8} />
        {settle > 0 && <circle cx={nx} cy={880} r={30 + 50 * settle} fill="none" stroke={TEAL} strokeWidth={8 * (1 - settle) + 1} opacity={1 - settle * 0.7} />}
      </PhoneBody>
    </g>
  );
}

// ---------- the settlement page ----------
function Doc({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.03, E((t - from) / dur));
  const hl = land(t, T.says, 0.35);
  const mo = land(t, T.nw, 0.2);
  const bars = [[700, 640], [700, 600], [700, 660]];
  return (
    <g transform={zoomAt(540, 760, z)}>
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="#2A1F17" />
      <circle cx={900} cy={300} r={700} fill="url(#v2lamp)" opacity={0.7} />
      <g transform="rotate(1.5 540 760)">
        <rect x={90} y={330} width={900} height={1100} rx={6} fill="#000" opacity={0.35} transform="translate(14 16)" />
        <rect x={90} y={330} width={900} height={1100} rx={6} fill={PAPER} />
        <text x={540} y={410} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>SETTLEMENT AGREEMENT</text>
        <line x1={150} y1={440} x2={930} y2={440} stroke={INK} strokeWidth={3} />
        {[480, 516, 552, 588].map((y, i) => <rect key={y} x={150} y={y} width={bars[i % 3][1]} height={16} rx={4} fill="#C3B9A3" />)}
        {/* highlighter under the agreement's words */}
        <rect x={140} y={630} width={660 * hl} height={70} fill="#F3D64A" opacity={0.85} />
        <rect x={140} y={706} width={720 * clamp01(hl * 1.6 - 0.6)} height={70} fill="#F3D64A" opacity={0.85} />
        <text x={150} y={686} fontFamily={SANS} fontWeight={800} fontSize={52} fill={INK}>PRIVACY-SAFE,</text>
        <text x={150} y={762} fontFamily={SANS} fontWeight={800} fontSize={52} fill={INK}>ON-DEVICE FEATURES</text>
        {[810, 846, 882, 918, 954].map((y, i) => <rect key={y} x={150} y={y} width={bars[i % 3][0] - i * 30} height={16} rx={4} fill="#C3B9A3" />)}
      </g>
      <Plate y={1000} lines={['WITHIN 18 MONTHS']} k={mo} size={56} />
    </g>
  );
}

// ---------- her photo tiles, overhead on the blanket ----------
const Fish = () => (
  <g>
    <rect width={180} height={180} fill="#3E6E8E" />
    <path d="M 30 92 C 60 56 120 56 146 92 C 120 126 60 126 30 92 Z" fill="#D98A6A" />
    <path d="M 146 92 L 170 66 L 170 118 Z" fill="#D98A6A" />
    <circle cx={58} cy={86} r={6} fill="#1A1A1A" />
  </g>
);
const Snowman = () => (
  <g>
    <rect width={180} height={180} fill="#2D4466" />
    <circle cx={90} cy={130} r={38} fill="#EEF2F8" />
    <circle cx={90} cy={74} r={26} fill="#EEF2F8" />
    <path d="M 90 76 L 112 80 L 90 84 Z" fill="#E08A3A" />
    <rect x={70} y={40} width={40} height={14} fill="#1A1A1A" />
    <rect x={78} y={18} width={24} height={24} fill="#1A1A1A" />
  </g>
);
const Spruce = () => (
  <g>
    <rect width={180} height={180} fill="#9DB4CF" />
    <path d="M 90 20 L 130 90 L 112 88 L 146 160 L 34 160 L 68 88 L 50 90 Z" fill="#1F3A30" />
  </g>
);
const Sled = () => (
  <g>
    <rect width={180} height={180} fill="#C9D6E6" />
    <rect x={30} y={88} width={120} height={22} rx={6} fill="#B0433A" />
    <path d="M 26 124 L 150 124 C 166 124 166 104 156 100" stroke="#3A3A3A" strokeWidth={7} fill="none" />
    <line x1={50} y1={110} x2={50} y2={124} stroke="#3A3A3A" strokeWidth={6} />
    <line x1={126} y1={110} x2={126} y2={124} stroke="#3A3A3A" strokeWidth={6} />
  </g>
);
const Mug = () => (
  <g>
    <rect width={180} height={180} fill="#6B4E3A" />
    <rect x={50} y={60} width={64} height={80} rx={8} fill="#E7E0D0" />
    <path d="M 114 76 C 140 76 140 120 114 120" stroke="#E7E0D0" strokeWidth={10} fill="none" />
    <path d="M 70 50 C 64 36 78 30 72 16" stroke="#E7E0D0" strokeWidth={4} fill="none" opacity={0.6} />
  </g>
);
const Aurora = () => (
  <g>
    <rect width={180} height={180} fill="#0F1A2E" />
    <path d="M 0 90 C 40 40 90 110 180 50 L 180 80 C 100 130 50 70 0 120 Z" fill="#5FD3A0" opacity={0.75} />
    <path d="M 0 150 L 60 120 L 110 140 L 180 110 L 180 180 L 0 180 Z" fill="#0A1018" />
  </g>
);
const Dog = () => (
  <g>
    <rect width={180} height={180} fill="#8FA7B8" />
    <ellipse cx={90} cy={120} rx={52} ry={34} fill="#3A2C22" />
    <circle cx={128} cy={84} r={24} fill="#3A2C22" />
    <path d="M 118 64 L 124 46 L 134 64 Z" fill="#3A2C22" />
    <path d="M 40 112 C 24 98 22 86 28 78" stroke="#3A2C22" strokeWidth={10} fill="none" strokeLinecap="round" />
  </g>
);
const Moon = () => (
  <g>
    <rect width={180} height={180} fill="#1C2A44" />
    <circle cx={110} cy={70} r={30} fill="#E9E4C8" />
    <path d="M 0 140 C 50 120 120 150 180 130 L 180 180 L 0 180 Z" fill="#D6DEEA" />
  </g>
);
const Gray = () => (
  <g>
    <rect width={180} height={180} fill="#8A8F96" />
    <rect width={180} height={180} fill="url(#v2grayblur)" />
  </g>
);
const TILESET = [Aurora, Spruce, Sled, Fish, Gray, Mug, Dog, Moon, Snowman];
const Warn: React.FC<{k: number}> = ({k}) => (
  <g opacity={k} transform={`translate(90 90) scale(${lerp(1.4, 1, k)}) translate(-90 -90)`}>
    <rect width={180} height={180} fill="#5E636B" opacity={0.55} />
    <rect x={3} y={3} width={174} height={174} fill="none" stroke={ALERT} strokeWidth={8} />
    <path d="M 90 42 L 138 128 L 42 128 Z" fill={ALERT} stroke={INKD} strokeWidth={4} strokeLinejoin="round" />
    <rect x={85} y={68} width={10} height={34} rx={4} fill={INKD} />
    <circle cx={90} cy={114} r={6} fill={INKD} />
  </g>
);
function Tiles({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.035, E((t - from) / dur));
  const scanY = lerp(0, 1, clamp01((t - (T.check4 - 0.05)) / 0.9));
  const scanOn = t > T.check4 - 0.05 && t < T.check4 + 1.0;
  const f1 = land(t, T.flag, 0.18);
  const f2 = land(t, T.lot, 0.18);
  const rate = land(t, T.mistake, 0.22);
  const gx = 255, gy = 520, step = 196;
  return (
    <g transform={zoomAt(540, 800, z)}>
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="#22304A" />
      {Array.from({length: 12}, (_, i) => (
        <rect key={i} x={-60 + (i % 4) * 300} y={-60 + Math.floor(i / 4) * 700} width={300} height={700} fill={i % 2 ? '#263656' : '#1F2C46'} />
      ))}
      <g transform="rotate(-4 540 820)">
        <rect x={210} y={360} width={660} height={1000} rx={60} fill="#000" opacity={0.4} transform="translate(18 20)" />
        <rect x={210} y={360} width={660} height={1000} rx={60} fill="#07090D" />
        <rect x={232} y={382} width={616} height={956} rx={44} fill="#161D29" />
        <rect x={232} y={382} width={616} height={110} rx={40} fill="#1E2738" />
        <rect x={470} y={430} width={140} height={14} rx={7} fill="#3A4660" />
        {TILESET.map((Tile, i) => {
          const x = gx + (i % 3) * step, y = gy + Math.floor(i / 3) * step;
          const k = i === 4 ? f1 : i === 3 || i === 8 ? f2 : 0;
          return (
            <g key={i} transform={`translate(${x} ${y})`}>
              <Tile />
              {k > 0 && <Warn k={k} />}
            </g>
          );
        })}
        {scanOn && (
          <g>
            <rect x={240} y={gy - 20 + scanY * 620} width={600} height={10} fill={TEAL} opacity={0.9} />
            <rect x={240} y={gy - 80 + scanY * 620} width={600} height={60} fill={TEAL} opacity={0.15} />
          </g>
        )}
        <rect x={232} y={1130} width={616} height={208} rx={0} fill="#161D29" />
      </g>
      <Plate y={330} lines={['SIGNIFICANT FALSE', 'POSITIVE RATE']} k={rate} size={56} />
    </g>
  );
}

// ---------- the courthouse door at night ----------
function Court({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.06, E((t - from) / dur));
  const box = land(t, T.approve, 0.35);
  const need = land(t, T.state, 0.22);
  return (
    <g>
      <g transform={zoomAt(540, 860, z)}>
        <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="#0F1626" />
        <rect x={-60} y={-60} width={W + 120} height={700} fill="url(#v2night)" />
        {/* pediment and columns */}
        <path d="M 20 560 L 540 380 L 1060 560 Z" fill="#3A4458" />
        <rect x={20} y={560} width={1040} height={40} fill="#4A5468" />
        {[60, 230, 790, 960].map((x) => (
          <g key={x}>
            <rect x={x} y={600} width={70} height={620} fill="#4C566B" />
            <rect x={x} y={600} width={18} height={620} fill={SNOW} opacity={0.12} />
          </g>
        ))}
        <rect x={20} y={600} width={1040} height={620} fill="#2C3446" opacity={0.6} />
        {/* the door, lamp-lit */}
        <rect x={350} y={640} width={380} height={580} fill="#3B2A1C" />
        <rect x={370} y={660} width={160} height={560} fill="#4A3524" />
        <rect x={550} y={660} width={160} height={560} fill="#4A3524" />
        <circle cx={540} cy={620} r={260} fill="url(#v2lamp)" />
        <rect x={520} y={590} width={40} height={40} rx={6} fill={WARM} />
        {/* the notice pinned on the door */}
        <g transform="rotate(-1.5 540 860)">
          <rect x={330} y={700} width={420} height={330} rx={4} fill={PAPER} />
          <circle cx={540} cy={716} r={8} fill="#7A2E2E" />
          <text x={540} y={790} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={52} fill={INK}>SETTLEMENT</text>
          {[820, 850].map((y) => <rect key={y} x={370} y={y} width={340} height={14} rx={4} fill="#C3B9A3" />)}
          {/* the empty approval box draws its outline */}
          <path d={`M 400 890 L 680 890 L 680 1000 L 400 1000 Z`} fill="none" stroke="#7A2E2E" strokeWidth={8}
            strokeDasharray={780} strokeDashoffset={780 * (1 - box)} />
        </g>
        {/* steps under snow */}
        {[0, 1, 2].map((i) => (
          <rect key={i} x={-60 + i * 40} y={1220 + i * 60} width={W + 120 - i * 80} height={60} fill={i % 2 ? '#B7C6DA' : '#C9D6E6'} />
        ))}
        <rect x={-60} y={1400} width={W + 120} height={600} fill="#AEBED4" />
      </g>
      <Snow t={t} o={0.9} scale={1.2} />
      <Plate y={340} lines={['COURT APPROVAL', 'STILL NEEDED']} k={need} size={56} />
    </g>
  );
}

const V2Phone: React.FC<Props> = ({film, shot, frame}) => {
  PIN = (film as any)?.kit?.captions === false;
  const t = frame / FPS;
  const from = shot.from / FPS, dur = shot.dur / FPS;
  const id = shot.shot_id;
  let body: React.ReactNode = null;
  if (id === 's1-a') {
    const z = lerp(1.0, 1.03, E(t / 2.2));
    const stake = land(t, T.due, 0.22);
    body = (
      <g>
        <g transform={zoomAt(440, 800, z)}><Room t={t} flip={0} look={0} flash={bump(t, T.treasury, 0.15, 0.8)} /></g>
        <Plate y={340} lines={["ALASKA'S TREASURY", 'GAINS'] } k={stake} size={60} />
        <Plate y={508} lines={["FROM SNAP'S SETTLEMENT"]} k={stake} size={48} />
      </g>
    );
  } else if (id === 's2-a') {
    const z = lerp(1.75, 1.82, E((t - from) / dur));
    const lift = land(t, T.catch, 0.35);
    const rules = land(t, T.teens, 0.2);
    body = (
      <g>
        <g transform={`translate(540 800) scale(${z}) translate(-420 -760)`}><Room t={t} flip={0} look={0} flash={0} lift={lift} cal={false} /></g>
        <Plate y={340} lines={['AGE RULES', 'WITHIN A YEAR']} k={rules} size={56} />
      </g>
    );
  } else if (id === 's5-b') {
    const z = t < 30.4 ? lerp(1.05, 1.0, E((t - from) / (30.4 - from))) : 1.0;
    const flip = land(t, T.february, 0.4);
    const look = t < T.twenty ? land(t, T.twenty, 0.3) : 1 - ramp(t, 29.4, 0.45);
    const dk = land(t, T.first, 0.22) * (1 - ramp(t, 30.5, 0.5));
    body = (
      <g>
        <g transform={zoomAt(440, 800, z)}><Room t={t} flip={flip} look={look} flash={0} /></g>
        <Plate y={340} lines={['FEBRUARY 1, 2027']} k={dk} size={60} />
      </g>
    );
  } else if (id === 's1-b') body = <Ledger t={t} from={from} dur={dur} />;
  else if (id === 's2-b') body = <AgeCard t={t} from={from} dur={dur} />;
  else if (id === 's3-a') body = <Hall t={t} from={from} dur={dur} />;
  else if (id === 's3-b') body = <Model t={t} from={from} dur={dur} />;
  else if (id === 's4-a') body = <Doc t={t} from={from} dur={dur} />;
  else if (id === 's4-b') body = <Tiles t={t} from={from} dur={dur} />;
  else if (id === 's5-a') body = <Court t={t} from={from} dur={dur} />;
  // drifting snowlight across every interior: the light from the window moving with the snow outside
  const drift = id !== 's5-a';
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v2glow"><stop offset="0" stopColor={GLOW} stopOpacity={0.75} /><stop offset="1" stopColor={GLOW} stopOpacity={0} /></radialGradient>
        <radialGradient id="v2lamp"><stop offset="0" stopColor={WARM} stopOpacity={0.6} /><stop offset="1" stopColor={WARM} stopOpacity={0} /></radialGradient>
        <linearGradient id="v2glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2E4670" /><stop offset="1" stopColor={GLASS} /></linearGradient>
        <linearGradient id="v2wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#2A3956" stopOpacity={0.7} /><stop offset="0.6" stopColor={NAVY} stopOpacity={0.2} /><stop offset="1" stopColor="#3A2A1C" stopOpacity={0.5} /></linearGradient>
        <linearGradient id="v2hall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={WARM2} stopOpacity={0.5} /><stop offset="1" stopColor="#3A2614" stopOpacity={0.2} /></linearGradient>
        <linearGradient id="v2hallwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={WARM2} stopOpacity={0.45} /><stop offset="1" stopColor="#1E140C" stopOpacity={0.5} /></linearGradient>
        <linearGradient id="v2night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0A1020" /><stop offset="1" stopColor="#24365A" /></linearGradient>
        <radialGradient id="v2desk" cx="0.3" cy="0.2" r="0.9"><stop offset="0" stopColor={WARM} stopOpacity={0.35} /><stop offset="1" stopColor="#000" stopOpacity={0.3} /></radialGradient>
        <radialGradient id="v2bedblur" cx="0.5" cy="0.2" r="0.8"><stop offset="0" stopColor="#4A6A9A" stopOpacity={0.5} /><stop offset="1" stopColor="#000" stopOpacity={0.2} /></radialGradient>
        <radialGradient id="v2grayblur"><stop offset="0" stopColor="#B3B7BD" stopOpacity={0.9} /><stop offset="0.7" stopColor="#8A8F96" stopOpacity={0.4} /><stop offset="1" stopColor="#6E737A" stopOpacity={0.6} /></radialGradient>
        <radialGradient id="v2soft"><stop offset="0" stopColor={SNOW} stopOpacity={0.16} /><stop offset="1" stopColor={SNOW} stopOpacity={0} /></radialGradient>
      </defs>
      {body}
      {drift && Array.from({length: 5}, (_, i) => {
        const x = ((i * 430 + t * (90 + i * 25)) % 1700) - 300;
        const y = ((i * 530 + t * (140 + i * 30)) % 2300) - 200;
        return <ellipse key={'sl' + i} cx={x} cy={y} rx={260 + i * 40} ry={200 + i * 30} fill="url(#v2soft)" />;
      })}
      {!PIN && <Tag />}
    </svg>
  );
};
export default V2Phone;
