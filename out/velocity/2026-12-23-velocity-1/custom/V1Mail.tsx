import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {Hand, LowerDesk, Tag, ws} from './V1Card';

// 2026-12-23-velocity-1, round 2. s4a: the painted card goes into the envelope and a big postmark
// thumps on "postmarked", DEC 31 whole inside the ring. s4b: the wall clock locks at 11:59 on "close"
// and the DEC 31 plate flips on "December". s4c: the artist's hand pushes the envelope into a mailbox
// slot on "mail"; the flap swings and settles through the pause.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#efe6d2';
const INK = '#2a2520';
const RED = '#b8322a';
const AMBER = '#ffb547';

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
  const creep = lerp(1, 1.04, EASE.inOut(clamp01((t - s0) / (s1 - s0))));

  if (shot.shot_id === 's4a') {
    const tp = ws(film, 'l4', 'postmarked');
    const slide = EASE.inOut(clamp01((t - s0) / Math.max(0.2, tp - 0.45 - s0)));
    const flap = EASE.inOut(clamp01((t - (tp - 0.42)) / 0.25));
    const mark = EASE.decel(clamp01((t - (tp - 0.04)) / 0.14));
    const jolt = mark > 0 && mark < 1 ? (1 - mark) * 8 : 0;
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
        background: 'linear-gradient(170deg, #4b3424 0%, #36251a 50%, #22170f 100%)'}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <LowerDesk t={t} />
          <g transform={`translate(540 700) scale(${creep}) translate(-540 -700) translate(0 ${jolt})`}>
            <g transform={`translate(330 ${lerp(335, 500, slide)})`}>
              <rect x={0} y={0} width={420} height={300} rx={6} fill="#f4efe4" />
              <rect x={14} y={14} width={392} height={200} fill="#2b3f6b" />
              <path d="M14,214 L110,110 L170,160 L240,80 L320,150 L406,120 L406,214 Z" fill="#e8eef6" />
              <path d="M30,80 Q200,20 390,70" fill="none" stroke="#57d68d" strokeWidth={22} strokeLinecap="round" opacity={0.7} />
            </g>
            <rect x={110} y={420} width={860} height={680} rx={12} fill="#000" opacity={0.35} transform="translate(10 12)" />
            <rect x={110} y={420} width={860} height={680} rx={12} fill={PAPER} />
            <path d={`M110,420 L540,${lerp(180, 700, flap)} L970,420`} fill="#e4d9c0" stroke="#cdbf9f" strokeWidth={4} />
            <path d="M110,1100 L540,820 L970,1100" fill="none" stroke="#d9ccb0" strokeWidth={3} />
            <rect x={830} y={446} width={110} height={130} fill="#2f6b3e" />
            <polygon points="885,470 914,548 856,548" fill="#bfe3c9" />
            <text x={150} y={1070} fontFamily={MONO} fontWeight={800} fontSize={54} fill={INK}>P.O. BOX 110001</text>
            {mark > 0 && (
              <g transform={`translate(520 700) scale(${lerp(1.3, 1, mark)}) rotate(-8)`} opacity={0.9 * mark}>
                <circle r={262} fill="none" stroke={RED} strokeWidth={10} />
                <circle r={240} fill="none" stroke={RED} strokeWidth={4} />
                <text y={-66} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={66} fill={RED}>POSTMARKED</text>
                <text y={70} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={120} fill={RED}>DEC 31</text>
                <rect x={-200} y={-30} width={400} height={6} fill={RED} />
                <rect x={-200} y={102} width={400} height={6} fill={RED} />
              </g>
            )}
          </g>
          <Tag />
        </svg>
      </div>
    );
  }

  if (shot.shot_id === 's4b') {
    const tc = ws(film, 'l4', 'close');
    const td = ws(film, 'l4', 'december');
    const climb = EASE.inOut(clamp01((t - s0) / Math.max(0.12, tc - s0)));
    const minute = lerp(58.2, 59, climb);
    const lock = clamp01((t - tc) / 0.12);
    const bounce = lock > 0 && lock < 1 ? Math.sin(lock * Math.PI) * 1.5 : 0;
    const second = (Math.floor(t * 2) / 2) * 36;
    const led = EASE.decel(clamp01((t - tc) / 0.15));
    const flip = EASE.decel(clamp01((t - td) / 0.22));
    const CX = 540, CY = 640, R = 270;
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
            {hand((11 + minute / 60) * 30, 140, 20, INK)}
            {hand(minute * 6 + bounce, 222, 12, INK)}
            {hand(second, 240, 4, RED)}
            <circle cx={CX} cy={CY} r={16} fill={RED} />
          </g>
          <rect x={130} y={980} width={800} height={130} rx={18} fill="#05070d" stroke="#2b3550" strokeWidth={4} />
          <g transform={`translate(310 1045) scale(1 ${lerp(0.1, 1, flip)})`}>
            <text x={0} y={27} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={76} fill="#f3ecdc" opacity={0.15 + 0.85 * flip}>DEC 31</text>
          </g>
          <rect x={482} y={1000} width={4} height={90} fill="#2b3550" />
          <text x={700} y={1068} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={64}
            fill={AMBER} opacity={0.12 + 0.88 * led}>11:59 P.M.</text>
          <Tag />
        </svg>
      </div>
    );
  }

  // s4c, the mailbox
  const tm = ws(film, 'l4', 'mail');
  const into = EASE.inOut(clamp01((t - (tm - 0.35)) / 0.35));
  const gone = t > tm + 0.05;
  const flapA = t < tm - 0.3 ? 0 : t < tm + 0.05 ? EASE.decel(clamp01((t - (tm - 0.3)) / 0.2)) * 40
    : 40 * Math.exp(-(t - tm - 0.05) * 4) * Math.cos((t - tm - 0.05) * 14);
  const handBack = EASE.inOut(clamp01((t - (tm + 0.1)) / 0.5));
  const ex = 560, ey = lerp(730, 470, into);
  const hx = lerp(ex + 60, ex + 700, handBack), hy = lerp(ey + 60, ey + 640, handBack);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'linear-gradient(180deg, #0c1530 0%, #1a2a52 70%, #0a1020 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <Snow t={t} n={80} h={1320} />
        <g transform={`translate(540 700) scale(${creep}) translate(-540 -700)`}>
          <rect x={0} y={1180} width={W} height={740} fill="#d7e2ee" />
          <rect x={260} y={420} width={560} height={800} rx={30} fill="#000" opacity={0.35} transform="translate(12 10)" />
          <path d="M260,560 Q260,400 540,400 Q820,400 820,560 L820,1220 L260,1220 Z" fill="#24508a" />
          <path d="M290,560 Q290,430 540,430 Q790,430 790,560" fill="none" stroke="#3a6aa8" strokeWidth={8} />
          <rect x={330} y={540} width={420} height={70} rx={10} fill="#163862" />
          <rect x={344} y={552} width={392} height={46} rx={6} fill="#0b1d36" />
          <g transform={`translate(540 552) rotate(${-flapA} 0 0)`}>
            <rect x={-200} y={-4} width={400} height={30} rx={6} fill="#2f63a3" transform="translate(0 0)" />
          </g>
          <rect x={360} y={890} width={360} height={140} rx={12} fill="#f3ecdc" />
          <text x={540} y={990} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={92} fill="#24508a" letterSpacing={8}>MAIL</text>
          <path d="M270,560 Q400,520 540,524 Q680,520 810,560" fill="none" stroke="#ffffff" strokeWidth={10} opacity={0.85} />
          <rect x={300} y={1160} width={80} height={60} fill="#163862" />
          <rect x={700} y={1160} width={80} height={60} fill="#163862" />
          <clipPath id="v1slot"><rect x={0} y={576} width={W} height={1400} /></clipPath>
          {!gone && (
            <g clipPath="url(#v1slot)"><g transform={`translate(${ex} ${ey}) rotate(-2)`}>
              <rect x={-170} y={-48} width={340} height={96} rx={6} fill={PAPER} stroke="#cdbf9f" strokeWidth={3} />
              <rect x={100} y={-38} width={44} height={52} fill="#2f6b3e" />
              <circle cx={74} cy={-10} r={34} fill="none" stroke={RED} strokeWidth={4} />
            </g></g>
          )}
        </g>
        <Hand x={hx} y={hy} s={1.05} rot={-50} point={false} />
        <Tag />
      </svg>
    </div>
  );
};
export default V1Mail;
