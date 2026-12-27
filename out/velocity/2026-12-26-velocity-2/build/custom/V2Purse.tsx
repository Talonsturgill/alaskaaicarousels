import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, at, camT, lerp, ramp, INK, PAPER, RED, MONO, SERIF} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4-a: the hubs' funding line, an insert on a ledger form. A cursor blinks in the dollar field and
// blinks out on "no": the field stays blank (C12: the law names no dollar amount for the hubs).
const V2Purse: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const zoom = lerp(1.06, 1.0, EASE.decel(t));
  const no = at(film, 'l4', 'no');
  const out = ramp(f, no - sec(0.1), 0.2);
  const ring = clamp01((f - (no - sec(0.05))) / sec(0.6));
  const blink = Math.floor((f - shot.from) / 7) % 2 === 0 ? 1 : 0;
  const fx = 300, fy = 690, fw = 600, fh = 150;
  return (
    <Frame>
      <Desk f={f} tint="#2a2a20" seed={4} />
      <g transform={camT(zoom, 540, 760)}>
        <rect x={120} y={386} width={860} height={720} rx={10} fill="#000" opacity={0.4} />
        <rect x={110} y={370} width={860} height={720} rx={10} fill={PAPER} />
        <rect x={110} y={370} width={860} height={120} rx={10} fill="#e4dbc6" />
        <text x={160} y={452} fontFamily={MONO} fontSize={56} fontWeight={800} fill={INK} letterSpacing={2}>HUB FUNDING LINE</text>
        <text x={160} y={600} fontFamily={SERIF} fontSize={56} fill={INK} opacity={0.85}>Amount for the hubs</text>
        <text x={160} y={fy + 112} fontFamily={SERIF} fontSize={120} fontWeight={700} fill={INK}>$</text>
        <rect x={fx} y={fy} width={fw} height={fh} rx={10} fill="#fffaf0" stroke={INK} strokeWidth={4} />
        {ring > 0 && ring < 1 && <rect x={fx - 14 * ring} y={fy - 14 * ring} width={fw + 28 * ring} height={fh + 28 * ring} rx={14} fill="none" stroke={RED} strokeWidth={6} opacity={1 - ring} />}
        {out < 1 && <rect x={fx + 34} y={fy + 32} width={8} height={fh - 64} fill={INK} opacity={blink * (1 - out)} />}
        <line x1={160} y1={950} x2={920} y2={950} stroke={INK} strokeWidth={2} opacity={0.3} />
        <line x1={160} y1={1010} x2={700} y2={1010} stroke={INK} strokeWidth={2} opacity={0.3} />
      </g>
    </Frame>
  );
};
export default V2Purse;
