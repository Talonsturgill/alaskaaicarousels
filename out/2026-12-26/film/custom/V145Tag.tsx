import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, DISP, Defs, Press, Room, Tag, at, pressTravel, stamp, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2b: the PROPOSED tag swings into the oxide light on "rule".
// s4c: the same tag, on the controller, takes the SECURITY RULE stamp on "rule".
const V145Tag: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const id = String(shot.shot_id);
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  if (id.startsWith('s2')) {
    const tR = at(film, 'l2', 'says');
    // swings in from the top-left, settles on "rule" with a damped sway
    const a = EASE.decel(clamp01((f - shot.from) / Math.max(1, tR - shot.from)));
    const t = Math.max(0, f - tR);
    const rot = f < tR ? -38 * (1 - a) : 7 * Math.exp(-t / 14) * Math.sin(t / 3.2);
    const y = 300 + 260 * a;
    const bok: React.ReactNode[] = [];
    for (let i = 0; i < 18; i++) {
      const bx = 80 + ((i * 197) % 960);
      const by = 260 + ((i * 331) % 900);
      bok.push(<circle key={i} cx={bx} cy={by} r={50 + (i % 4) * 14} fill={i % 5 === 0 ? C.gold : C.oxide} opacity={0.22 + 0.1 * Math.sin(f / 6 + i)} filter="url(#v145soft)" />);
    }
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
        <Defs />
        <Room floor="console" f={f} glow={C.oxide} />
        <g transform={`translate(540 640) scale(${1 + 0.05 * k}) translate(-540 -640)`}>{bok}</g>
        <Tag x={540} y={y} rot={rot} w={620} wireLen={420} />
      </svg>
    );
  }
  // s4c
  const tR = at(film, 'l4', 'rule');
  const st = stamp(f, tR);
  const p = pressTravel(f, shot.from + sec(0.2), tR, 0.3);
  const face = -100 + (760 - -100) * p;
  const sway = f < tR ? 2 * Math.sin(f / 11) : 2 * Math.sin(f / 11) + 5 * Math.exp(-(f - tR) / 8) * Math.sin((f - tR) / 2.2);
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room floor="rack" f={f} />
      {/* the controller behind, out of focus */}
      <g filter="url(#v145soft)" opacity={0.75} transform={`translate(540 640) scale(${1.05 + 0.04 * k}) translate(-540 -640)`}>
        <rect x={60} y={180} width={960} height={980} rx={10} fill={C.plate} opacity={0.35} />
        {Array.from({length: 6}).map((_, i) => (
          <g key={i}>
            <rect x={110 + i * 150} y={300} width={120} height={700} rx={8} fill={C.module} />
            <circle cx={170 + i * 150} cy={360} r={14} fill={i === 2 ? C.gold : '#BFE3C8'} />
          </g>
        ))}
      </g>
      <Tag x={540} y={470} rot={sway} w={640} wireLen={300}>
        <g opacity={st.o} transform={`translate(371 245) rotate(-5) scale(${st.s}) translate(-371 -245)`}>
          <rect x={156} y={200} width={430} height={84} rx={8} fill="none" stroke="#1B3A52" strokeWidth={6} />
          <text x={371} y={258} textAnchor="middle" fontFamily={DISP} fontWeight={750} fontSize={40} letterSpacing={1} textLength={380} lengthAdjust="spacingAndGlyphs" fill="#1B3A52">SECURITY RULE</text>
        </g>
      </Tag>
      {f < tR + sec(0.7) ? <Press x={591} face={face} w={470} color="#1B3A52" /> : null}
    </svg>
  );
};
export default V145Tag;
