import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {LowerDesk} from './V1Card';

// 2026-12-23-velocity-1. s4a: the painted card slides into an envelope addressed to the P.O. Box and a
// postmark thumps on "postmarked". s4b: a wall clock at night, snow outside, the minute hand locks at
// 11:59 on "nine" and the readout lights on "p.m.".

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#efe6d2';
const INK = '#2a2520';
const RED = '#b8322a';
const AMBER = '#ffb547';

const ws = (film: FilmData, line: string, word: string) => resolveAt({line, word}, film.timing) / FPS;

const Snow: React.FC<{t: number; n: number; h: number}> = ({t, n, h}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const sp = 60 + ((i * 53) % 90);
      const y = ((i * 211) % h + t * sp) % h;
      const x = ((i * 389) % W) + Math.sin(t * 1.3 + i) * 18;
      return <circle key={i} cx={x} cy={y} r={2 + (i % 4)} fill="#e9f1ff" opacity={0.35 + (i % 3) * 0.2} />;
    })}
  </g>
);

const V1Mail: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const s0 = shot.from / FPS;
  const s1 = (shot.from + shot.dur) / FPS;

  if (shot.shot_id === 's4a') {
    const tp = ws(film, 'l4', 'postmarked');
    const slide = EASE.inOut(clamp01((t - s0) / Math.max(0.2, tp - 0.35 - s0)));
    const flap = EASE.inOut(clamp01((t - (tp - 0.4)) / 0.25));
    const mark = EASE.decel(clamp01((t - (tp - 0.05)) / 0.14));
    const jolt = mark > 0 && mark < 1 ? (1 - mark) * 8 : 0;
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
        background: 'linear-gradient(170deg, #4b3424 0%, #36251a 50%, #22170f 100%)'}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <LowerDesk t={t} />
          <g transform={`translate(0 ${jolt})`}>
            {/* the card going in */}
            <g transform={`translate(330 ${lerp(160, 560, slide)})`}>
              <rect x={0} y={0} width={420} height={300} rx={6} fill="#f4efe4" />
              <rect x={14} y={14} width={392} height={200} fill="#2b3f6b" />
              <path d="M14,214 L110,110 L170,160 L240,80 L320,150 L406,120 L406,214 Z" fill="#e8eef6" />
              <path d="M30,80 Q200,20 390,70" fill="none" stroke="#57d68d" strokeWidth={22} strokeLinecap="round" opacity={0.7} />
            </g>
            {/* envelope back and front */}
            <rect x={180} y={600} width={720} height={460} rx={12} fill="#000" opacity={0.35} transform="translate(10 12)" />
            <rect x={180} y={600} width={720} height={460} rx={12} fill={PAPER} />
            <path d={`M180,600 L540,${lerp(380, 830, flap)} L900,600`} fill="#e4d9c0" stroke="#cdbf9f" strokeWidth={4} />
            <path d="M180,1060 L540,820 L900,1060" fill="none" stroke="#d9ccb0" strokeWidth={3} />
            <rect x={780} y={630} width={92} height={110} fill="#2f6b3e" />
            <polygon points="826,650 850,712 802,712" fill="#bfe3c9" />
            <text x={300} y={930} fontFamily={SERIF} fontStyle="italic" fontSize={46} fill={INK}>Holiday Card Entry</text>
            <text x={300} y={994} fontFamily={MONO} fontWeight={700} fontSize={44} fill={INK} letterSpacing={2}>P.O. BOX 110001</text>
            {/* postmark */}
            {mark > 0 && (
              <g transform={`translate(700 690) scale(${lerp(1.35, 1, mark)}) rotate(-10)`} opacity={0.85 * mark}>
                <circle r={92} fill="none" stroke={RED} strokeWidth={7} />
                <circle r={70} fill="none" stroke={RED} strokeWidth={3} />
                <text y={-28} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={22} fill={RED} letterSpacing={2}>POSTMARKED</text>
                <text y={26} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={46} fill={RED}>DEC 31</text>
                {[0, 1, 2, 3].map((i) => (
                  <path key={i} d={`M-120,${-30 + i * 20} q-30,-10 -60,0 t-60,0 t-60,0`} fill="none" stroke={RED} strokeWidth={5} />
                ))}
              </g>
            )}
          </g>
        </svg>
      </div>
    );
  }

  // s4b, the clock
  const tn = ws(film, 'l4', 'nine');
  const tpm = ws(film, 'l4', 'p.m.');
  const climb = EASE.inOut(clamp01((t - s0) / Math.max(0.2, tn - s0)));
  const minute = lerp(50, 59, climb);
  const lock = clamp01((t - tn) / 0.12);
  const bounce = lock > 0 && lock < 1 ? Math.sin(lock * Math.PI) * 1.5 : 0;
  const second = (Math.floor(t * 2) / 2) * 36;
  const led = EASE.decel(clamp01((t - tpm) / 0.15));
  const creep = lerp(1, 1.04, EASE.inOut(clamp01((t - s0) / (s1 - s0))));
  const CX = 540, CY = 600, R = 330;
  const hand = (deg: number, len: number, w: number, c: string) => {
    const a = (deg - 90) * Math.PI / 180;
    return <line x1={CX - Math.cos(a) * len * 0.15} y1={CY - Math.sin(a) * len * 0.15} x2={CX + Math.cos(a) * len} y2={CY + Math.sin(a) * len}
      stroke={c} strokeWidth={w} strokeLinecap="round" />;
  };
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'linear-gradient(180deg, #0c1530 0%, #142245 60%, #0a1020 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <Snow t={t} n={70} h={1300} />
        <g transform={`translate(540 640) scale(${creep}) translate(-540 -640)`}>
          <circle cx={CX + 10} cy={CY + 14} r={R + 22} fill="#000" opacity={0.4} />
          <circle cx={CX} cy={CY} r={R + 22} fill="#3a2a1e" />
          <circle cx={CX} cy={CY} r={R} fill="#f3ecdc" />
          {Array.from({length: 60}).map((_, i) => {
            const a = (i * 6 - 90) * Math.PI / 180;
            const big = i % 5 === 0;
            const r0 = R - (big ? 46 : 22);
            return <line key={i} x1={CX + Math.cos(a) * r0} y1={CY + Math.sin(a) * r0} x2={CX + Math.cos(a) * (R - 10)} y2={CY + Math.sin(a) * (R - 10)}
              stroke={INK} strokeWidth={big ? 10 : 4} />;
          })}
          {hand((11 + minute / 60) * 30, 170, 20, INK)}
          {hand(minute * 6 + bounce, 270, 12, INK)}
          {hand(second, 290, 4, RED)}
          <circle cx={CX} cy={CY} r={16} fill={RED} />
        </g>
        <rect x={0} y={1320} width={W} height={40} fill="#3a2a1e" />
        <rect x={0} y={1360} width={W} height={560} fill="#24170f" />
        <path d={`M0,1320 Q180,${1290 + Math.sin(t) * 2} 360,1312 T720,1306 T1080,1314 L1080,1322 L0,1322 Z`} fill="#e9f1ff" opacity={0.9} />
        <g transform="translate(800 1380)">
          <rect x={0} y={60} width={120} height={150} rx={14} fill="#b8322a" />
          <ellipse cx={60} cy={60} rx={60} ry={14} fill="#8f241e" />
          <path d={`M40,40 q${10 + Math.sin(t * 2) * 8},-40 0,-80 q${-12 + Math.sin(t * 1.6) * 6},-40 6,-90`} fill="none" stroke="#e9e3d8" strokeWidth={6} opacity={0.35} />
        </g>
        <rect x={290} y={985} width={500} height={110} rx={16} fill="#05070d" stroke="#2b3550" strokeWidth={4} />
        <text x={540} y={1066} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={72}
          fill={AMBER} opacity={0.12 + 0.88 * led} letterSpacing={4}>11:59 P.M.</text>
      </svg>
    </div>
  );
};
export default V1Mail;
