import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, at, ramp, lerp, GOLD, PAPER, NAVY, DIM, MONO, METER, OPEN_FILL} from './V3Parts';
import {Ceiling, Column} from './V3Meter';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const COLS = [{cx: 230, name: ['GLOBAL']}, {cx: 540, name: ['MATANUSKA', 'VALLEY']}, {cx: 850, name: ['TONGASS']}];
const BARS = [{y: 860, text: 'LOW-INCOME DESIGNATION'}, {y: 700, text: 'SAM REGISTRATION'}, {y: 540, text: '12 CFR PART 705 RULES'}];

// s5-c, the payoff: three gold columns push through the first bar on "clear"; the higher bars stay ahead.
// In the last 0.6 s the columns gather into frame 0's single column under the $25,000 ceiling, so the film loops.
const V3Bars: React.FC<Props> = ({film, shot, frame: f}) => {
  const clear = at(film, 'l5', 'clear');
  const ahead = ramp(f, at(film, 'l5', 'bar') - sec(0.12), 0.25);
  const end = shot.from + shot.dur;
  const g = EASE.inOut(clamp01((f - (end - sec(0.62))) / sec(0.58)));
  const climb = EASE.decel(clamp01((f - (clear - sec(0.45))) / sec(0.5)));
  const bottom = METER.bottom;
  const yFill = lerp(lerp(915, 815, climb), bottom - OPEN_FILL * (bottom - METER.top), g);
  const fill = (bottom - yFill) / (bottom - METER.top);
  return (
    <Frame>
      <Desk f={f} />
      <Ceiling k={g} />
      {BARS.map((b, i) => {
        const lit = i === 0 ? climb : 0;
        const op = (1 - g) * (i === 0 ? 1 : 0.55 + 0.45 * (1 - ahead * 0.3));
        return (
          <g key={i} opacity={op}>
            <text x={540} y={b.y - 22} fontFamily={MONO} fontSize={48} fontWeight={700} fill={i === 0 ? (lit > 0.5 ? GOLD : PAPER) : DIM} textAnchor="middle">{b.text}</text>
            <rect x={120} y={b.y - 7} width={840} height={14} rx={7} fill={i === 0 ? GOLD : DIM} opacity={i === 0 ? 0.5 + 0.5 * lit : 0.5} strokeDasharray="0" />
          </g>
        );
      })}
      {COLS.map((c, i) => {
        const cx = lerp(c.cx, 540, g);
        const w = lerp(150, METER.w, g);
        const op = i === 1 ? 1 : 1 - g;
        return (
          <g key={i}>
            <Column cx={cx} w={w} fill={fill} f={f + i * 7} top={METER.top} bottom={bottom} op={op} />
            {climb > 0.6 && (
              <g opacity={(1 - g) * clamp01((climb - 0.6) / 0.4)}>
                <circle cx={c.cx} cy={860} r={30} fill={NAVY} stroke={GOLD} strokeWidth={6} />
                <path d={`M ${c.cx - 13} 861 L ${c.cx - 3} 872 L ${c.cx + 15} 849`} stroke={GOLD} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" />
              </g>
            )}
            {c.name.map((n, j) => (
              <text key={j} x={c.cx} y={1036 + j * 52} fontFamily={MONO} fontSize={48} fontWeight={700} fill={PAPER} textAnchor="middle" opacity={1 - g}>{n}</text>
            ))}
          </g>
        );
      })}
      <Chip x={540} y={340} text="MORE CONDITIONS AHEAD" k={ahead * (1 - g)} color={NAVY} fg={PAPER} />
    </Frame>
  );
};
export default V3Bars;
