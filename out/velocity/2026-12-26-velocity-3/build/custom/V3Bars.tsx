import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, at, ramp, lerp, GOLD, PAPER, NAVY, DIM, PALE, MONO, METER, OPEN_FILL} from './V3Parts';
import {Ceiling, Column} from './V3Meter';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// Column centres keep every name inside x 120 to 900 with equal 67 px gaps between the names (GLOBAL 125 to 300, MATANUSKA 367 to 627, TONGASS 693 to 895).
const COLS = [{cx: 212, name: ['GLOBAL']}, {cx: 497, name: ['MATANUSKA', 'VALLEY']}, {cx: 794, name: ['TONGASS']}];
const BARS = [{y: 900, text: 'LOW-INCOME DESIGNATION'}, {y: 720, text: 'SAM REGISTRATION'}, {y: 560, text: '12 CFR PART 705 RULES'}];

// s5-c, the payoff: three gold columns push through the first bar on "clear"; the higher bars stay ahead.
// The ticked columns hold still under the music credit (drawn from about 28.66 s); only in the last 0.42 s do they gather into frame 0's single column under the $25,000 ceiling, so the film loops.
const V3Bars: React.FC<Props> = ({film, shot, frame: f}) => {
  const clear = at(film, 'l5', 'clear');
  const ahead = ramp(f, at(film, 'l5', 'bar') - sec(0.12), 0.25);
  const end = shot.from + shot.dur;
  const g = EASE.inOut(clamp01((f - (end - sec(0.42))) / sec(0.38)));
  const climb = EASE.decel(clamp01((f - (clear - sec(0.45))) / sec(0.5)));
  const bottom = METER.bottom;
  const yFill = lerp(lerp(950, 790, climb), bottom - OPEN_FILL * (bottom - METER.top), g);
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
            <rect x={125} y={b.y - 7} width={770} height={14} rx={7} fill={i === 0 ? GOLD : DIM} opacity={i === 0 ? 0.5 + 0.5 * lit : 0.5} strokeDasharray="0" />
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
                <circle cx={c.cx} cy={900} r={30} fill={NAVY} stroke={GOLD} strokeWidth={6} />
                <path d={`M ${c.cx - 13} 901 L ${c.cx - 3} 912 L ${c.cx + 15} 889`} stroke={GOLD} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" />
              </g>
            )}
            {c.name.map((n, j) => (
              <text key={j} x={c.cx} y={1036 + j * 52} fontFamily={MONO} fontSize={48} fontWeight={700} fill={PAPER} textAnchor="middle" opacity={1 - g}>{n}</text>
            ))}
          </g>
        );
      })}
      {BARS.map((b, i) => {
        const lit = i === 0 ? climb : 0;
        const w = b.text.length * 48 * 0.61 + 40;
        return (
          <g key={'l' + i} opacity={1 - g}>
            <rect x={540 - w / 2} y={b.y - 84} width={w} height={64} rx={10} fill={NAVY} stroke={i === 0 ? GOLD : DIM} strokeWidth={3} strokeOpacity={i === 0 ? 0.4 + 0.6 * lit : 0.5} />
            <text x={540} y={b.y - 35} fontFamily={MONO} fontSize={48} fontWeight={700} fill={i === 0 ? (lit > 0.5 ? GOLD : PAPER) : PALE} textAnchor="middle">{b.text}</text>
          </g>
        );
      })}
      <Chip x={540} y={340} text="MORE CONDITIONS AHEAD" k={ahead * (1 - g)} color={NAVY} fg={PAPER} />
    </Frame>
  );
};
export default V3Bars;
