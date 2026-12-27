import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, at, ramp, lerp, camT, GOLD, PAPER, NAVY, INK, DIM, GREY, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const ROWS = [['GLOBAL', 'ANCHORAGE'], ['MATANUSKA VALLEY', 'PALMER'], ['TONGASS', 'KETCHIKAN']];

// s5-b: the federal data rows; on "September" a gold sweep lights each row's low-income flag.
const V3Rows: React.FC<Props> = ({film, shot, frame: f}) => {
  const hit = at(film, 'l5', 'September');
  const lab = ramp(f, at(film, 'l5', 'in') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  return (
    <Frame>
      <Desk f={f} tint="#3a4824" />
      <g transform={camT(lerp(1.06, 1.0, EASE.inOut(t)), 540, 700, lerp(14, -14, t), 0)}>
        <rect x={110} y={420} width={860} height={640} rx={18} fill={PAPER} />
        <text x={150} y={486} fontFamily={MONO} fontSize={48} fontWeight={700} fill={GREY}>CREDIT UNION</text>
        <text x={930} y={486} fontFamily={MONO} fontSize={48} fontWeight={700} fill={GREY} textAnchor="end">FLAG</text>
        <line x1={140} y1={510} x2={940} y2={510} stroke={INK} strokeWidth={3} />
        {ROWS.map((r, i) => {
          const y = 530 + i * 176;
          const k = ramp(f, hit - sec(0.15) + sec(0.12 * i), 0.25, EASE.decel);
          return (
            <g key={i}>
              <rect x={130} y={y} width={lerp(0, 820, k)} height={160} rx={10} fill={GOLD} opacity={0.4} />
              <text x={150} y={y + 66} fontFamily={MONO} fontSize={48} fontWeight={700} fill={INK}>{r[0]}</text>
              <text x={150} y={y + 128} fontFamily={MONO} fontSize={48} fill={GREY}>{r[1]}</text>
              <g transform={`translate(880 ${y + 80}) scale(${lerp(0.8, 1, k)})`}>
                <rect x={-44} y={-44} width={88} height={88} rx={12} fill={k > 0.5 ? NAVY : '#d9d0bc'} />
                <text x={0} y={18} fontFamily={MONO} fontSize={56} fontWeight={800} fill={k > 0.5 ? GOLD : INK} textAnchor="middle">1</text>
              </g>
            </g>
          );
        })}
      </g>
      <Chip x={540} y={330} text="NCUA LOW-INCOME FLAG" k={lab} color={NAVY} fg={PAPER} />
    </Frame>
  );
};
export default V3Rows;
