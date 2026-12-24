import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {Hand, Tag, ws, RED, INK} from './V1Card';

// 2026-12-23-velocity-1, round 2. Notices on the artist's corkboard, lettered to be read on a phone
// (every row at least 50 px cap height, all inside x 150 to 930). s1b: the artist's finger lands on
// CLOSES DEC 31 on "last". s3a: the artist pins the guidelines sheet on "guidelines" and the culture and
// values rows light on "ask".

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const Cork: React.FC<{t: number}> = ({t}) => (
  <g>
    <rect x={0} y={0} width={W} height={H} fill="#8a6440" />
    {Array.from({length: 220}).map((_, i) => (
      <circle key={i} cx={(i * 397) % W} cy={(i * 613) % 1500} r={2 + (i % 3)} fill={i % 2 ? '#a57c52' : '#6f4f31'} opacity={0.6} />
    ))}
    <rect x={0} y={1300} width={W} height={620} fill="#3a2a1e" />
    <rect x={0} y={1290} width={W} height={20} fill="#5a4330" />
    {/* a pinned study sketch and a string of lights keep the wall alive */}
    {Array.from({length: 9}).map((_, i) => (
      <circle key={i} cx={60 + i * 120} cy={62 + Math.sin(i) * 10} r={11} fill={['#ffd36b', '#ff7a6b', '#8fe3b0'][i % 3]}
        opacity={0.55 + 0.45 * Math.abs(Math.sin(t * 2.2 + i * 1.3))} />
    ))}
    <path d="M0,60 Q540,110 1080,60" fill="none" stroke="#2a2a2a" strokeWidth={3} />
  </g>
);

const Pin: React.FC<{x: number; y: number; c?: string; s?: number}> = ({x, y, c = RED, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <circle cx={4} cy={6} r={16} fill="#000" opacity={0.3} />
    <circle cx={0} cy={0} r={16} fill={c} />
    <circle cx={-5} cy={-5} r={5} fill="#fff" opacity={0.5} />
  </g>
);

const V1Notice: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const s0 = shot.from / FPS;
  const s1 = (shot.from + shot.dur) / FPS;
  const push = lerp(1, 1.035, EASE.inOut(clamp01((t - s0) / (s1 - s0))));

  if (shot.shot_id === 's1b') {
    const tl = ws(film, 'l1', 'last');
    const te = ws(film, 'l1', 'enter');
    const tap = EASE.decel(clamp01((t - (tl - 0.3)) / 0.3));
    const press = t > tl && t < tl + 0.18 ? Math.sin(((t - tl) / 0.18) * Math.PI) * 8 : 0;
    const lit = EASE.decel(clamp01((t - tl) / 0.2));
    const tick = EASE.decel(clamp01((t - te) / 0.25));
    const rowY = [560, 690, 820];
    const fx = lerp(1010, 905, tap), fy = lerp(980, rowY[1] - 24, tap) + press;
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden'}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <Cork t={t} />
          <g transform={`translate(540 640) scale(${push}) translate(-540 -640)`}>
            <rect x={156} y={236} width={780} height={850} rx={6} fill="#000" opacity={0.35} />
            <rect x={146} y={222} width={780} height={850} rx={6} fill="#fbf7ee" />
            <rect x={146} y={222} width={780} height={20} fill={RED} />
            <text x={196} y={340} fontFamily={SERIF} fontWeight={800} fontSize={80} fill={INK}>Holiday Card</text>
            <text x={196} y={430} fontFamily={SERIF} fontWeight={800} fontSize={80} fill={INK}>Competition</text>
            <rect x={196} y={462} width={680} height={5} fill={INK} opacity={0.3} />
            <rect x={180} y={rowY[1] - 70} width={lerp(0, 700, lit)} height={92} rx={8} fill="#ffd36b" opacity={0.85} />
            {['OPENS DEC 22', 'CLOSES DEC 31', 'THE 2027 CARD'].map((r, i) => (
              <text key={r} x={200} y={rowY[i]} fontFamily={SERIF} fontWeight={800} fontSize={72} fill={i === 1 ? RED : INK}>{r}</text>
            ))}
            {tick > 0 && (
              <path d={`M850,${rowY[2] - 40} l26,30 l50,-64`} fill="none" stroke="#2f6b3e" strokeWidth={14} strokeLinecap="round"
                strokeLinejoin="round" pathLength={1} strokeDasharray={`${tick} 1`} />
            )}
            <Pin x={190} y={262} />
            <Pin x={882} y={262} c="#2f6b3e" />
          </g>
          <Hand x={fx} y={fy} s={1.1} rot={-38} />
          <Tag />
        </svg>
      </div>
    );
  }

  // s3a: the guidelines sheet
  const tg = ws(film, 'l3', 'guidelines');
  const ta = ws(film, 'l3', 'ask');
  const unfold = EASE.decel(clamp01((t - (tg - 0.3)) / 0.32));
  const pinIn = EASE.decel(clamp01((t - (tg - 0.05)) / 0.15));
  const lit = EASE.decel(clamp01((t - ta) / 0.25));
  const handIn = EASE.inOut(clamp01((t - s0) / Math.max(0.1, tg - 0.05 - s0)));
  const handOut = EASE.inOut(clamp01((t - (tg + 0.25)) / 0.6));
  const hx = lerp(lerp(1060, 868, handIn), 1180, handOut);
  const hy = lerp(lerp(700, 300, handIn), 520, handOut);
  const rows = ['Art should speak to', 'Alaskan culture', 'and values.'];
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <Cork t={t} />
        <g transform={`translate(540 640) scale(${push}) translate(-540 -640)`}>
          <g transform={`translate(540 230) scale(1 ${lerp(0.08, 1, unfold)}) translate(-540 -230)`}>
            <rect x={160} y={244} width={770} height={840} rx={6} fill="#000" opacity={0.35} />
            <rect x={150} y={230} width={770} height={840} rx={6} fill="#f3f6f8" />
            <rect x={150} y={230} width={770} height={130} rx={6} fill="#1f3b57" />
            <text x={535} y={322} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={74} fill="#f3f6f8" letterSpacing={4}>GUIDELINES</text>
            <rect x={176} y={540} width={lerp(0, 720, lit)} height={212} rx={10} fill="#ffd36b" opacity={0.8} />
            {rows.map((r, i) => (
              <text key={r} x={196} y={500 + i * 112} fontFamily={SERIF} fontWeight={700} fontSize={78} fill={i > 0 ? RED : INK}>{r}</text>
            ))}
            <text x={196} y={930} fontFamily={SERIF} fontStyle="italic" fontSize={56} fill="#55606b">Holiday Card Competition</text>
          </g>
          {pinIn > 0 && <Pin x={865} y={262} c="#2f6b3e" s={lerp(1.8, 1, pinIn)} />}
          <Pin x={205} y={262} />
        </g>
        <Hand x={hx} y={hy} s={1.1} rot={-50} />
        <Tag />
      </svg>
    </div>
  );
};
export default V1Notice;
