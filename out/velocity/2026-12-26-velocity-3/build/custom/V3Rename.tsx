import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, Sheet, at, ramp, lerp, camT, GOLD, PAPER, NAVY, INK, CORAL, DIM, GREY, SERIF, MONO} from './V3Parts';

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
  // It enters at 'Intelligence' + 0.5 s (about 7.6 s): after the type-in ends (7.09 s) and clear of the caption changes at 7.13 and 8.17 s.
  const lab = ramp(f, at(film, 'l2', 'Intelligence') + sec(0.5), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const caret = Math.floor(f / 8) % 2 === 0 && type < 1 && type > 0;
  return (
    <Frame>
      <Desk f={f} tint="#5a2438" />
      <g transform={camT(lerp(1.0, 1.04, EASE.inOut(t)), 540, 760)}>
        <Sheet x={90} y={360} w={900} h={680} rot={1.5}>
          <text x={175} y={430} fontFamily={MONO} fontSize={48} fontWeight={700} fill={GREY}>2025 ROUND</text>
          <text x={175} y={500} fontFamily={SERIF} fontSize={50} fill={GREY}>Technology, Cybersecurity,</text>
          <text x={175} y={560} fontFamily={SERIF} fontSize={50} fill={GREY}>and Artificial Intelligence</text>
          <line x1={175} y1={610} x2={900} y2={610} stroke={GREY} strokeWidth={2} strokeDasharray="10 8" />
          <text x={175} y={690} fontFamily={MONO} fontSize={48} fontWeight={700} fill={INK}>2026 ROUND</text>
          <text x={175} y={760} fontFamily={SERIF} fontSize={54} fontWeight={700} fill={INK}>Technology, Cybersecurity,</text>
          <text x={175} y={826} fontFamily={SERIF} fontSize={54} fontWeight={700} fill={INK} opacity={1 - strike * 0.3}>and Artificial Intelligence</text>
          <line x1={262} y1={808} x2={lerp(262, 858, strike)} y2={808} stroke={CORAL} strokeWidth={8} strokeLinecap="round" opacity={strike > 0 ? 1 : 0} />
          {type > 0 && (
            <g>
              <rect x={165} y={856} width={lerp(30, 640, type)} height={84} rx={8} fill={GOLD} opacity={0.35} />
              <text x={175} y={918} fontFamily={SERIF} fontSize={60} fontWeight={700} fill={INK}>{shown}{caret ? '|' : ''}</text>
            </g>
          )}
          <Chip x={540} y={958} text="SAME $25,000 CAP" k={lab} color={NAVY} fg={GOLD} />
        </Sheet>
      </g>
    </Frame>
  );
};
export default V3Rename;
