import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World, screenOf} from '../World';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';
import {CounterLight, IllTag, inSet} from './V3Pod';

// 2026-12-23-velocity-3. Readable documents (every row at least 48 px, every letter inside x 120 to 900).
// s1c CLEAR's own page on the same dark counter as the member card, s3b the member's two steps at the
// South Terminal checkpoint on that counter, s2a the airport's launch release held up in the terminal
// beside the official, s5a CLEAR's rate card in the terminal beside the traveler. The side documents
// hang on a point in world space (the kit's hidden chip the actor presents or points at), so the hand
// lands on the row it names. No card prints the words the voice is saying over it.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
type Mark = {row: number; kind: 'hi' | 'tick' | 'dim'; line: string; word: string};
type Doc = {side: boolean; ref: string; title: string; sub: string; rows: string[]; reveal: [string, string]; marks: Mark[];
            anchor?: [number, number]; anchorRow?: number};

const DOCS: Record<string, Doc> = {
  s1c: {side: false, ref: "CLEAR'S OWN PAGE", title: 'CLEAR+', sub: 'National list price',
        rows: ['$219 annually', 'Over 150 lanes', '65 airports'], reveal: ['l1', 'travelers'],
        marks: [{row: 0, kind: 'hi', line: 'l1', word: 'listed'}]},
  s3b: {side: false, ref: 'SOUTH TERMINAL CHECKPOINT', title: 'Two steps', sub: 'In this order',
        rows: ['Identity: CLEAR+ lane', 'Bags: screening belt'], reveal: ['l3', 'south'],
        marks: [{row: 0, kind: 'tick', line: 'l3', word: 'lanes'}, {row: 1, kind: 'hi', line: 'l3', word: 'tsa'}]},
  s2a: {side: true, ref: 'AIRPORT RELEASE', title: 'Launch of CLEAR', sub: 'Ted Stevens Anchorage',
        rows: ['South Terminal', 'CLEAR+ lanes'], reveal: ['l2', 'airport'], marks: [],
        anchor: [373, -380], anchorRow: -1},
  s5a: {side: true, ref: 'CLEAR+ RATES', title: 'Per year', sub: "CLEAR's own terms",
        rows: ['List: $219', 'Military: lower', 'Government: lower'], reveal: ['l5', 'still'],
        marks: [{row: 1, kind: 'hi', line: 'l5', word: 'military'}, {row: 2, kind: 'hi', line: 'l5', word: 'government'}],
        anchor: [391, -380], anchorRow: 1},
};

const V3Sheet: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const d = DOCS[shot.shot_id];
  const at = (line: string, word: string) => resolveAt({line, word}, film.timing);
  const t0 = Math.min(at(d.reveal[0], d.reveal[1]), shot.from);
  const w = d.side ? 480 : 780;
  const rowH = d.side ? 84 : 116;
  const fs = d.side ? 48 : 60;
  const head = d.side ? 214 : 250;
  const h = head + 10 + rowH * d.rows.length;
  let x = 120;
  let y = 400;
  if (d.side && d.anchor) {
    const [ax, ay] = screenOf(d.anchor, 1, cam, shot.angle);
    const ry = d.anchorRow !== undefined && d.anchorRow >= 0 ? head + d.anchorRow * rowH + rowH / 2 : h / 2;
    x = ax - 24;
    y = ay - ry;
  }
  const creep = d.side ? 1 : lerp(1, 1.025, EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur))));
  const sway = d.side ? 0 : Math.sin(frame / 17) * 0.4;
  const pop = d.side ? EASE.decel(clamp01((frame - t0 + sec(0.2)) / sec(0.3))) : 1;
  return (
    <>
      {d.side ? <World sc={inSet(scene, 'v3airport')} f={frame} cam={cam} angle={shot.angle} film={film} /> :
        <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H,
          background: 'radial-gradient(ellipse at 45% 38%, #364152 0%, #20272f 48%, #11151a 100%)'}} />}
      {!d.side && <CounterLight frame={frame} />}
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, zIndex: 40}}>
        {!d.side && <ellipse cx={540} cy={y + h + 60} rx={460} ry={40} fill="#000" opacity={0.3} />}
        <g opacity={pop} transform={`translate(${x + w / 2} ${y + h / 2}) scale(${creep}) rotate(${sway}) translate(${-(x + w / 2)} ${-(y + h / 2)})`}>
          <rect x={x + 10} y={y + 14} width={w} height={h} rx={14} fill="#000" opacity={0.28} />
          <rect x={x} y={y} width={w} height={h} rx={14} fill="#f6f1e6" stroke="#cfc6b3" strokeWidth={3} />
          <rect x={x} y={y} width={w} height={14} rx={7} fill="#1f3f73" />
          <text x={x + 32} y={y + 70} fontFamily={MONO} fontSize={d.side ? 34 : 36} fill="#5a6573">{d.ref}</text>
          <text x={x + 32} y={y + (d.side ? 138 : 150)} fontFamily={SERIF} fontWeight={700} fontSize={d.side ? 52 : 72} fill="#1d2733">{d.title}</text>
          <text x={x + 32} y={y + (d.side ? 192 : 210)} fontFamily={SERIF} fontStyle="italic" fontSize={d.side ? 38 : 42} fill="#5a6573">{d.sub}</text>
          {d.rows.map((r, i) => {
            const ry = y + head + i * rowH;
            const show = EASE.decel(clamp01((frame - t0 - sec(0.12) * i) / sec(0.3)));
            const ms = d.marks.filter((m) => m.row === i);
            return (
              <g key={i} opacity={show} transform={`translate(${lerp(24, 0, show)} 0)`}>
                {ms.map((m, j) => {
                  const k = EASE.standard(clamp01((frame - at(m.line, m.word)) / sec(0.22)));
                  return m.kind === 'hi'
                    ? <rect key={j} x={x + 16} y={ry + 6} width={(w - 32) * k} height={rowH - 12} rx={8} fill="#f2c14e" opacity={0.85} />
                    : <path key={j} d={`M ${x + w - 76} ${ry + rowH / 2} l 16 18 l ${30 * k} ${-36 * k}`} stroke="#1f8a5b" strokeWidth={9} fill="none" strokeLinecap="round" opacity={k > 0 ? 1 : 0} />;
                })}
                <line x1={x + 16} y1={ry + rowH} x2={x + w - 16} y2={ry + rowH} stroke="#e1d9c8" strokeWidth={2} />
                <text x={x + 32} y={ry + rowH / 2 + fs * 0.36} fontFamily={SERIF} fontSize={fs} fill="#1d2733">{r}</text>
              </g>
            );
          })}
        </g>
      </svg>
      <IllTag />
    </>
  );
};
export default V3Sheet;
