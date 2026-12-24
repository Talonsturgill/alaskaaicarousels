import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {AiPrint, Tag, ws} from './V1Card';

// 2026-12-23-velocity-1, round 2. s2a: an AI IMAGE print drops into the HOLIDAY CARD ENTRIES tray on
// "sent", among hand painted cards. s2b: close on the print, an ON TIME sticker lands on "time", the rule
// AI art is prohibited lights on "considered", and a red NOT A VALID ENTRY stamp slams on "valid".

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const RED = '#c0392b';

const V1Reject: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const s0 = shot.from / FPS;
  const s1 = (shot.from + shot.dur) / FPS;

  if (shot.shot_id === 's2a') {
    const tsent = ws(film, 'l2', 'sent');
    const fall = EASE.accel(clamp01((t - (tsent - 0.45)) / 0.45));
    const land = t > tsent ? EASE.decel(clamp01((t - tsent) / 0.25)) : 0;
    const bounce = land > 0 && land < 1 ? Math.sin(land * Math.PI) * 14 : 0;
    const py = lerp(530, 600, fall) - bounce;
    const drop = lerp(1.12, 1.05, fall);
    const fade = clamp01((t - (tsent - 0.55)) / 0.15);
    const rot = lerp(-5, 3, fall);
    const creep = lerp(1, 1.04, EASE.inOut(clamp01((t - s0) / (s1 - s0))));
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
        background: 'linear-gradient(180deg, #d9cdb5 0%, #c9b994 70%, #a8956f 100%)'}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <g transform={`translate(540 700) scale(${creep}) translate(-540 -700)`}>
            <rect x={120} y={360} width={300} height={260} rx={8} fill="#142245" />
            {Array.from({length: 24}).map((_, i) => (
              <circle key={i} cx={130 + ((i * 97) % 280)} cy={370 + ((i * 53 + t * 40 * (1 + (i % 3))) % 240)} r={3} fill="#e9f1ff" opacity={0.7} />
            ))}
            <rect x={120} y={360} width={300} height={260} rx={8} fill="none" stroke="#5a4330" strokeWidth={14} />
            <rect x={0} y={960} width={W} height={60} fill="#5a4330" />
            <rect x={0} y={1020} width={W} height={900} fill="#3a2a1e" />
            <rect x={150} y={660} width={780} height={320} rx={14} fill="#7a5636" />
            {[0, 1, 2, 3].map((i) => (
              <g key={i} transform={`translate(${210 + i * 170} ${600 - (i % 2) * 18}) rotate(${(i - 1.5) * 4})`}>
                <rect x={0} y={0} width={200} height={280} rx={6} fill="#f4efe4" stroke="#cfc6b3" strokeWidth={3} />
                <rect x={14} y={14} width={172} height={150} fill={['#2b3f6b', '#1f4a36', '#5a6f98', '#2b3f6b'][i]} />
                <path d={`M14,164 L70,${90 + i * 6} L110,130 L150,${80 + i * 8} L186,140 L186,164 Z`} fill="#e8eef6" />
              </g>
            ))}
            <g transform={`translate(560 ${py}) rotate(${rot}) scale(${drop}) translate(-150 -150)`} opacity={fade}>
              <AiPrint t={t} id="v1tp" />
            </g>
            <rect x={130} y={800} width={820} height={200} rx={16} fill="#8d6642" />
            <rect x={130} y={800} width={820} height={200} rx={16} fill="none" stroke="#5e412a" strokeWidth={6} />
            <rect x={300} y={838} width={480} height={124} rx={10} fill="#f3ecdc" />
            <text x={540} y={928} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={84} fill="#2a2520" letterSpacing={6}>ENTRIES</text>
          </g>
          <Tag />
        </svg>
      </div>
    );
  }

  // s2b: the insert on the print
  const tt = ws(film, 'l2', 'time');
  const tc = ws(film, 'l2', 'considered');
  const tv = ws(film, 'l2', 'valid');
  const sticker = EASE.decel(clamp01((t - (tt - 0.04)) / 0.16));
  const rule = EASE.decel(clamp01((t - tc) / 0.3));
  const hit = EASE.decel(clamp01((t - (tv - 0.06)) / 0.16));
  const after = clamp01((t - tv) / 0.5);
  const grey = 0.55 * EASE.inOut(after);
  const shake = hit > 0 && hit < 1 ? Math.sin(t * 90) * 6 * (1 - hit) : 0;
  const sheen = ((t - s0) * 0.55) % 1.3;
  const push = lerp(1, 1.04, EASE.inOut(clamp01((t - s0) / (s1 - s0))));
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'radial-gradient(ellipse at 50% 38%, #3d4654 0%, #262c36 55%, #14181f 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="v1sheen" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#fff" stopOpacity={0} />
            <stop offset="0.5" stopColor="#fff" stopOpacity={0.4} />
            <stop offset="1" stopColor="#fff" stopOpacity={0} />
          </linearGradient>
          <clipPath id="v1sclip"><rect x={0} y={0} width={300} height={300} /></clipPath>
        </defs>
        <g transform={`translate(540 600) scale(${push}) translate(-540 -600)`}>
          <g transform={`translate(${240 + shake} 345) scale(2)`}>
            <AiPrint t={t} id="v1ip" />
            <g clipPath="url(#v1sclip)">
              <rect x={-350 + sheen * 650} y={-50} width={130} height={450} fill="url(#v1sheen)" transform="rotate(20 150 150)" />
              <rect x={0} y={0} width={300} height={300} fill="#8a8f98" opacity={grey} />
            </g>
          </g>
          {sticker > 0 && (
            <g transform={`translate(700 905) rotate(-6) scale(${lerp(1.2, 1, sticker)})`} opacity={sticker}>
              <rect x={-170} y={-56} width={340} height={112} rx={56} fill="#2f6b3e" />
              <text x={0} y={26} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={68} fill="#f3ecdc">ON TIME</text>
            </g>
          )}
          {hit > 0 && (
            <g transform={`translate(540 650) rotate(-12) scale(${lerp(1.15, 0.92, hit)})`} opacity={hit}>
              <rect x={-350} y={-130} width={700} height={260} rx={14} fill="#fbeeee" opacity={0.18} />
              <rect x={-350} y={-130} width={700} height={260} rx={14} fill="none" stroke={RED} strokeWidth={14} />
              <text x={0} y={-16} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={86} fill={RED} letterSpacing={2}>NOT A VALID</text>
              <text x={0} y={88} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={86} fill={RED} letterSpacing={2}>ENTRY</text>
            </g>
          )}
        </g>
        {rule > 0 && (
          <g opacity={rule} transform={`translate(0 ${lerp(30, 0, rule)})`}>
            <rect x={140} y={1000} width={800} height={110} rx={12} fill="#11151c" stroke={RED} strokeWidth={5} />
            <text x={540} y={1078} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={70} fill="#f3ecdc">AI art is prohibited</text>
          </g>
        )}
        <Tag />
      </svg>
    </div>
  );
};
export default V1Reject;
