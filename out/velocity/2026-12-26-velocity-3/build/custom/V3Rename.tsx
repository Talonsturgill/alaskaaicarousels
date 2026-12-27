import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, Sheet, at, ramp, lerp, camT, GOLD, PAPER, NAVY, INK, CORAL, DIM, SERIF, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-a: the initiative's name, 2025 above 2026. On "Super" the 2026 line's "Artificial" is struck
// and NCUA's "Super Intelligence" types in, in quotes.
const V3Rename: React.FC<Props> = ({film, shot, frame: f}) => {
  const hit = at(film, 'l2', 'Super');
  const strike = ramp(f, hit - sec(0.2), 0.2, EASE.inOut);
  const type = clamp01((f - hit) / sec(0.5));
  const word = '"Super Intelligence"';
  const shown = word.slice(0, Math.round(word.length * type));
  // The cap label waits until the type-in has finished (one focal motion at a time) and sits above the page, clear of the captions.
  const lab = ramp(f, at(film, 'l2', 'Intelligence') + sec(0.45), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const caret = Math.floor(f / 8) % 2 === 0 && type < 1 && type > 0;
  return (
    <Frame>
      <Desk f={f} tint="#5a2438" />
      <g transform={camT(lerp(1.0, 1.07, EASE.inOut(t)), 540, 760, lerp(0, -18, t), 0)}>
        <Sheet x={90} y={360} w={900} h={680} rot={1.5}>
          <text x={140} y={430} fontFamily={MONO} fontSize={48} fontWeight={700} fill={DIM}>2025 ROUND</text>
          <text x={140} y={500} fontFamily={SERIF} fontSize={50} fill={DIM}>Technology, Cybersecurity,</text>
          <text x={140} y={560} fontFamily={SERIF} fontSize={50} fill={DIM}>and Artificial Intelligence</text>
          <line x1={140} y1={610} x2={940} y2={610} stroke={DIM} strokeWidth={2} strokeDasharray="10 8" />
          <text x={140} y={690} fontFamily={MONO} fontSize={48} fontWeight={700} fill={INK}>2026 ROUND</text>
          <text x={140} y={760} fontFamily={SERIF} fontSize={54} fontWeight={700} fill={INK}>Technology, Cybersecurity,</text>
          <text x={140} y={826} fontFamily={SERIF} fontSize={54} fontWeight={700} fill={INK} opacity={1 - strike * 0.55}>and Artificial Intelligence</text>
          <line x1={225} y1={808} x2={lerp(225, 820, strike)} y2={808} stroke={CORAL} strokeWidth={8} strokeLinecap="round" opacity={strike > 0 ? 1 : 0} />
          {type > 0 && (
            <g>
              <rect x={130} y={856} width={lerp(30, 640, type)} height={84} rx={8} fill={GOLD} opacity={0.35} />
              <text x={140} y={918} fontFamily={SERIF} fontSize={60} fontWeight={700} fill={INK}>{shown}{caret ? '|' : ''}</text>
            </g>
          )}
        </Sheet>
      </g>
      <Chip x={540} y={232} text="SAME $25,000 CAP" k={lab} color={NAVY} fg={GOLD} />
    </Frame>
  );
};
export default V3Rename;
