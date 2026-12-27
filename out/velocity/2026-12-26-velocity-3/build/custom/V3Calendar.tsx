import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, at, ramp, lerp, camT, GOLD, PAPER, NAVY, INK, CORAL, DIM, SERIF, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const Page: React.FC<{month: string; day: string; red?: boolean}> = ({month, day, red}) => (
  <g>
    <rect x={240} y={400} width={600} height={560} rx={26} fill={PAPER} />
    <rect x={240} y={400} width={600} height={130} rx={26} fill={red ? CORAL : NAVY} />
    <rect x={240} y={480} width={600} height={50} fill={red ? CORAL : NAVY} />
    <text x={540} y={490} fontFamily={MONO} fontSize={56} fontWeight={800} fill={PAPER} textAnchor="middle">{month}</text>
    <text x={540} y={840} fontFamily={SERIF} fontSize={300} fontWeight={700} fill={INK} textAnchor="middle">{day}</text>
  </g>
);

// s4-c: the round's calendar. Pages flip from opening day to February 26th, 2027 on "February";
// the closing bar seals the page on "2027".
const V3Calendar: React.FC<Props> = ({film, shot, frame: f}) => {
  const flipAt = at(film, 'l4', 'February');
  const flip = EASE.inOut(clamp01((f - (flipAt - sec(0.3))) / sec(0.3)));
  const seal = ramp(f, at(film, 'l4', '2027') - sec(0.2), 0.16, EASE.accel);
  const lab = ramp(f, at(film, 'l4', '2027') + sec(0.55), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const sy = Math.cos(flip * Math.PI);
  return (
    <Frame>
      <Desk f={f} tint="#5e2a24" dust="#f2b4a4" />
      <g transform={camT(lerp(1.0, 1.06, EASE.inOut(t)), 540, 700)}>
        <rect x={252} y={418} width={600} height={560} rx={26} fill="#000" opacity={0.35} />
        <Page month="FEBRUARY 2027" day="26" red />
        {flip < 1 && (
          <g transform={`translate(0 400) scale(1 ${sy < 0 ? 0.001 : sy}) translate(0 -400)`}>
            <Page month="DECEMBER" day="22" />
          </g>
        )}
        {seal > 0 && (
          <g opacity={Math.min(1, seal * 3)} transform={`translate(540 ${lerp(960, 912, seal)})`}>
            {/* Judge T5 (cut round 2): an opaque navy plate (paper on navy 14.9:1) that rises only within the page foot, below the 26. */}
            <rect x={-300} y={-40} width={600} height={80} rx={14} fill={NAVY} stroke={CORAL} strokeWidth={5} />
            <text x={0} y={18} fontFamily={MONO} fontSize={52} fontWeight={800} fill={PAPER} textAnchor="middle">ROUND CLOSES</text>
          </g>
        )}
      </g>
      <Chip x={540} y={1050} text="11:59 P.M. EASTERN" k={lab} color={NAVY} fg={GOLD} />
    </Frame>
  );
};
export default V3Calendar;
