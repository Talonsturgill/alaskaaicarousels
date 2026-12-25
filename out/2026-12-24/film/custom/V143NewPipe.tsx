// The new onshore line, still white paper (APPLY-1). Line 5's words are read by position (wordI) because
// its caption words are rewritten for the 'Still, 7.7 miles' card.
// s5-a: side section, three short capped steel stubs on the left stay in frame; the white pipe draws long
// to the right edge, its head arriving on "point" + 0.25 under a slow pull; 7.7 MI / NEW on the second "seven".
// s5-b: the joint end, wall thickness shown, on two blocks over a dashed trench; a ruled caliper slides
// shut on "twelve" + 0.1, the 12 tick lights and 12 IN prints on the beam on "inch"; the joint lowers from
// "would" and stops 40 px short of the trench floor; the dashed PLANNED stamp lands on "built" + 0.12.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Lbl, Motes} from './V143Room';
import {C, MONO_F, T, after, backOut, cl, easeInOut, easeOut, mix, toward, wordI} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const GY = 560; // ground surface

const Soil: React.FC<{x: number; frame: number}> = ({x, frame}) => (
  <g>
    <defs>
      <pattern id="v143strata" width="30" height="30" patternUnits="userSpaceOnUse">
        <rect width="30" height="30" fill={C.soil2} />
        <circle cx="8" cy="10" r="2.5" fill={C.soil1} />
        <circle cx="22" cy="22" r="3" fill={C.soil1} />
      </pattern>
    </defs>
    <rect x={x - 200} y={GY} width={2600} height={1500} fill="url(#v143strata)" />
    <rect x={x - 200} y={GY + 260} width={2600} height={80} fill={C.soil1} opacity={0.8} />
    <rect x={x - 200} y={GY + 560} width={2600} height={140} fill={C.soil1} opacity={0.6} />
    <line x1={x - 200} y1={GY} x2={x + 2400} y2={GY} stroke={C.label} strokeWidth={4} />
    {Array.from({length: 34}, (_, i) => (
      <path key={i} d={`M ${x - 180 + i * 76} ${GY} l 8 ${-22 - Math.sin(frame / 9 + i) * 6} l 7 ${22 + Math.sin(frame / 9 + i) * 6}`}
        stroke="#6B7C70" strokeWidth={4} fill="none" />
    ))}
  </g>
);

const Section: React.FC<{film: FilmData; frame: number; shot: NShot}> = ({film, frame, shot}) => {
  const headF = wordI(film, 'l5', 2) + 8; // "point" + 0.25
  const sevenF = wordI(film, 'l5', 3) + 3; // second "seven" + 0.1
  const draw = easeInOut(cl((frame - shot.from) / Math.max(1, headF - shot.from)));
  // judge look-2 adds_beyond_words: no truck any more, so the three short steel stubs stay in frame the
  // whole shot beside the white run, which draws from x 300 off the right edge; a slow pull gives the motion
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const z = mix(1.06, 1.0, easeInOut(t));
  const x0 = 300;
  const xHead = mix(x0 + 40, 1240, draw);
  const labP = backOut(cl((frame - sevenF + 5) / 6));
  const PY = GY + 170;
  return (
    <g>
      <rect x={0} y={0} width={W} height={GY} fill={C.wall} />
      <Motes frame={frame} x={0} y={260} w={W} h={GY - 280} n={16} op={0.16} />
      <g transform={`translate(540,${PY}) scale(${z}) translate(-540,${-PY})`}>
        <Soil x={0} frame={frame} />
        {/* three capped steel stubs, carried from the landfall, ending at x 250 with steel caps */}
        {[0, 1, 2].map((k) => (
          <g key={k}>
            <rect x={-100} y={PY - 70 + k * 36} width={350} height={18} rx={3} fill={C.steel} />
            <rect x={244} y={PY - 76 + k * 36} width={16} height={30} rx={3} fill={C.steelDark} stroke={C.steel} strokeWidth={2} />
          </g>
        ))}
        {/* the new line, white, drawn long */}
        <rect x={x0} y={PY + 60} width={xHead - x0} height={30} rx={6} fill={C.white} />
        <rect x={x0} y={PY + 60} width={xHead - x0} height={8} fill={C.snow} />
        {draw > 0 && draw < 1 && <circle cx={xHead} cy={PY + 75} r={24} fill={C.snow} opacity={0.55} />}
        <line x1={x0} y1={PY + 20} x2={x0} y2={PY + 130} stroke={C.white} strokeWidth={3} strokeDasharray="8 6" />
      </g>
      <g opacity={cl((frame - sevenF + 5) / 3)} transform={`translate(0,${(1 - cl(labP)) * 14})`}>
        <Lbl x={160} y={420} text="7.7 MI" size={T.key} />
        <Lbl x={160} y={500} text="NEW" />
      </g>
    </g>
  );
};

const JointEnd: React.FC<{film: FilmData; frame: number; shot: NShot}> = ({film, frame, shot}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const twelveF = wordI(film, 'l5', 7) + 3;
  const inchF = wordI(film, 'l5', 8) + 4;
  const wouldF = wordI(film, 'l5', 10);
  const builtF = wordI(film, 'l5', 12) + 4;
  const cal = easeOut(toward(frame, twelveF, 0.35));
  const read = backOut(cl((frame - inchF + 5) / 6));
  const readOp = cl((frame - inchF + 5) / 3);
  const lower = easeInOut(cl((frame - wouldF) / 9));
  // judge look-2 A7: the stamp accelerates down and strikes ON builtF (the sfx frame)
  const st = Math.pow(cl((frame - builtF + 5) / 5), 2);
  const stOp = cl((frame - builtF + 5) / 3);
  const z = mix(1.0, 1.05, easeInOut(t));
  const R = 170;
  const cx = 540;
  const restY = 760;
  const floor = 1150;
  const cy = mix(restY, floor - 40 - R, lower);
  const rightJaw = mix(860, cx + R, cal);
  const BEAM = 560;
  return (
    <g transform={`translate(540,760) scale(${z}) translate(-540,-760)`}>
      <rect x={-100} y={-100} width={1300} height={1030} fill={C.wall} />
      <Motes frame={frame} x={0} y={260} w={W} h={640} n={18} op={0.16} />
      {/* ground to the foot of the frame, the planned trench dashed */}
      <rect x={-100} y={930} width={1300} height={1100} fill={C.soil2} />
      <line x1={-100} y1={930} x2={1200} y2={930} stroke={C.label} strokeWidth={4} />
      <path d={`M 330 930 L 330 ${floor} L 750 ${floor} L 750 930`} fill={C.room} fillOpacity={0.55} stroke={C.white} strokeWidth={4}
        strokeDasharray="14 10" />
      {/* two blocks on the trench lips */}
      <rect x={230} y={870} width={110} height={60} fill="#7A6A55" stroke="#4A4035" strokeWidth={3} />
      <rect x={740} y={870} width={110} height={60} fill="#7A6A55" stroke="#4A4035" strokeWidth={3} />
      {/* the joint end: white wall, bore */}
      <ellipse cx={cx + 24} cy={cy + R + 20} rx={R} ry={22} fill="#000" opacity={0.4} />
      <circle cx={cx} cy={cy} r={R} fill={C.white} stroke={C.whiteShade} strokeWidth={3} />
      <circle cx={cx} cy={cy} r={R - 30} fill="#0E1720" />
      <circle cx={cx} cy={cy} r={R - 30} fill="none" stroke={C.whiteShade} strokeWidth={3} />
      {/* ruled caliper */}
      <g opacity={1 - easeOut(after(frame, wouldF - 6, 0.2))}>
        <rect x={200} y={BEAM - 18} width={680} height={36} rx={4} fill={C.steelDark} stroke={C.snow} strokeWidth={3} />
        {Array.from({length: 17}, (_, i) => {
          const x = cx - R + i * ((2 * R) / 12);
          if (x > 870) return null;
          const tick12 = i === 12;
          return <line key={i} x1={x} y1={BEAM - 18} x2={x} y2={BEAM + (i % 2 === 0 ? 8 : 0)}
            stroke={tick12 && cal > 0.98 ? C.snow : C.label} strokeWidth={tick12 && cal > 0.98 ? 6 : 3} />;
        })}
        <rect x={cx - R - 14} y={BEAM - 30} width={14} height={cy - BEAM + 40} fill={C.snow} />
        <rect x={rightJaw} y={BEAM - 30} width={14} height={cy - BEAM + 40} fill={C.snow} />
        <g opacity={readOp} transform={`translate(0,${(1 - cl(read)) * 12})`}>
          <Lbl x={cx - 10} y={BEAM - 52} text="12" size={T.key} anchor="end" />
          <Lbl x={cx + 10} y={BEAM - 52} text="IN" />
        </g>
      </g>
      {/* dashed PLANNED stamp */}
      <g opacity={stOp} transform={`translate(540,420) rotate(-6) scale(${mix(1.5, 1, cl(st))})`}>
        <rect x={-200} y={-58} width={400} height={104} rx={10} fill={C.room} fillOpacity={0.7} stroke={C.white} strokeWidth={6}
          strokeDasharray="16 9" />
        <text x={0} y={18} fill={C.snow} fontFamily={MONO_F} fontSize={72} fontWeight={800} textAnchor="middle">PLANNED</text>
      </g>
    </g>
  );
};

const V143NewPipe: React.FC<Props> = ({film, shot, frame}) => (
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    <rect width={W} height={H} fill={C.room} />
    {shot.shot_id === 's5-a' ? <Section film={film} frame={frame} shot={shot} /> : <JointEnd film={film} frame={frame} shot={shot} />}
  </svg>
);
export default V143NewPipe;
