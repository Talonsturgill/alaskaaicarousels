import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, push, wf} from './V3Kit';
import {Forecaster, Room, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1b: six forecasters on California ground; their forecast cards fill on "learned",
//      1990 TO 2018 seats on "California", the bracket over the two neural nets on "data".
// s3a: the same six walk onto Alaska ground and land on "Alaska"; on "beat" the cards lift a little.
const XS = [180, 322, 464, 606, 748, 890];

const Slab: React.FC<{alaska: boolean; frame: number}> = ({alaska, frame}) => {
  const top = alaska ? C.ice : C.sand;
  const face = alaska ? C.iceDark : C.sandDark;
  return (
    <g>
      <path d="M60 1000 L1020 1000 L1080 1110 L0 1110 Z" fill={top} opacity={0.92} />
      <path d="M0 1110 L1080 1110 L1080 1250 L0 1250 Z" fill={face} />
      <path d="M0 1250 L1080 1250 L1080 1920 L0 1920 Z" fill="#0A131B" />
      {/* fine strata so the ground reads as ground, not a bar */}
      {[1030, 1060, 1088].map((yy, i) => (
        <line key={i} x1={40} y1={yy} x2={1040} y2={yy} stroke={face} strokeWidth={2} opacity={0.35} />
      ))}
      <text x={540} y={1212} textAnchor="middle" fontFamily={SANS} fontSize={76} fontWeight={800} fill={alaska ? '#CFE9F6' : '#F1D9AE'} letterSpacing={14}>
        {alaska ? 'ALASKA' : 'CALIFORNIA'}
      </text>
      {/* small quake rings breathing in the ground */}
      {[[230, 1050, 0], [520, 1075, 1.7], [820, 1040, 3.1]].map(([cx, cy, ph], i) => {
        const t = ((frame / 30 + ph) % 2.2) / 2.2;
        return <ellipse key={i} cx={cx} cy={cy} rx={20 + 70 * t} ry={(20 + 70 * t) * 0.22} fill="none" stroke={alaska ? '#F7FCFF' : '#FFF4DD'} strokeWidth={3} opacity={0.6 * (1 - t)} />;
      })}
    </g>
  );
};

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
      const fill = fromK(frame, lF + i, 0.9);
      const breathe = Math.sin(frame / 9 + i) * 2;
      people.push(<Forecaster key={i} id={`a${i}`} x={x} y={1010} s={1.35} nn={i >= 4} card={0.25 + 0.75 * k} cardFill={fill} head={-6 + 6 * k} bob={breathe} />);
    });
    const ck = fromK(frame, cF, 0.3);
    const dk = fromK(frame, dF, 0.35);
    over = (
      <>
        <g opacity={ck} transform={`translate(0 ${(1 - ck) * 18})`}>
          <Tag x={540} y={420} text="LEARNED 1990 TO 2018" size={56} anchor="middle" color={C.sand} />
        </g>
        <g opacity={dk}>
          <path d={`M${XS[4] - 70} 650 L${XS[4] - 70} 620 L${XS[5] + 70} 620 L${XS[5] + 70} 650`} fill="none" stroke={C.ice} strokeWidth={5} />
          <Tag x={(XS[4] + XS[5]) / 2 - 40} y={580} text="2 NEURAL NETS" size={52} anchor="middle" color={C.ice} />
        </g>
      </>
    );
  } else {
    const aF = wf(film, 'l3', 'Alaska');
    const bF = wf(film, 'l3', 'beat');
    const arrive = landK(frame, aF, 0.75, EASE.decel);
    const lift = landK(frame, bF, 0.3);
    const settleLift = 1 - 0.4 * fromK(frame, bF + 6, 0.5);
    XS.forEach((x, i) => {
      const xx = x * 0.92 + 40 - (1 - arrive) * 560;
      const walking = arrive < 1 ? frame / 2.2 + i : 0;
      people.push(<Forecaster key={i} id={`b${i}`} x={xx} y={1010} s={1.2} nn={i >= 4} card={0.2 + 0.45 * lift * settleLift} cardFill={1} walk={walking} bob={Math.sin(frame / 9 + i) * 2} />);
    });
    const ring = fromK(frame, aF, 0.7);
    over = (
      <>
        <ellipse cx={520} cy={1012} rx={80 + 520 * ring} ry={(80 + 520 * ring) * 0.12} fill="none" stroke="#F7FCFF" strokeWidth={5} opacity={clamp01(1 - ring) * (frame >= aF - sec(0.05) ? 0.9 : 0)} />
      </>
    );
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id={shot.shot_id} warm={!alaska} />
        <g transform={push(frame, shot.from, shot.dur, alaska ? 0.03 : 0.045, 540, 900)}>
          <Slab alaska={alaska} frame={frame} />
          {people}
        </g>
        {over}
      </svg>
    </div>
  );
};
export default V3Ground;
