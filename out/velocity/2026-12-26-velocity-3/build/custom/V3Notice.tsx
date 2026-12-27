import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, Sheet, Ruled, at, ramp, lerp, camT, GOLD, PAPER, NAVY, INK, CORAL, DIM, GREY, SERIF, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1-c: the Federal Register notice; an OPEN stamp slams onto it on "December".
const V3Notice: React.FC<Props> = ({film, shot, frame: f}) => {
  const hit = at(film, 'l1', 'December');
  const s = ramp(f, hit - sec(0.16), 0.16, EASE.accel);
  const shake = f >= hit && f < hit + sec(0.2) ? Math.sin(f * 3) * 6 * (1 - (f - hit) / sec(0.2)) : 0;
  const lab = ramp(f, at(film, 'l1', '22nd') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  return (
    <Frame>
      <Desk f={f} tint="#6a4630" />
      <g transform={`${camT(lerp(1.04, 1.0, EASE.inOut(t)), 540, 760)} translate(${shake} 0)`}>
        <Sheet x={130} y={350} w={820} h={700} rot={-2}>
          <text x={170} y={402} fontFamily={MONO} fontSize={40} fontWeight={700} fill={GREY}>FEDERAL REGISTER</text>
          <line x1={170} y1={410} x2={910} y2={410} stroke={INK} strokeWidth={3} />
          <text x={170} y={476} fontFamily={SERIF} fontSize={50} fontWeight={700} fill={INK}>National Credit Union</text>
          <text x={170} y={534} fontFamily={SERIF} fontSize={50} fontWeight={700} fill={INK}>Administration</text>
          <text x={170} y={592} fontFamily={SERIF} fontSize={36} fontStyle="italic" fill={INK}>CDRLF grant round notice</text>
          <Ruled x={170} y={630} w={720} n={11} seed={3} />
        </Sheet>
        {s > 0 && (
          <g transform={`translate(560 820) rotate(-9) scale(${lerp(1.7, 1, s)})`} opacity={s}>
            <rect x={-330} y={-96} width={660} height={192} rx={14} fill="rgba(241,235,221,0.6)" stroke={CORAL} strokeWidth={9} />
            <text x={0} y={-14} fontFamily={MONO} fontSize={56} fontWeight={800} fill={CORAL} textAnchor="middle" letterSpacing={4}>OPEN</text>
            <text x={0} y={60} fontFamily={MONO} fontSize={56} fontWeight={800} fill={CORAL} textAnchor="middle">DECEMBER 22ND</text>
          </g>
        )}
      </g>
      <Chip x={540} y={1050} text="NOON EASTERN" k={lab} color={NAVY} fg={GOLD} />
    </Frame>
  );
};
export default V3Notice;
