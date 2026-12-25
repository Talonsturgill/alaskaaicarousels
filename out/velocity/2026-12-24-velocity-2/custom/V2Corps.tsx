// s3a: the Army Corps contracting officer (one figure, one job: issuing the call) raises the bid call on "call".
// Round 3: the card is carried by the hand (it follows the hand every frame), the hand is drawn whole and closed
// on the card's bottom edge, the coal plant icon is gone, and a drawn Corps castle pin sits on the lapel.
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World, target, screenOf} from '../World';
import type {RScene} from '../World';
import {MONO, SANS, tag} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const SKIN = '#f1c08f';
const INK = '#2b2b2b';

// a closed hand gripping a card edge at (0, 0): fingers behind the card, the fist below it, the thumb over the front
const Fist: React.FC = () => (
  <g>
    <rect x={-34} y={-6} width={68} height={58} rx={22} fill={SKIN} stroke={INK} strokeWidth={4} />
    <path d="M -30 12 L 30 12" stroke={INK} strokeWidth={3} opacity={0.55} />
    <path d="M -14 -4 L -14 12 M 2 -4 L 2 12 M 18 -4 L 18 12" stroke={INK} strokeWidth={3} opacity={0.55} />
    <rect x={-40} y={-30} width={24} height={50} rx={12} fill={SKIN} stroke={INK} strokeWidth={4} />
  </g>
);

// US Army Corps of Engineers castle, drawn (no letters): two towers, a centre keep, crenels and a gate
const Castle: React.FC = () => (
  <g>
    <path d="M -22 14 L -22 -6 L -26 -6 L -26 -14 L -20 -14 L -20 -10 L -16 -10 L -16 -14 L -12 -14 L -12 -6 L -6 -6 L -6 -10
      L -2 -10 L -2 -16 L 2 -16 L 2 -10 L 6 -10 L 6 -6 L 12 -6 L 12 -14 L 16 -14 L 16 -10 L 20 -10 L 20 -14 L 26 -14
      L 26 -6 L 22 -6 L 22 14 Z" fill="#d23b2f" stroke="#f4e7c8" strokeWidth={2.5} />
    <path d="M -4 14 L -4 4 A 4 4 0 0 1 4 4 L 4 14 Z" fill="#f4e7c8" />
  </g>
);

const V2Corps: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const hw = target(scene, 'actor:corps.hand', frame, film);
  const cw = target(scene, 'actor:corps.chest', frame, film);
  const hand = hw ? screenOf(hw, 1, cam, shot.angle) : [660, 750];
  const chest = cw ? screenOf(cw, 1, cam, shot.angle) : [540, 1050];
  // the card shows once the hand is up past the shoulder line, and rides on the hand
  const up = clamp01((chest[1] - 120 - hand[1]) / 90);
  const cx = hand[0] - 140, cy = hand[1] - 240;
  return (
    <>
      <World sc={scene} f={frame} cam={cam} angle={shot.angle} film={film} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {/* Corps castle pin on the left lapel */}
        <g transform={`translate(${chest[0] + 42} ${chest[1] - 18}) scale(1.05)`}><Castle /></g>
        <g opacity={up}>
          <g transform={`translate(${cx} ${cy}) rotate(-3 140 240)`}>
            <rect x={0} y={0} width={380} height={250} rx={8} fill="#f3efe4" stroke={INK} strokeWidth={4} />
            <text x={190} y={100} textAnchor="middle" fill="#1b1b1b" fontFamily={SANS} fontWeight={800} fontSize={72}>BID CALL</text>
            <text x={190} y={190} textAnchor="middle" fill="#8a2a1e" fontFamily={MONO} fontSize={64}>EIE490</text>
          </g>
          <g transform={`translate(${hand[0]} ${hand[1]})`}><Fist /></g>
        </g>
        {tag()}
      </svg>
    </>
  );
};
export default V2Corps;
