// Shared drawing helpers for edition 2026-12-24 (APPLY-1): the labels in the house type scale and the
// moving water light each scene carries in its own water. The shared wave floor is gone; every scene
// draws its own ground to y 1920.
import React from 'react';
import {H, W} from '../core';
import {C, MONO_F} from './V143Common';

export const Lbl: React.FC<{x: number; y: number; text: string; size?: number; fill?: string; anchor?: 'start' | 'middle' | 'end';
  op?: number; ls?: number; dy?: number}> = ({x, y, text, size = 56, fill = C.snow, anchor = 'start', op = 1, ls = 0, dy = 0}) => (
  <text x={x} y={y + dy} fill={fill} fontFamily={MONO_F} fontSize={size} fontWeight={700} textAnchor={anchor} opacity={op}
    letterSpacing={ls} stroke={C.room} strokeWidth={size >= 100 ? 10 : 7} paintOrder="stroke" strokeLinejoin="round">{text}</text>
);

// Water light: wavy caustic lines inside a box, drifting with the frame (the scene's own water).
export const Caustics: React.FC<{frame: number; x: number; y: number; w: number; h: number; n?: number; color?: string;
  op?: number; amp?: number; speed?: number}> = ({frame, x, y, w, h, n = 12, color = '#6F8E8C', op = 0.3, amp = 16, speed = 0.12}) => {
  const rows = [];
  for (let k = 0; k < n; k++) {
    const y0 = y + ((k + 0.5) * h) / n;
    const dir = k % 2 === 0 ? 1 : -1;
    const wl = k % 2 === 0 ? 210 : 150;
    const ph = frame * speed * dir + k * 1.7;
    let d = '';
    for (let xx = x; xx <= x + w; xx += 18) {
      const yy = y0 + Math.sin(((xx - x) / wl) * Math.PI * 2 + ph) * amp + Math.sin(xx / 61 + ph * 0.7) * amp * 0.4;
      d += (xx === x ? 'M ' : ' L ') + xx.toFixed(0) + ' ' + yy.toFixed(1);
    }
    rows.push(<path key={k} d={d} stroke={color} strokeWidth={4} fill="none" opacity={op} strokeLinecap="round" />);
  }
  return <g>{rows}</g>;
};

// Suspended particles drifting in water or air.
export const Motes: React.FC<{frame: number; x: number; y: number; w: number; h: number; n?: number; op?: number; r?: number}> =
  ({frame, x, y, w, h, n = 30, op = 0.22, r = 4}) => (
    <g>
      {Array.from({length: n}, (_, i) => {
        const px = x + ((i * 211 + frame * (1.1 + (i % 4) * 0.45)) % w);
        const py = y + ((i * 137 + frame * (0.3 + (i % 3) * 0.2)) % h) + Math.sin(frame * 0.06 + i) * 14;
        return <circle key={i} cx={px} cy={py} r={r + (i % 3) * 2} fill={C.key} opacity={op} />;
      })}
    </g>
  );

const V143Room: React.FC<{frame: number}> = ({frame}) => (
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    <rect width={W} height={H} fill={C.room} />
    <Caustics frame={frame} x={0} y={0} w={W} h={H} />
  </svg>
);
export default V143Room;
