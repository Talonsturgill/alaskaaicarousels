import React from 'react';
import {W, H, clamp01, lerp, sec, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BG, GOLD, PALE, DIM, MONOF, SERIFF, at, fadeIn, prog} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const INK = '#13201B', PAPER = '#EEF1EE', RED = '#B03A2E';

// a plain figure, no likeness: head, shoulders, one arm that can lift
const Figure: React.FC<{x: number; y: number; s: number; lift: number; bob: number; color: string}> = ({x, y, s, lift, bob, color}) => (
  <g transform={`translate(${x} ${y + bob}) scale(${s})`}>
    <path d="M-70,170 C-70,60 -45,40 0,40 C45,40 70,60 70,170 Z" fill={color} />
    <circle cx={0} cy={0} r={38} fill={color} />
    <g transform={`rotate(${lerp(10, -120, lift)} 48 70)`}>
      <rect x={40} y={62} width={22} height={95} rx={11} fill={color} />
    </g>
  </g>
);

const V144Paper: React.FC<Props> = ({film, shot, frame}) => {
  const isA = shot.shot_id === 's2a';
  const open = isA ? prog(frame, at(film, 'l2', 'paper'), 0.45, 0.1) : 1;
  const pop = isA ? settle(clamp01((frame - at(film, 'l2', 'two') + sec(0.1)) / sec(0.35))) : 1;
  const hl = isA ? fadeIn(frame, at(film, 'l2', 'scientists')) : 1;
  const lift = isA ? 0 : prog(frame, at(film, 'l3', 'attribute'), 0.4, 0.15);
  const st = isA ? 0 : clamp01((frame - at(film, 'l3', 'radians') + 2) / sec(0.3));
  const stS = settle(st);
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const k = isA ? lerp(1.0, 1.04, clamp01(t)) : lerp(1.16, 1.22, clamp01(t));
  const cx = isA ? 540 : 600, cy = isA ? 720 : 760;
  const bob = Math.sin(frame * 0.18) * 4;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, background: BG}}>
      <rect width={W} height={H} fill={BG} />
      <g transform={`translate(${540 - cx * k} ${cy - cy * k}) scale(${k})`}>
        <g transform={`translate(0 ${lerp(60, 0, open)})`} opacity={open}>
          <rect x={150} y={340} width={780} height={700} rx={8} fill={PAPER} />
          <rect x={150} y={340} width={780} height={14} fill={GOLD} />
          <text x={190} y={410} fill={DIM} fontFamily={MONOF} fontSize={30}>JOURNAL OF VIBRATION AND ACOUSTICS</text>
          <text x={190} y={485} fill={INK} fontFamily={SERIFF} fontSize={54} fontWeight={700}>Seismic noise and</text>
          <text x={190} y={545} fill={INK} fontFamily={SERIFF} fontSize={54} fontWeight={700}>permafrost near Fairbanks</text>
          <text x={190} y={600} fill={DIM} fontFamily={MONOF} fontSize={36}>Online December 20th</text>
          <line x1={190} y1={630} x2={890} y2={630} stroke={PALE} strokeWidth={3} />
          <text x={190} y={690} fill={INK} fontFamily={MONOF} fontSize={44}>11 authors</text>
          <rect x={176} y={712} width={700} height={66} rx={6} fill={GOLD} opacity={0.85 * hl} />
          <text x={190} y={760} fill={INK} fontFamily={MONOF} fontSize={44} fontWeight={hl > 0.5 ? 700 : 400}>Two at UAF EWHALE Lab</text>
          <text x={190} y={830} fill={INK} fontFamily={MONOF} fontSize={44}>About 15 months of noise</text>
        </g>
        <g opacity={Math.min(1, pop)} transform={`translate(0 ${lerp(80, 0, Math.min(1, pop))})`}>
          <Figure x={700} y={880} s={0.9} lift={lift} bob={bob} color={GOLD} />
          <Figure x={840} y={895} s={0.82} lift={0} bob={-bob} color={PALE} />
        </g>
        <g opacity={st} transform={`translate(470 940) rotate(-8) scale(${lerp(1.5, 1, Math.min(1, stS))})`}>
          <rect x={-250} y={-70} width={500} height={140} rx={10} fill="none" stroke={RED} strokeWidth={8} />
          <text x={0} y={2} textAnchor="middle" fill={RED} fontFamily={MONOF} fontSize={66} fontWeight={700}>0.06 RADIANS</text>
          <text x={0} y={50} textAnchor="middle" fill={RED} fontFamily={MONOF} fontSize={26}>ATTRIBUTED TO NOISE DIRECTION</text>
        </g>
      </g>
    </svg>
  );
};
export default V144Paper;
