import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO} from '../props/props';

// 2026-12-23-velocity-1, s2c. A glossy generated print, drawn as an obvious illustration (too smooth,
// too symmetric, a sheen sweeping over it), takes a red NOT A VALID ENTRY stamp on "valid" and greys out.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const RED = '#c0392b';

const V1Reject: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const tv = resolveAt({line: 'l2', word: 'valid'}, film.timing) / FPS;
  const s0 = shot.from / FPS;
  const hit = EASE.decel(clamp01((t - (tv - 0.06)) / 0.16));
  const after = clamp01((t - tv) / 0.5);
  const grey = 0.62 * EASE.inOut(after);
  const sheen = ((t - s0) * 0.55) % 1.3;
  const sag = EASE.inOut(after) * 3;
  const shake = hit > 0 && hit < 1 ? Math.sin(t * 90) * 6 * (1 - hit) : 0;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'radial-gradient(ellipse at 50% 38%, #3d4654 0%, #262c36 55%, #14181f 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="v1gsky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#5b2a86" />
            <stop offset="0.5" stopColor="#ff5e8a" />
            <stop offset="1" stopColor="#ffb347" />
          </linearGradient>
          <linearGradient id="v1gmtn" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#3b4cc0" />
            <stop offset="0.5" stopColor="#e3e8ff" />
            <stop offset="1" stopColor="#3b4cc0" />
          </linearGradient>
          <linearGradient id="v1sheen" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#fff" stopOpacity={0} />
            <stop offset="0.5" stopColor="#fff" stopOpacity={0.45} />
            <stop offset="1" stopColor="#fff" stopOpacity={0} />
          </linearGradient>
          <clipPath id="v1gclip"><rect x={0} y={0} width={620} height={620} rx={6} /></clipPath>
        </defs>
        <g transform={`translate(${230 + shake} ${300 + sag * 4}) rotate(${sag})`}>
          <rect x={10} y={16} width={620} height={620} rx={6} fill="#000" opacity={0.45} />
          <g clipPath="url(#v1gclip)">
            <rect x={0} y={0} width={620} height={620} fill="url(#v1gsky)" />
            <circle cx={310} cy={300} r={120} fill="#ffe3a3" opacity={0.95} />
            <circle cx={310} cy={300} r={170 + Math.sin(t * 3) * 6} fill="#fff1c9" opacity={0.25} />
            {Array.from({length: 14}).map((_, i) => (
              <circle key={i} cx={40 + ((i * 137) % 540)} cy={30 + ((i * 71) % 180)} r={4}
                fill="#fff" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 4 + i))} />
            ))}
            <polygon points="0,560 310,250 620,560" fill="url(#v1gmtn)" />
            <polygon points="0,620 0,520 155,430 310,520 465,430 620,520 620,620" fill="#2a2f7a" opacity={0.9} />
            <rect x={0} y={560} width={620} height={60} fill="#1b1f55" />
            <rect x={-700 + sheen * 1300} y={-100} width={260} height={900} fill="url(#v1sheen)" transform="rotate(20 310 310)" />
            <rect x={0} y={0} width={620} height={620} fill="#8a8f98" opacity={grey} />
          </g>
          <rect x={0} y={0} width={620} height={620} rx={6} fill="none" stroke="#e6e9ef" strokeWidth={10} />
          <rect x={24} y={24} width={290} height={56} rx={10} fill="#11151c" opacity={0.85} />
          <text x={44} y={63} fontFamily={MONO} fontWeight={700} fontSize={32} fill="#e6e9ef" letterSpacing={2}>GENERATED IMAGE</text>
        </g>
        {hit > 0 && (
          <g transform={`translate(540 650) rotate(-12) scale(${lerp(1.5, 1, hit)})`} opacity={hit}>
            <rect x={-330} y={-110} width={660} height={220} rx={14} fill="none" stroke={RED} strokeWidth={14} />
            <rect x={-310} y={-90} width={620} height={180} rx={8} fill="none" stroke={RED} strokeWidth={4} />
            <text x={0} y={-12} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={76} fill={RED} letterSpacing={4}>NOT A VALID</text>
            <text x={0} y={70} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={76} fill={RED} letterSpacing={4}>ENTRY</text>
          </g>
        )}
      </svg>
    </div>
  );
};
export default V1Reject;
