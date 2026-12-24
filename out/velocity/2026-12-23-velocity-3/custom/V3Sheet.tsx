import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World} from '../World';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';

// 2026-12-23-velocity-3. Readable documents (every row at least 48 px): CLEAR's price listing (s1c),
// the member's route at the South Terminal checkpoint (s3b), the airport's launch notice beside the
// official (s2a) and CLEAR's discounted rate beside the traveler (s5a). Every mark lands on its word.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
type Mark = {row: number; kind: 'hi' | 'tick'; line: string; word: string};
type Doc = {side: boolean; ref: string; title: string; sub: string; rows: string[]; reveal: [string, string]; marks: Mark[]};

const DOCS: Record<string, Doc> = {
  s1c: {side: false, ref: 'CLEAR+ MEMBERSHIP', title: 'Listed price', sub: "From CLEAR's own website",
        rows: ['CLEAR+ membership', '$219 annually', '150+ lanes, 65 airports'], reveal: ['l1', 'travelers'],
        marks: [{row: 1, kind: 'hi', line: 'l1', word: 'listed'}]},
  s3b: {side: false, ref: 'SOUTH TERMINAL CHECKPOINT', title: "A member's route", sub: 'Illustration',
        rows: ['1. CLEAR+ lane, identity', '2. TSA screening', 'Every passenger screened'], reveal: ['l3', 'south'],
        marks: [{row: 0, kind: 'tick', line: 'l3', word: 'lanes'}, {row: 1, kind: 'hi', line: 'l3', word: 'tsa'}]},
  s2a: {side: true, ref: 'ALASKA AIRPORT SYSTEM', title: 'Launch of CLEAR', sub: 'Ted Stevens Anchorage',
        rows: ['First in Alaska', 'South Terminal', 'CLEAR+ lanes'], reveal: ['l2', 'airport'], marks: []},
  s5a: {side: true, ref: 'CLEAR+ DISCOUNTED RATE', title: 'Who pays less', sub: "CLEAR's own terms",
        rows: ['Service members', 'Government employees'], reveal: ['l5', 'still'],
        marks: [{row: 0, kind: 'hi', line: 'l5', word: 'members'}, {row: 1, kind: 'tick', line: 'l5', word: 'government'}]},
};

const V3Sheet: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const d = DOCS[shot.shot_id];
  const at = (line: string, word: string) => resolveAt({line, word}, film.timing);
  const t0 = Math.min(at(d.reveal[0], d.reveal[1]), shot.from);
  const w = d.side ? 600 : 920;
  const x = d.side ? 450 : 80;
  const y = d.side ? 400 : 360;
  const rowH = d.side ? 96 : 110;
  const fs = d.side ? 48 : 56;
  const h = 250 + rowH * d.rows.length;
  const creep = lerp(1, 1.025, EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur))));
  const sway = Math.sin(frame / 17) * 0.4;
  return (
    <>
      {d.side ? <World sc={scene} f={frame} cam={cam} angle={shot.angle} film={film} /> :
        <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H,
          background: 'radial-gradient(ellipse at 50% 40%, #8a6a4a 0%, #5e4530 55%, #3a2a1d 100%)'}} />}
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, zIndex: 40}}>
        {!d.side && [0, 1, 2, 3, 4, 5, 6, 7].map((i) => <rect key={i} x={0} y={140 + i * 230} width={W} height={3} fill="#2e2116" opacity={0.35} />)}
        <g transform={`translate(${x + w / 2} ${y + h / 2}) scale(${creep}) rotate(${sway}) translate(${-(x + w / 2)} ${-(y + h / 2)})`}>
          <rect x={x + 10} y={y + 14} width={w} height={h} rx={14} fill="#000" opacity={0.28} />
          <rect x={x} y={y} width={w} height={h} rx={14} fill="#f6f1e6" stroke="#cfc6b3" strokeWidth={3} />
          <rect x={x} y={y} width={w} height={14} rx={7} fill="#1f3f73" />
          <text x={x + 40} y={y + 74} fontFamily={MONO} fontSize={d.side ? 34 : 38} fill="#5a6573">{d.ref}</text>
          <text x={x + 40} y={y + 150} fontFamily={SERIF} fontWeight={700} fontSize={d.side ? 62 : 72} fill="#1d2733">{d.title}</text>
          <text x={x + 40} y={y + 208} fontFamily={SERIF} fontStyle="italic" fontSize={d.side ? 40 : 44} fill="#5a6573">{d.sub}</text>
          {d.rows.map((r, i) => {
            const ry = y + 240 + i * rowH;
            const show = EASE.decel(clamp01((frame - t0 - sec(0.12) * i) / sec(0.3)));
            const ms = d.marks.filter((m) => m.row === i);
            return (
              <g key={i} opacity={show} transform={`translate(${lerp(24, 0, show)} 0)`}>
                {ms.map((m, j) => {
                  const k = EASE.standard(clamp01((frame - at(m.line, m.word)) / sec(0.22)));
                  return m.kind === 'hi'
                    ? <rect key={j} x={x + 24} y={ry + 8} width={(w - 48) * k} height={rowH - 16} rx={8} fill="#f2c14e" opacity={0.85} />
                    : <path key={j} d={`M ${x + w - 92} ${ry + rowH / 2} l 18 20 l ${34 * k} ${-40 * k}`} stroke="#1f8a5b" strokeWidth={10} fill="none" strokeLinecap="round" opacity={k > 0 ? 1 : 0} />;
                })}
                <line x1={x + 24} y1={ry + rowH} x2={x + w - 24} y2={ry + rowH} stroke="#e1d9c8" strokeWidth={2} />
                <text x={x + 44} y={ry + rowH / 2 + fs * 0.36} fontFamily={SERIF} fontSize={fs} fill="#1d2733">{r}</text>
              </g>
            );
          })}
        </g>
      </svg>
    </>
  );
};
export default V3Sheet;
