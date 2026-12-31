// 2026-12-30-velocity-2: THE TREASURY LEDGER AND THE PHONE AT HOME. Every shot is drawn here, keyed by shot_id.
// Times are the room's locked word times (room/voice_timing.json), in seconds of the film.
// No map. The phone interface is invented and plain (no app logo, ghost, copy or brand yellow).
// No skin, no nudity, no suggestive image: the detection is a plain gray blurred tile with a warning mark.
// Every text is 48 px or more (key numbers 90 px or more), inside x 120 to 900 and y 240 to 1248, at 4.5 to 1 or better.
// People are solid: every body part is an opaque fill with a dark outline, and no light layer is drawn over a body.
import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const NAVY = '#141C2B', WALL = '#1D2738', SNOW = '#C9D8EC', GLASS = '#5F7FA8';
const SPRUCE = '#0E1A1F', WARM = '#F2B35E', WARM2 = '#C9803A', CREAM = '#F4EFE2', INKD = '#10141C';
const PAPER = '#ECE5D3', INK = '#1E1A14', GLOW = '#D8E8FF', TEAL = '#4FC1A8', ALERT = '#F0A23A';
const LINE = '#1A120E';
const SANS = "Inter, 'DejaVu Sans', sans-serif";

// locked word times (s)
const T = {
  treasury: 0.94, is: 1.72, due: 1.98, million: 3.29, paid: 4.99, eight: 5.78, years: 6.04,
  catch: 7.46, teens: 7.89, as: 8.21, predicted: 8.64, age: 9.28, beat: 9.71, birth: 10.14, typed: 10.79,
  parents: 11.95, check: 12.83, too: 13.05, models: 14.69, eighteen: 15.79,
  says: 17.99, nw: 18.53, check4: 19.59, phones: 20.40, flag: 21.20, lot: 21.73, mistake: 22.27,
  courts: 23.74, state: 24.92, approve: 25.40, february: 27.42, first: 28.13, twenty: 28.49, seven: 29.43,
  end: 31.5,
};

const E = (x: number) => EASE.standard(clamp01(x));
const OUT = (x: number) => 1 - Math.pow(1 - clamp01(x), 3);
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
// a camera that frames (cx, cy) at the frame centre at scale s
const frameOn = (cx: number, cy: number, s: number) => `translate(540 960) scale(${s}) translate(${-cx} ${-cy})`;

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


// ---------- a night window with spruce and falling snow ----------
const Win: React.FC<{id: string; x: number; y: number; w: number; h: number; t: number}> = ({id, x, y, w, h, t}) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill="url(#v2glass)" />
    <clipPath id={id}><rect x={x} y={y} width={w} height={h} /></clipPath>
    <g clipPath={`url(#${id})`}>
      <path d={`M ${x} ${y + h - 70} C ${x + w * 0.3} ${y + h - 90} ${x + w * 0.7} ${y + h - 80} ${x + w} ${y + h - 95} L ${x + w} ${y + h} L ${x} ${y + h} Z`} fill="#AFC3DD" />
      {[0.15, 0.38, 0.66, 0.88].map((f, i) => {
        const sx = x + w * f, sy = y + h - 70 - (i % 2) * 14, s = [1.0, 1.3, 0.9, 1.2][i] * (h / 500);
        return <path key={i} d={`M ${sx} ${sy - 260 * s} L ${sx + 60 * s} ${sy - 120 * s} L ${sx + 34 * s} ${sy - 124 * s} L ${sx + 80 * s} ${sy} L ${sx - 80 * s} ${sy} L ${sx - 34 * s} ${sy - 124 * s} L ${sx - 60 * s} ${sy - 120 * s} Z`} fill={SPRUCE} />;
      })}
      <Snow t={t} o={0.95} />
    </g>
    <rect x={x} y={y} width={w} height={h} fill="none" stroke="#2E3A4E" strokeWidth={22} />
    <line x1={x + w / 2} y1={y} x2={x + w / 2} y2={y + h} stroke="#2E3A4E" strokeWidth={14} />
    <line x1={x} y1={y + h / 2} x2={x + w} y2={y + h / 2} stroke="#2E3A4E" strokeWidth={14} />
  </g>
);

// ---------- the treasury desk: frame 0 and the payoff ----------
// u: 0 = the Snap payment slip at its start, 1 = taken onto the ledger. flip: the wall calendar, 0 DEC, 1 FEB 1.
function Desk({t, u, flip, z}: {t: number; u: number; flip: number; z: number}) {
  const dx = lerp(-50, 0, u), dy = lerp(60, 0, u), r = lerp(-4, -1.5, u);
  return (
    <g transform={zoomAt(540, 800, z)}>
      <rect x={-60} y={-60} width={W + 120} height={700} fill="#1F2B36" />
      <rect x={-60} y={-60} width={W + 120} height={700} fill="url(#v2wall)" />
      <Win id="v2deskwin" x={90} y={110} w={380} h={430} t={t} />
      {/* wall calendar */}
      <g transform="translate(700 330)">
        <rect x={0} y={0} width={180} height={240} rx={6} fill={PAPER} />
        <rect x={0} y={0} width={180} height={64} rx={6} fill="#7A2E2E" />
        {flip < 0.5 ? (
          <g opacity={1 - flip * 2}>
            {!PIN && <text x={90} y={50} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill={CREAM}>DEC</text>}
            {Array.from({length: 20}, (_, i) => (
              <rect key={i} x={14 + (i % 5) * 32} y={86 + Math.floor(i / 5) * 36} width={24} height={24} fill="#8C8577" opacity={0.5} />
            ))}
          </g>
        ) : (
          <g opacity={(flip - 0.5) * 2}>
            {!PIN && <text x={90} y={50} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill={CREAM}>FEB</text>}
            {!PIN && <text x={90} y={212} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={140} fill={INK}>1</text>}
          </g>
        )}
        {flip > 0 && flip < 1 && (
          <path d={`M 0 64 L 180 64 L 180 ${64 + 176 * (1 - Math.abs(flip * 2 - 1))} L 0 ${64 + 126 * (1 - Math.abs(flip * 2 - 1))} Z`} fill="#D8D0BC" />
        )}
      </g>
      {/* the desk */}
      <rect x={-60} y={560} width={W + 120} height={H} fill="#3A2A1E" />
      <rect x={-60} y={560} width={W + 120} height={H} fill="url(#v2desk)" />
      <rect x={-60} y={556} width={W + 120} height={10} fill="#22180F" />
      <circle cx={960} cy={600} r={420} fill="url(#v2lamp)" />
      {/* the ledger */}
      <g transform="rotate(-1 540 950)">
        <rect x={90} y={580} width={900} height={760} rx={8} fill="#000" opacity={0.35} transform="translate(14 16)" />
        <rect x={90} y={580} width={900} height={760} rx={8} fill={PAPER} />
        {!PIN && <text x={540} y={650} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>STATE OF ALASKA</text>}
        {!PIN && <text x={540} y={706} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>TREASURY</text>}
        <line x1={150} y1={728} x2={930} y2={728} stroke="#7A2E2E" strokeWidth={4} />
        {Array.from({length: 11}, (_, i) => (
          <line key={i} x1={150} y1={790 + i * 50} x2={930} y2={790 + i * 50} stroke="#CFC5AE" strokeWidth={2} />
        ))}
      </g>
      {/* the Snap settlement payment slip, taken onto the ledger */}
      <g transform={`translate(${dx} ${dy}) rotate(${r} 540 920)`}>
        <rect x={150} y={770} width={780} height={300} rx={8} fill="#000" opacity={0.35} transform="translate(12 14)" />
        <rect x={150} y={770} width={780} height={300} rx={8} fill="#E4EAD8" stroke="#9DB08F" strokeWidth={3} />
        <rect x={150} y={770} width={780} height={72} rx={8} fill="#3F6B57" />
        {!PIN && <text x={540} y={823} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} letterSpacing={2} fill={CREAM}>SNAP SETTLEMENT</text>}
        {!PIN && <text x={540} y={978} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={90} fill="#1E3A2C">$1,690,455.26</text>}
        <line x1={200} y1={1010} x2={880} y2={1010} stroke="#9DB08F" strokeWidth={3} />
        <path d="M 640 1046 C 670 1020 690 1050 720 1030 C 750 1012 770 1050 800 1034 C 820 1024 840 1040 860 1032" stroke="#2C4A3A" strokeWidth={4} fill="none" />
      </g>
    </g>
  );
}

// ---------- the treasury ledger, close ----------
const ROWS = ['FIRST', 'SECOND', 'THIRD', 'FOURTH', 'FIFTH', 'SIXTH', 'SEVENTH', 'EIGHTH'];
function Ledger({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.02, E((t - from) / dur));
  const tot = land(t, T.million, 0.18);
  const yr = land(t, T.years, 0.3);
  const rowAt = (i: number) => T.paid + (i * (T.eight - T.paid)) / 7;
  return (
    <g transform={zoomAt(540, 700, z)}>
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="#3A2A1E" />
      <rect x={-60} y={-60} width={W + 120} height={H + 120} fill="url(#v2desk)" />
      <g transform="rotate(-1.2 540 760)">
        <rect x={80} y={330} width={920} height={1080} rx={8} fill="#000" opacity={0.35} transform="translate(14 16)" />
        <rect x={80} y={330} width={920} height={1080} rx={8} fill={PAPER} />
        <text x={540} y={392} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>STATE OF ALASKA</text>
        <text x={540} y={448} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>TREASURY</text>
        <line x1={140} y1={472} x2={940} y2={472} stroke="#7A2E2E" strokeWidth={4} />
        {tot > 0 && (
          <g opacity={tot} transform={zoomAt(540, 535, lerp(1.25, 1, tot))}>
            <text x={540} y={566} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={90} fill="#7A2E2E">$1,690,455.26</text>
          </g>
        )}
        <line x1={140} y1={598} x2={940} y2={598} stroke="#B9AE95" strokeWidth={3} />
        {ROWS.map((rw, i) => {
          const k = ramp(t, rowAt(i) - 0.18, 0.18);
          const y = 654 + i * 47;
          return (
            <g key={rw}>
              <line x1={140} y1={y + 10} x2={940} y2={y + 10} stroke="#CFC5AE" strokeWidth={2} />
              {k > 0 && (
                <g>
                  <clipPath id={`v2row${i}`}><rect x={140} y={y - 46} width={800 * k} height={58} /></clipPath>
                  <g clipPath={`url(#v2row${i})`}>
                    <text x={150} y={y} fontFamily={SANS} fontWeight={800} fontSize={48} fill={INK}>{rw}</text>
                    <text x={880} y={y} textAnchor="end" fontFamily={SANS} fontWeight={800} fontSize={48} fill={INK}>{i === 0 ? '$208,622.25' : '$211,690.43'}</text>
                  </g>
                </g>
              )}
            </g>
          );
        })}
        {/* the ledger's own summing line, written in on "years" */}
        <line x1={140} y1={1000} x2={940} y2={1000} stroke="#7A2E2E" strokeWidth={3} opacity={yr} />
        <line x1={140} y1={1008} x2={940} y2={1008} stroke="#7A2E2E" strokeWidth={3} opacity={yr} />
        {yr > 0 && (
          <g>
            <clipPath id="v2yr"><rect x={140} y={1010} width={800 * yr} height={70} /></clipPath>
            <text clipPath="url(#v2yr)" x={540} y={1064} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={50} fill="#7A2E2E">EIGHT YEARLY PAYMENTS</text>
          </g>
        )}
      </g>
    </g>
  );
}

// ---------- people: solid fills, dark outlines, a real face ----------
const Eye: React.FC<{x: number; y: number; gx?: number; gy?: number; lid?: number}> = ({x, y, gx = 0, gy = 4, lid = 0}) => (
  <g>
    <ellipse cx={x} cy={y} rx={23} ry={14} fill="#F4EEE8" stroke={LINE} strokeWidth={3} />
    <circle cx={x + gx} cy={y + gy * 0.6} r={11} fill="#4A2E1C" />
    <circle cx={x + gx} cy={y + gy * 0.6} r={5.5} fill="#120A06" />
    <circle cx={x + gx + 4} cy={y + gy * 0.6 - 4} r={3} fill="#FFFFFF" />
    <path d={`M ${x - 25} ${y - 2 + lid} Q ${x} ${y - 20 + lid} ${x + 25} ${y - 2 + lid}`} stroke={LINE} strokeWidth={6} fill="none" strokeLinecap="round" />
  </g>
);

// the teen, medium close on her bed: dark hair, berry hoodie, phone in both hands
function Teen({lift, brow, px, py, screen, ping, buzz}: {lift: number; brow: number; px: number; py: number; screen: number; ping: number; buzz: number}) {
  const SK = '#B98468', SK2 = '#9C6A52', HAIR = '#2B1A14', HOOD = '#7A3150', HOOD2 = '#5C2239';
  const tilt = lerp(0, 2, lift);
  return (
    <g>
      {/* hair behind */}
      <path transform="translate(0 45)" d="M 410 700 C 390 500 690 500 670 700 L 690 930 L 600 920 L 610 760 L 470 760 L 480 920 L 390 930 Z" fill={HAIR} stroke={LINE} strokeWidth={5} />
      {/* hoodie */}
      <path d="M 260 1560 C 250 1220 290 1010 430 940 L 650 940 C 790 1010 830 1220 820 1560 Z" fill={HOOD} stroke={LINE} strokeWidth={6} />
      <path d="M 430 940 C 470 1000 610 1000 650 940 C 640 905 440 905 430 940 Z" fill={HOOD2} stroke={LINE} strokeWidth={5} />
      <line x1={500} y1={990} x2={492} y2={1090} stroke={CREAM} strokeWidth={6} strokeLinecap="round" />
      <line x1={580} y1={990} x2={588} y2={1090} stroke={CREAM} strokeWidth={6} strokeLinecap="round" />
      {/* neck and head */}
      <rect x={502} y={850} width={76} height={80} fill={SK2} stroke={LINE} strokeWidth={4} />
      <g transform={`translate(0 45) rotate(${tilt} 540 860)`}>
        <ellipse cx={428} cy={700} rx={16} ry={26} fill={SK} stroke={LINE} strokeWidth={4} />
        <ellipse cx={652} cy={700} rx={16} ry={26} fill={SK} stroke={LINE} strokeWidth={4} />
        <ellipse cx={540} cy={690} rx={110} ry={134} fill={SK} stroke={LINE} strokeWidth={5} />
        <path d={`M 478 ${646 - brow} Q 500 ${634 - brow} 522 ${644 - brow}`} stroke={HAIR} strokeWidth={10} fill="none" strokeLinecap="round" />
        <path d={`M 558 ${644 - brow} Q 580 ${634 - brow} 602 ${646 - brow}`} stroke={HAIR} strokeWidth={10} fill="none" strokeLinecap="round" />
        <Eye x={500} y={682} gy={lerp(2, 8, lift)} lid={lerp(0, 3, lift)} />
        <Eye x={580} y={682} gy={lerp(2, 8, lift)} lid={lerp(0, 3, lift)} />
        <path d="M 540 700 Q 530 738 524 748 Q 540 758 556 748" stroke={SK2} strokeWidth={5} fill="none" strokeLinecap="round" />
        <path d="M 514 786 Q 540 794 566 786" stroke="#7E3A36" strokeWidth={7} fill="none" strokeLinecap="round" />
        {/* hair in front: a side part and a fall over one shoulder */}
        <path d="M 428 690 C 418 560 500 532 560 540 C 630 548 668 600 654 690 C 636 628 596 600 560 598 C 520 600 470 620 428 690 Z" fill={HAIR} stroke={LINE} strokeWidth={4} />
        <path d="M 430 680 C 410 760 420 830 450 890 L 410 890 C 384 830 390 760 430 680 Z" fill={HAIR} stroke={LINE} strokeWidth={4} />
      </g>
      {/* arms: sleeves to her hands on the phone */}
      <path d={`M 360 1040 C 330 1180 ${px - 150} ${py + 90} ${px - 60} ${py + 40}`} stroke={LINE} strokeWidth={84} fill="none" strokeLinecap="round" />
      <path d={`M 360 1040 C 330 1180 ${px - 150} ${py + 90} ${px - 60} ${py + 40}`} stroke={HOOD} strokeWidth={74} fill="none" strokeLinecap="round" />
      <path d={`M 720 1040 C 750 1180 ${px + 150} ${py + 90} ${px + 60} ${py + 40}`} stroke={LINE} strokeWidth={84} fill="none" strokeLinecap="round" />
      <path d={`M 720 1040 C 750 1180 ${px + 150} ${py + 90} ${px + 60} ${py + 40}`} stroke={HOOD} strokeWidth={74} fill="none" strokeLinecap="round" />
      <Phone px={px} py={py} screen={screen} ping={ping} buzz={buzz} rot={lerp(-8, 0, lift)} />
      <ellipse cx={px - 62} cy={py + 34} rx={30} ry={24} fill={SK} stroke={LINE} strokeWidth={4} />
      <ellipse cx={px + 62} cy={py + 34} rx={30} ry={24} fill={SK} stroke={LINE} strokeWidth={4} />
    </g>
  );
}

// a phone held in a hand, seen from the front (screen) or turned to its owner (back)
const Phone: React.FC<{px: number; py: number; screen: number; ping: number; buzz: number; rot: number; warm?: boolean}> =
  ({px, py, screen, ping, buzz, rot, warm = false}) => (
    <g transform={`translate(${px} ${py}) rotate(${rot + Math.sin(buzz * 40) * 4 * buzz})`}>
      <rect x={-72} y={-128} width={144} height={256} rx={20} fill="#0B0E14" stroke={LINE} strokeWidth={4} />
      {screen > 0 && (
        <g opacity={screen}>
          <rect x={-62} y={-116} width={124} height={232} rx={12} fill={warm ? '#F3E2C8' : '#CFE0F7'} />
          {ping > 0 && (
            <g transform={`scale(${lerp(0.6, 1, ping)})`} opacity={ping}>
              <rect x={-52} y={-36} width={104} height={72} rx={14} fill={TEAL} stroke={INKD} strokeWidth={3} />
              <rect x={-6} y={-24} width={12} height={30} rx={5} fill={INKD} />
              <circle cx={0} cy={18} r={7} fill={INKD} />
            </g>
          )}
        </g>
      )}
      {screen < 1 && <circle cx={-40} cy={-96} r={12} fill="#2A3140" opacity={1 - screen} />}
    </g>
  );

function BedTeen({t, from}: {t: number; from: number}) {
  const cam = ramp(t, T.teens - 0.12, 0.36);
  const lift = ramp(t, T.teens - 0.05, 0.36);
  const ping = land(t, T.catch, 0.12);
  const buzz = t > T.catch && t < T.catch + 0.45 ? 1 - (t - T.catch) / 0.45 : 0;
  const s = lerp(2.4 + 0.05 * clamp01((t - from) / 1.0), 1.0, cam);
  const px = 560, py = lerp(1230, 1060, lift);
  const cx = lerp(560, 540, cam), cy = lerp(1250, 960, cam);
  const rules = land(t, T.as, 0.22);
  return (
    <g>
      <g transform={frameOn(cx, cy, s)}>
        <rect x={-200} y={-200} width={W + 400} height={H + 400} fill={WALL} />
        <rect x={-200} y={-200} width={W + 400} height={H + 400} fill="url(#v2wall)" />
        <Win id="v2bedwin" x={40} y={300} w={300} h={520} t={t} />
        <rect x={880} y={300} width={260} height={900} fill="#4A3320" />
        <rect x={880} y={300} width={260} height={900} fill="url(#v2hall)" />
        <rect x={250} y={760} width={620} height={560} rx={18} fill="#3A2A22" stroke={LINE} strokeWidth={5} />
        <rect x={276} y={786} width={568} height={60} rx={10} fill="#4A362B" />
        <Teen lift={lift} brow={6 * ramp(t, T.catch, 0.3)} px={px} py={py} screen={1 - lift} ping={ping} buzz={buzz} />
        {/* the blanket over her lap, under her hands */}
        <path d="M -200 1290 C 100 1250 300 1300 560 1290 C 800 1280 1000 1250 1280 1290 L 1280 2200 L -200 2200 Z" fill="#33456A" stroke={LINE} strokeWidth={5} />
        <path d="M 120 1400 C 300 1370 460 1420 640 1400" stroke="#26375A" strokeWidth={14} fill="none" />
        {lift < 1 && <ellipse cx={px} cy={py + 40} rx={230} ry={70} fill={GLOW} opacity={0.12 * (1 - lift)} />}
        {lift < 0.5 && <Phone px={px} py={py} screen={1 - lift} ping={ping} buzz={buzz} rot={lerp(-8, 0, lift)} />}
        {lift < 0.5 && (
          <g>
            <ellipse cx={px - 62} cy={py + 34} rx={30} ry={24} fill="#B98468" stroke={LINE} strokeWidth={4} />
            <ellipse cx={px + 62} cy={py + 34} rx={30} ry={24} fill="#B98468" stroke={LINE} strokeWidth={4} />
          </g>
        )}
      </g>
      <Plate y={330} lines={['AGE RULES', 'WITHIN A YEAR']} k={rules} size={56} />
    </g>
  );
}

// ---------- a phone held in two hands (point of view) ----------
const PhoneBody: React.FC<{children: React.ReactNode; warm?: boolean}> = ({children, warm = false}) => (
  <g>
    <rect x={170} y={300} width={740} height={1000} rx={64} fill="#07090D" />
    <rect x={196} y={326} width={688} height={948} rx={48} fill={warm ? '#221C18' : '#161D29'} />
    {children}
    <path d="M 120 1320 C 130 1180 170 1100 220 1060 C 250 1040 270 1060 262 1100 L 236 1240 L 300 1400 L 60 1500 Z" fill={warm ? '#D9AE92' : '#B98468'} stroke={LINE} strokeWidth={4} />
    <path d="M 960 1320 C 950 1180 910 1100 860 1060 C 830 1040 810 1060 818 1100 L 844 1240 L 780 1400 L 1020 1500 Z" fill={warm ? '#D9AE92' : '#B98468'} stroke={LINE} strokeWidth={4} />
    <path d="M -40 1500 L 300 1380 L 380 1920 L -40 1920 Z" fill={warm ? '#8A2F2F' : '#7A3150'} stroke={LINE} strokeWidth={4} />
    <path d="M 1120 1500 L 780 1380 L 700 1920 L 1120 1920 Z" fill={warm ? '#8A2F2F' : '#7A3150'} stroke={LINE} strokeWidth={4} />
  </g>
);

function AgeCard({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.03, E((t - from) / dur));
  const pred = land(t, T.age, 0.45);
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
        {/* birth date field: its text keeps full contrast; the field itself is struck and its border dims */}
        <rect x={226} y={420} width={628} height={230} rx={24} fill="#222C3E" stroke={lerp(1, 0, mv) > 0.5 ? '#5A6B86' : '#2C3648'} strokeWidth={4} />
        <text x={254} y={490} fontFamily={SANS} fontWeight={800} fontSize={48} fill={CREAM}>BIRTH DATE TYPED</text>
        <text x={254} y={610} fontFamily={SANS} fontWeight={800} fontSize={60} letterSpacing={8} fill="#B4C2D6">•• / •• / ••••</text>
        {mv > 0 && <line x1={248} y1={590} x2={248 + 560 * mv} y2={590} stroke={ALERT} strokeWidth={8} strokeLinecap="round" />}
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
// the parent: dark bob with a gray streak, reading glasses, a red flannel shirt over a gray tee
function Parent({raise, px, py, screen}: {raise: number; px: number; py: number; screen: number}) {
  const SK = '#D4A88C', SK2 = '#B8876A', HAIR = '#3A2A20', FL = '#8A2F2F', FL2 = '#5E1F1F';
  const gy = lerp(4, 9, raise);
  return (
    <g>
      <path d="M 410 640 C 390 440 690 440 670 640 L 680 800 C 650 820 620 812 606 790 L 474 790 C 460 812 430 820 400 800 Z" fill={HAIR} stroke={LINE} strokeWidth={5} />
      <clipPath id="v2flannel"><path d="M 250 1600 C 240 1150 280 930 420 860 L 660 860 C 800 930 840 1150 830 1600 Z" /></clipPath>
      <path d="M 250 1600 C 240 1150 280 930 420 860 L 660 860 C 800 930 840 1150 830 1600 Z" fill={FL} stroke={LINE} strokeWidth={6} />
      <g clipPath="url(#v2flannel)">
        {[300, 390, 480, 570, 660, 750].map((x) => <rect key={x} x={x} y={830} width={22} height={760} fill={FL2} />)}
        {[940, 1040, 1140, 1240, 1340, 1440].map((y) => <rect key={y} x={200} y={y} width={700} height={20} fill={FL2} />)}
      </g>
      <path d="M 470 860 L 540 990 L 610 860 Z" fill="#9AA0A8" stroke={LINE} strokeWidth={4} />
      <rect x={504} y={760} width={72} height={104} fill={SK2} stroke={LINE} strokeWidth={4} />
      <ellipse cx={540} cy={650} rx={108} ry={130} fill={SK} stroke={LINE} strokeWidth={5} />
      <path d="M 476 606 Q 500 596 522 604" stroke={HAIR} strokeWidth={9} fill="none" strokeLinecap="round" />
      <path d="M 558 604 Q 580 596 604 606" stroke={HAIR} strokeWidth={9} fill="none" strokeLinecap="round" />
      <Eye x={500} y={646} gy={gy} lid={2} />
      <Eye x={580} y={646} gy={gy} lid={2} />
      {/* reading glasses */}
      <rect x={466} y={622} width={68} height={50} rx={14} fill="none" stroke="#2A1E16" strokeWidth={6} />
      <rect x={546} y={622} width={68} height={50} rx={14} fill="none" stroke="#2A1E16" strokeWidth={6} />
      <line x1={534} y1={640} x2={546} y2={640} stroke="#2A1E16" strokeWidth={6} />
      <path d="M 540 664 Q 532 698 526 708 Q 540 716 554 708" stroke={SK2} strokeWidth={5} fill="none" strokeLinecap="round" />
      <path d="M 514 744 Q 540 738 566 744" stroke="#8A4A44" strokeWidth={7} fill="none" strokeLinecap="round" />
      {/* hair in front, a side part with one gray streak */}
      <path d="M 430 660 C 420 520 500 500 560 506 C 630 514 664 566 652 650 C 630 590 590 566 540 566 C 500 568 460 600 430 660 Z" fill={HAIR} stroke={LINE} strokeWidth={4} />
      <path d="M 560 510 C 600 520 630 546 640 590 C 618 566 590 552 556 548 Z" fill="#9A9894" />
      {/* arms to the phone */}
      <path d={`M 350 980 C 320 1160 ${px - 170} ${py + 120} ${px - 60} ${py + 50}`} stroke={LINE} strokeWidth={84} fill="none" strokeLinecap="round" />
      <path d={`M 350 980 C 320 1160 ${px - 170} ${py + 120} ${px - 60} ${py + 50}`} stroke={FL} strokeWidth={74} fill="none" strokeLinecap="round" />
      <path d={`M 730 980 C 760 1160 ${px + 170} ${py + 120} ${px + 60} ${py + 50}`} stroke={LINE} strokeWidth={84} fill="none" strokeLinecap="round" />
      <path d={`M 730 980 C 760 1160 ${px + 170} ${py + 120} ${px + 60} ${py + 50}`} stroke={FL} strokeWidth={74} fill="none" strokeLinecap="round" />
      <Phone px={px} py={py} screen={screen} ping={0} buzz={0} rot={lerp(-6, 0, raise)} warm />
      <ellipse cx={px - 62} cy={py + 40} rx={30} ry={24} fill={SK} stroke={LINE} strokeWidth={4} />
      <ellipse cx={px + 62} cy={py + 40} rx={30} ry={24} fill={SK} stroke={LINE} strokeWidth={4} />
    </g>
  );
}
function Hall({t}: {t: number}) {
  const cam = ramp(t, T.parents - 0.05, 0.5);
  const raise = land(t, T.check, 0.35);
  const gk = land(t, T.too, 0.2);
  const s = lerp(2.2, 1.0, cam);
  const px = 560, py = lerp(1200, 960, raise);
  const cx = lerp(560, 540, cam), cy = lerp(1200, 960, cam);
  return (
    <g>
      <g transform={frameOn(cx, cy, s)}>
        <rect x={-200} y={-200} width={W + 400} height={H + 400} fill="#5A4030" />
        <rect x={-200} y={-200} width={W + 400} height={H + 400} fill="url(#v2hallwall)" />
        {/* the teen's door at the right, blue light inside */}
        <rect x={850} y={330} width={300} height={900} fill="#2A3550" />
        <rect x={830} y={310} width={30} height={940} fill="#2B1E15" />
        {/* lamp on a hall table at the left */}
        <circle cx={170} cy={760} r={300} fill="url(#v2lamp)" />
        <rect x={20} y={990} width={300} height={24} fill="#2B1E15" />
        <rect x={50} y={1014} width={16} height={260} fill="#2B1E15" />
        <rect x={274} y={1014} width={16} height={260} fill="#2B1E15" />
        <rect x={160} y={830} width={22} height={160} fill="#6B4A2A" />
        <path d="M 90 700 L 250 700 L 290 830 L 50 830 Z" fill={WARM} />
        <rect x={-200} y={1280} width={W + 400} height={900} fill="#24170F" />
        <Parent raise={raise} px={px} py={py} screen={0} />
      </g>
      <Plate y={340} lines={['PARENT OR GUARDIAN']} k={gk} size={54} />
    </g>
  );
}

// ---------- the age prediction model at work on the parent's phone ----------
function Model({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.0, 1.03, E((t - from) / dur));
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
        {[0, 1, 2].map((i) => {
          const v = run * (0.35 + 0.6 * Math.abs(Math.sin(t * (3.1 + i * 1.3) + i))) * (1 - settle * 0.5) + settle * 0.5;
          return (
            <g key={i}>
              <rect x={260} y={550 + i * 56} width={560} height={30} rx={15} fill="#3A3029" />
              <rect x={260} y={550 + i * 56} width={560 * v} height={30} rx={15} fill={settle > 0.5 ? TEAL : '#C9A27A'} />
            </g>
          );
        })}
        {/* the age scale */}
        <rect x={x0} y={790} width={x1 - x0} height={40} rx={20} fill="#3A3029" />
        <rect x={zone} y={790} width={x1 - zone} height={40} rx={20} fill={TEAL} opacity={0.25 + settle * 0.75} />
        {Array.from({length: 11}, (_, i) => (
          <line key={i} x1={x0 + i * 58} y1={842} x2={x0 + i * 58} y2={866} stroke="#9C8D7E" strokeWidth={4} />
        ))}
        <line x1={zone} y1={770} x2={zone} y2={890} stroke={CREAM} strokeWidth={6} />
        <path d={`M ${zone} 900 L ${zone} 920 L ${x1} 920 L ${x1} 900`} stroke={settle > 0.5 ? TEAL : '#B9AA98'} strokeWidth={6} fill="none" />
        <text x={540} y={1040} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={96} fill={settle > 0.5 ? TEAL : '#CBBBA8'}>18 OR OLDER</text>
        {/* the needle */}
        <path d={`M ${nx} 776 L ${nx - 18} 746 L ${nx + 18} 746 Z`} fill={CREAM} />
        <line x1={nx} y1={776} x2={nx} y2={842} stroke={CREAM} strokeWidth={8} />
        {settle > 0 && <circle cx={nx} cy={810} r={30 + 50 * settle} fill="none" stroke={TEAL} strokeWidth={8 * (1 - settle) + 1} opacity={1 - settle * 0.7} />}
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
    // frame 0: the Snap payment slip is already moving onto the treasury ledger, taken on "treasury"
    const u = OUT(t / T.treasury);
    const z = lerp(1.0, 1.03, E(t / 2.6));
    const stake = land(t, T.is, 0.25);
    body = (
      <g>
        <Desk t={t} u={u} flip={0} z={z} />
        <Plate x={480} y={330} lines={["ALASKA'S TREASURY", 'GAINS']} k={stake} size={54} />
      </g>
    );
  } else if (id === 's5-b') {
    // the payoff returns to frame 0's desk: the calendar flips to the start date; the slip waits at its start
    const z = t < 30.4 ? lerp(1.04, 1.0, E((t - from) / (30.4 - from))) : 1.0;
    const flip = land(t, T.february, 0.4);
    const dk = land(t, T.first, 0.22) * (1 - ramp(t, 30.4, 0.45));
    body = (
      <g>
        <Desk t={t} u={0} flip={flip} z={z} />
        <Plate x={400} y={330} lines={['FEBRUARY 1ST,', '2027']} k={dk} size={64} />
      </g>
    );
  } else if (id === 's1-b') body = <Ledger t={t} from={from} dur={dur} />;
  else if (id === 's2-a') body = <BedTeen t={t} from={from} />;
  else if (id === 's2-b') body = <AgeCard t={t} from={from} dur={dur} />;
  else if (id === 's3-a') body = <Hall t={t} />;
  else if (id === 's3-b') body = <Model t={t} from={from} dur={dur} />;
  else if (id === 's4-a') body = <Doc t={t} from={from} dur={dur} />;
  else if (id === 's4-b') body = <Tiles t={t} from={from} dur={dur} />;
  else if (id === 's5-a') body = <Court t={t} from={from} dur={dur} />;
  // drifting snowlight across the object inserts only (never over a person, never on the looping desk)
  const drift = ['s1-b', 's2-b', 's3-b', 's4-a', 's4-b'].includes(id);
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
