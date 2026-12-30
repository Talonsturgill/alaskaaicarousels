import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, fromK, landK, push, wf} from './V3Kit';
import {Ground, Holder, Illo, PlaceName, Room, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1b: six forecasters, big, on California ground under the gold hills. On "learned" they raise their forecast
//      cards and the bars fill; LEARNED 1990 TO 2018 seats on "California"; the bracket over the two neural nets on "data".
// s3a: the same six, mid-stride in frame from the cut, stop on Alaska ground on "Alaska" (a ring rolls out under
//      their feet); FROZEN, 1990 TO 2018 seats on "all"; on "beat" the cards jump up; at the end they raise them high.
export const XS = [190, 318, 446, 574, 702, 830];
const FY = 1000, S = 1.6;

const V3Ground: React.FC<Props> = ({film, shot, frame}) => {
  const alaska = shot.shot_id === 's3a';
  const people: React.ReactNode[] = [];
  let over: React.ReactNode = null;
  if (!alaska) {
    const lF = wf(film, 'l1', 'learned');
    const cF = wf(film, 'l1', 'California');
    const dF = wf(film, 'l1', 'data');
    XS.forEach((x, i) => {
      const k = landK(frame, lF + i, 0.35, EASE.standard);
      const fill = fromK(frame, lF + i, 1.0);
      people.push(<Holder key={i} id={`a${i}`} x={x} y={FY} s={S} nn={i >= 4} up={0.25 + 0.75 * k} fill={fill} head={-5 + 5 * k} bob={Math.sin(frame / 9 + i) * 2} />);
    });
    const ck = fromK(frame, cF, 0.3);
    const dk = fromK(frame, dF, 0.35);
    over = (
      <>
        <g opacity={ck} transform={`translate(0 ${(1 - ck) * 16})`}>
          <Tag x={510} y={390} text="LEARNED 1990 TO 2018" size={56} anchor="middle" color={C.sand} />
        </g>
        <g opacity={dk}>
          <path d={`M${XS[4] - 50} 560 L${XS[4] - 50} 536 L${XS[5] + 50} 536 L${XS[5] + 50} 560`} fill="none" stroke={C.ice} strokeWidth={6} />
          <Tag x={XS[4] + 64} y={500} text="2 NEURAL NETS" size={52} anchor="middle" color={C.ice} />
        </g>
      </>
    );
  } else {
    const aF = wf(film, 'l3', 'Alaska');
    const allF = wf(film, 'l3', 'all');
    const bF = wf(film, 'l3', 'beat');
    const arrive = landK(frame, aF, 0.33, EASE.decel);
    const jump = landK(frame, bF, 0.25) * (1 - 0.6 * fromK(frame, bF + 4, 0.4));
    const endF = shot.from + shot.dur;
    const raise = clamp01((frame - (endF - sec(0.4))) / sec(0.4));
    XS.forEach((x, i) => {
      const xx = x - (1 - arrive) * 120;
      const walking = arrive < 1 ? frame / 2.0 + i * 0.7 : 0;
      const up = 0.5 + 0.3 * jump + 0.5 * EASE.inOut(raise);
      people.push(<Holder key={i} id={`b${i}`} x={xx} y={FY} s={S} nn={i >= 4} up={Math.min(1, up)} fill={1} walk={walking} bob={Math.sin(frame / 9 + i) * 2} />);
    });
    const ring = fromK(frame, aF, 0.7);
    const al = fromK(frame, allF, 0.3);
    over = (
      <>
        <ellipse cx={510} cy={FY + 6} rx={80 + 560 * ring} ry={(80 + 560 * ring) * 0.12} fill="none" stroke="#F7FCFF" strokeWidth={5} opacity={clamp01(1 - ring) * (frame >= aF - 1 ? 0.9 : 0)} />
        <g opacity={al} transform={`translate(0 ${(1 - al) * 16})`}>
          <Tag x={510} y={390} text="FROZEN, 1990 TO 2018" size={56} anchor="middle" color={C.ice} />
        </g>
      </>
    );
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id={shot.shot_id} warm={!alaska} />
        <g transform={push(frame, shot.from, shot.dur, alaska ? 0.025 : 0.035, 510, 1000)}>
          <Ground ak={alaska} frame={frame} id={shot.shot_id} label={false} />
          {people}
        </g>
        <PlaceName ak={alaska} />
        {over}
        <Illo />
      </svg>
    </div>
  );
};
export default V3Ground;
