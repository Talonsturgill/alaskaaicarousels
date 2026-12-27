import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, at, ramp, lerp, camT, rnd, GOLD, PAPER, NAVY, INK, CORAL, SEA, DIM, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3-a chat window: the bot's reply bubble pops on "chatbot" (bars, not invented words).
const Chat: React.FC<{film: FilmData; f: number; from: number; dur: number}> = ({film, f, from, dur}) => {
  const hit = at(film, 'l3', 'chatbot');
  const ask = ramp(f, from - sec(0.3), 0.3);
  const typing = f < hit;
  const reply = ramp(f, hit - sec(0.1), 0.22, EASE.decel);
  const lab = ramp(f, at(film, 'l3', 'lists') - sec(0.12), 0.25);
  const t = clamp01((f - from) / Math.max(1, dur));
  return (
    <>
      <g transform={camT(lerp(1.0, 1.05, EASE.inOut(t)), 540, 720)}>
        <rect x={250} y={420} width={580} height={640} rx={40} fill={NAVY} stroke={PAPER} strokeOpacity={0.5} strokeWidth={5} />
        <rect x={250} y={420} width={580} height={86} rx={40} fill={SEA} opacity={0.9} />
        <text x={540} y={478} fontFamily={MONO} fontSize={48} fontWeight={700} fill={NAVY} textAnchor="middle">CHATBOT</text>
        <g opacity={ask} transform={`translate(0 ${(1 - ask) * 20})`}>
          <rect x={470} y={550} width={320} height={110} rx={30} fill={GOLD} />
          <rect x={500} y={584} width={240} height={14} rx={7} fill={NAVY} opacity={0.6} />
          <rect x={500} y={614} width={170} height={14} rx={7} fill={NAVY} opacity={0.6} />
        </g>
        {typing && (
          <g>
            <rect x={290} y={700} width={170} height={84} rx={30} fill={PAPER} />
            {[0, 1, 2].map((i) => <circle key={i} cx={335 + i * 40} cy={742 - Math.max(0, Math.sin(f / 3 - i)) * 10} r={11} fill={INK} />)}
          </g>
        )}
        {reply > 0 && (
          <g transform={`translate(290 700) scale(${lerp(0.6, 1, reply)})`} opacity={reply}>
            <rect x={0} y={0} width={420} height={170} rx={30} fill={PAPER} />
            <rect x={32} y={36} width={340} height={14} rx={7} fill={INK} opacity={0.5} />
            <rect x={32} y={74} width={300} height={14} rx={7} fill={INK} opacity={0.5} />
            <rect x={32} y={112} width={210} height={14} rx={7} fill={INK} opacity={0.5} />
          </g>
        )}
      </g>
      <Chip x={540} y={300} text="EXAMPLES THE NOTICE LISTS" k={lab} color={PAPER} fg={INK} />
    </>
  );
};

// s3-b a voice line: the handset's sound bars swell as it answers on "answers".
const Voice: React.FC<{film: FilmData; f: number; from: number; dur: number}> = ({film, f, from, dur}) => {
  const hit = at(film, 'l3', 'answers');
  const amp = ramp(f, hit - sec(0.2), 0.2, EASE.decel);
  const t = clamp01((f - from) / Math.max(1, dur));
  const bars = [];
  for (let i = 0; i < 15; i++) {
    const h = 24 + (60 + 150 * rnd(i + 3)) * (0.25 + 0.75 * amp) * (0.6 + 0.4 * Math.abs(Math.sin(f / 3 + i * 0.8)));
    bars.push(<rect key={i} x={250 + i * 42} y={900 - h / 2} width={24} height={h} rx={12} fill={i % 2 ? SEA : GOLD} />);
  }
  return (
    <g transform={camT(lerp(1.08, 1.0, EASE.inOut(t)), 540, 760)}>
      <circle cx={540} cy={560} r={lerp(120, 150, amp)} fill={SEA} opacity={0.18 + 0.12 * Math.sin(f / 4)} />
      <circle cx={540} cy={560} r={110} fill={PAPER} />
      <g transform="rotate(-35 540 560)">
        <path d="M 488 500 Q 452 560 488 620" stroke={NAVY} strokeWidth={34} fill="none" strokeLinecap="round" />
        <rect x={478} y={470} width={78} height={44} rx={16} fill={NAVY} />
        <rect x={478} y={606} width={78} height={44} rx={16} fill={NAVY} />
      </g>
      {bars}
      <text x={540} y={1090} fontFamily={MONO} fontSize={48} fontWeight={700} fill={PAPER} textAnchor="middle">VOICE RESPONSE</text>
    </g>
  );
};

// s3-c large data sets: a sifting bar sweeps a field of records and lifts out red flags on "sift".
const Sift: React.FC<{film: FilmData; f: number; from: number; dur: number}> = ({film, f, from, dur}) => {
  const hit = at(film, 'l3', 'sift');
  const sweep = EASE.inOut(clamp01((f - (hit - sec(0.35))) / sec(0.9)));
  const lab = ramp(f, at(film, 'l3', 'data') - sec(0.12), 0.25);
  const t = clamp01((f - from) / Math.max(1, dur));
  const sx = lerp(150, 930, sweep);
  const dots = [];
  for (let r = 0; r < 11; r++) {
    for (let c = 0; c < 14; c++) {
      const i = r * 14 + c;
      const x = 170 + c * 55 + (rnd(i) - 0.5) * 12;
      const y = 420 + r * 56 + Math.sin(f / 9 + i) * 3;
      const flag = rnd(i + 50) > 0.93;
      const passed = x < sx;
      const lift = flag && passed ? EASE.decel(clamp01((sx - x) / 120)) : 0;
      dots.push(
        <g key={i}>
          <circle cx={x} cy={y - lift * 22} r={flag && passed ? 13 : 9} fill={flag && passed ? CORAL : passed ? DIM : PAPER} opacity={passed && !flag ? 0.45 : 0.9} />
          {lift > 0 && <path d={`M ${x} ${y - lift * 22 - 12} l 0 -36 l 26 10 l -26 10`} fill={CORAL} stroke={CORAL} strokeWidth={3} opacity={lift} />}
        </g>,
      );
    }
  }
  return (
    <>
      <g transform={camT(lerp(1.0, 1.04, EASE.inOut(t)), 540, 700)}>
        {dots}
        <rect x={sx - 6} y={380} width={12} height={640} rx={6} fill={GOLD} opacity={sweep > 0 && sweep < 1 ? 1 : 0.5} />
      </g>
      <Chip x={540} y={1050} text="RED FLAGS AND TRENDS" k={lab} color={NAVY} fg={CORAL} />
    </>
  );
};

const V3Examples: React.FC<Props> = ({film, shot, frame: f}) => {
  const mode = shot.shot_id === 's3-a' ? 0 : shot.shot_id === 's3-b' ? 1 : 2;
  return (
    <Frame>
      <Desk f={f} tint={['#0f4a52', '#1d5a4a', '#33333d'][mode]} dust={mode === 2 ? '#f0a090' : '#f3d48a'} />
      {mode === 0 && <Chat film={film} f={f} from={shot.from} dur={shot.dur} />}
      {mode === 1 && <Voice film={film} f={f} from={shot.from} dur={shot.dur} />}
      {mode === 2 && <Sift film={film} f={f} from={shot.from} dur={shot.dur} />}
    </Frame>
  );
};
export default V3Examples;
