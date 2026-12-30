import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, CHAIN, SPURS, SANS, Bulb, Wire, Tile, Planner, Room, TableTop, Label, House, Arm, armPts, wf, landK, fromK, outK, Tag} from './V1Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1a and s6: the long thin model grid on the planner's table. Frame 0 and the last frame match (the loop).
const V1Table: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const first = shot.shot_id === 's1a';
  let dark = 0, red = 0, lab = 0, look = 0, push = 0, stamp = 0, card = 0, tool = 0, toolDy = 0, toolDx = 0, sqk = 0, armR: [number, number] = [150, -60];
  if (first) {
    const bo = wf(film, 'l1', 'blackout');
    const rb = wf(film, 'l1', 'Railbelt');
    dark = landK(f, bo, 0.25);
    red = clamp01((f - bo) / sec(0.12)) * (1 - clamp01((f - bo - sec(0.5)) / sec(0.9)));
    lab = fromK(f, rb, 0.3);
    look = EASE.standard(clamp01((f - bo - sec(0.15)) / sec(0.4)));
    push = EASE.inOut(clamp01((f - shot.from) / shot.dur));
  } else {
    const er = wf(film, 'l6', 'early');
    const end = shot.from + shot.dur;
    // the card and its stamp leave before the music credit (last 1.45 s) so nothing sits under it
    const cardOut = end - sec(1.75);
    card = Math.min(fromK(f, shot.from, 0.35), outK(f, cardOut, 0.3));
    stamp = f >= er ? outK(f, cardOut, 0.3) : 0;
    // the authors' hand: already over the card holding the stamp when the shot opens (E1), presses on
    // "early", lifts and leaves up and to the right
    const dn = EASE.accel(clamp01((f - (er - sec(0.3))) / sec(0.3)));
    const upk = EASE.standard(clamp01((f - er - sec(0.15)) / sec(0.4)));
    const ex = EASE.accel(clamp01((f - er - sec(0.55)) / sec(0.5)));
    tool = ex >= 1 ? 0 : 1;
    toolDy = -250 * (f < er ? 1 - dn : upk);
    toolDx = 620 * ex;
    toolDy -= 300 * ex;
    sqk = f >= er ? 1 - clamp01((f - er) / sec(0.2)) : 0;
    const te = wf(film, 'l6', 'test');
    const lf = landK(f, te - sec(0.2), 0.35) * outK(f, te + sec(0.9), 0.6);
    armR = [150 + 18 * lf, -60 + 14 * lf];
    look = Math.min(EASE.standard(clamp01((f - er + sec(0.3)) / sec(0.3))), outK(f, end - sec(0.9), 0.4)) * 0.6;
  }
  const s = 1 + 0.05 * push;
  const darkSet = new Set([7, 8, 9, 10]);
  const sq = 1 + 0.06 * sqk;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>
        <g transform={`translate(540 700) scale(${1.3 * s}) translate(-540 -640)`}>
          <Room f={f} />
          <Planner x={250} y={660} s={1.15} f={f} look={look} armR={armR} armL={[-15, -25]} brow={dark * 4}
            held={<Tile x={0} y={0} s={1.1} f={f} />} />
          <TableTop y={600} />
          {SPURS.map(([i, x, y], k) => <Wire key={'s' + k} x1={CHAIN[i][0]} y1={CHAIN[i][1]} x2={x} y2={y} f={f} on={darkSet.has(i) ? 1 - dark : 1} w={6} />)}
          {CHAIN.slice(1).map((p, i) => <Wire key={'w' + i} x1={CHAIN[i][0]} y1={CHAIN[i][1]} x2={p[0]} y2={p[1]} f={f} on={darkSet.has(i + 1) ? 1 - dark : 1} />)}
          {SPURS.map(([i, x, y], k) => <House key={'sb' + k} x={x} y={y + 12} s={0.85} on={darkSet.has(i) ? 1 - dark : 1} />)}
          {CHAIN.map(([x, y], i) => <Bulb key={'b' + i} x={x} y={y} f={f} seed={i} on={darkSet.has(i) ? 1 - dark : 1} red={darkSet.has(i) ? red : 0} />)}
        </g>
        {first ? (
          <g>
            <Label x={150} y={950} text="MODEL GRID BASED" k={lab} fs={54} w={680} />
            <Label x={150} y={1030} text="ON THE RAILBELT" k={lab} fs={54} w={680} />
            <Label x={150} y={1110} text="1,102 BUSES" k={lab} fs={54} w={680} color="#f2b84b" />
          </g>
        ) : null}
        {card > 0 ? (
          <g opacity={card} transform={`translate(0 ${(1 - card) * 30}) rotate(-2 525 970)`}>
            <rect x={150} y={860} width={750} height={218} rx={10} fill={C.paper} stroke="#2a2016" strokeWidth={4} />
            {stamp > 0 ? (
              <g opacity={stamp} transform={`translate(560 913) scale(${sq}) translate(-560 -913)`}>
                <rect x={270} y={878} width={580} height={70} rx={8} fill="rgba(241,233,216,0.6)" stroke={C.red} strokeWidth={6} />
                <text x={560} y={934} textAnchor="middle" fontFamily={SANS} fontSize={60} fontWeight={900} fill={C.red} letterSpacing={2}>PRELIMINARY</text>
              </g>
            ) : null}
            <text x={190} y={1012} fontFamily={SANS} fontSize={46} fontWeight={800} fill={C.ink}>CONFERENCE PAPER</text>
            <text x={190} y={1060} fontFamily={SANS} fontSize={42} fontWeight={600} fill="#4a4f5c">POSTED DECEMBER 27TH</text>
          </g>
        ) : null}
        {!first ? <g transform="rotate(-2 525 970)">
            {tool > 0 ? (() => {
              const A = armPts(1180 + toolDx, 560 + toolDy * 0.5, 560 + toolDx, 752 + toolDy, 400, 400, 1);
              return (
                <g>
                  <g transform={`translate(${toolDx} ${toolDy})`}>
                    <rect x={290} y={872} width={540} height={36} rx={8} fill="#5a3a22" />
                    <rect x={270} y={904} width={580} height={46} rx={6} fill="#8e2a22" />
                    <rect x={538} y={780} width={44} height={96} rx={10} fill="#8d6140" />
                    <ellipse cx={560} cy={762} rx={62} ry={34} fill="#a8754c" />
                  </g>
                  <Arm sx={A.sx} sy={A.sy} ex={A.ex} ey={A.ey} hx={A.hx} hy={A.hy} w={58} sleeve="#4d5566" cuff="#f4f1ea" grip={1} />
                </g>
              );
            })() : null}
        </g> : null}
        <Tag />
      </svg>
    </div>
  );
};
export default V1Table;
