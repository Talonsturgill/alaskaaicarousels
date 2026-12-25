// The model room's floor light: the lamp through the inlet's resin throws moving water light on the
// room below the model, two wave sets crossing. Drawn behind every shot of edition 2026-12-24.
import React from 'react';
import {H, W} from '../core';

export const RoomLight: React.FC<{frame: number; top?: number}> = ({frame, top = 1180}) => {
  const rows = [];
  const span = H - top;
  for (let k = 0; k < 13; k++) {
    const y0 = top + (k * span) / 13 + 20;
    const dir = k % 2 === 0 ? 1 : -1;
    const wl = k % 2 === 0 ? 260 : 190;
    const ph = frame * 0.16 * dir + k * 1.3;
    let d = '';
    for (let x = -40; x <= W + 40; x += 20) {
      const y = y0 + Math.sin((x / wl) * Math.PI * 2 + ph) * 22 + Math.sin(x / 97 + ph * 0.6) * 8;
      d += (x === -40 ? 'M ' : ' L ') + x.toFixed(0) + ' ' + y.toFixed(1);
    }
    rows.push(<path key={k} d={d} stroke={k % 2 === 0 ? '#1F3445' : '#182A39'} strokeWidth={9} fill="none" opacity={0.7 * Math.max(0.3, 1 - k / 13)} strokeLinecap="round" />);
  }
  const motes = [];
  for (let i = 0; i < 26; i++) {
    const x = (i * 211 + frame * (1.2 + (i % 4) * 0.5)) % (W + 40) - 20;
    const y = top + ((i * 137) % span) + Math.sin(frame * 0.05 + i) * 30;
    motes.push(<circle key={`m${i}`} cx={x} cy={y} r={4 + (i % 3) * 2} fill="#D8E4EF" opacity={0.18} />);
  }
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v143floor" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#050B14" />
          <stop offset="40%" stopColor="#0B1724" />
          <stop offset="100%" stopColor="#050B14" />
        </linearGradient>
      </defs>
      <rect x={0} y={top} width={W} height={span} fill="url(#v143floor)" />
      {rows}
      {motes}
    </svg>
  );
};

const V143Room: React.FC<{frame: number}> = ({frame}) => <RoomLight frame={frame} />;
export default V143Room;
