import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, Honesty, MONOF, Panel, PANEL, Press, Room, at, panelState, pressTravel, rise, stamp, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

/** The hook header, true with the sound off: 27% of active offshore rigs had a SEMS audit in three years (C20). Still from frame 0. */
const HookHeader: React.FC<{f: number; o: number; drift: number}> = ({o}) => (
  <g opacity={o}>
    <text x={120} y={352} fontFamily={DISP} fontWeight={650} fontSize={112} fill={C.gold} letterSpacing={-3}>27%</text>
    <text x={122} y={420} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} fill={C.snow}>OF ACTIVE OFFSHORE</text>
    <text x={122} y={476} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} fill={C.snow}>RIGS HAD A SEMS AUDIT</text>
    <text x={122} y={532} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} fill={C.snow}>IN THREE YEARS</text>
    <Honesty x={470} y={262} />
  </g>
);
// raised and scaled so the tenth row clears the caption card (y 1130): windows end at y 1114
const PT = 'translate(540 564) scale(0.88) translate(-540 -470)';

// The annunciator: s1a (front, the 27 gold flare on the hook), s2a (low and skewed, the oxide half lights
// straight after the gold), s6b (front, the comment plate stamps its date, then the loop back to frame 0).
const V145Panel: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const id = String(shot.shot_id);
  const f = frame;
  const end = shot.from + shot.dur - 1;
  const isPay = id.startsWith('s6');
  const tLast = at(film, 'l6', 'seven');
  const reset = isPay ? tLast + sec(0.62) : 1e9;
  const resetEnd = isPay ? end - sec(0.12) : 1e9;
  const st = panelState(film, f, reset, resetEnd);
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  let cam = '';
  let over: React.ReactNode = null;
  let glow = C.gold;
  let press: React.ReactNode = null;

  if (id.startsWith('s1')) {
    // a slow push toward the windows, motivated by the light wave crossing them
    const s = 1.0 + 0.035 * EASE.inOut(k);
    cam = `translate(540 1000) scale(${s}) translate(-540 -1000) ${PT}`;
    over = <HookHeader f={f} o={1} drift={0} />;
  } else if (id.startsWith('s2')) {
    // low and skewed: the oxide rows light straight after the gold, two shares of the same hundred
    const sk = -5 + 3 * EASE.inOut(k);
    cam = `translate(540 870) skewY(${sk}) scale(0.92 0.95) translate(-540 -830)`;
    glow = C.oxide;
    const t50 = at(film, 'l2', 'percent');
    const a = rise(f, t50, 0.3);
    over = (
      <g>
        <text x={120} y={346} fontFamily={DISP} fontWeight={650} fontSize={104} fill={C.gold} letterSpacing={-2}>27%</text>
        <text x={124} y={404} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} fill={C.gold}>AUDITED IN</text>
        <text x={124} y={458} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} fill={C.gold}>THREE YEARS</text>
        <g opacity={a} transform={`translate(0 ${14 * (1 - a)})`}>
          <text x={570} y={346} fontFamily={DISP} fontWeight={650} fontSize={104} fill={C.oxide} letterSpacing={-2}>50%</text>
          <text x={574} y={404} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} fill={C.oxide}>NEVER</text>
          <text x={574} y={458} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={1} fill={C.oxide}>AUDITED</text>
        </g>
      </g>
    );
  } else {
    // payoff: the panel holds 27 gold and 50 oxide; a press stamps the date on its own comment plate on "February"
    cam = PT;
    const tF = at(film, 'l6', 'February');
    const dt = stamp(f, tF);
    const out = 1 - EASE.inOut(clamp01((f - reset) / sec(0.45)));
    const back = EASE.inOut(clamp01((f - (resetEnd - sec(0.4))) / sec(0.4)));
    const p = pressTravel(f, shot.from + sec(0.25), tF, 0.3);
    const face = -60 + (520 - -60) * p;
    press = f < tF + sec(0.8) ? <Press x={540} face={face} w={640} color="#0E171F" /> : null;
    over = (
      <g>
        <g opacity={out}>
          <rect x={120} y={250} width={780} height={300} rx={14} fill="#0A141E" stroke="#56636E" strokeWidth={3} />
          <text x={150} y={318} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={2} textLength={700} lengthAdjust="spacingAndGlyphs" fill="#C9D1D6">PUBLIC COMMENT PERIOD</text>
          <g opacity={dt.o}>
            <text x={150} y={392} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={2} fill={C.snow}>COMMENTS DUE</text>
            <text x={150} y={500} fontFamily={DISP} fontWeight={650} fontSize={72} textLength={712} lengthAdjust="spacingAndGlyphs" fill={C.gold}>February 22nd, 2027</text>
          </g>
        </g>
        <HookHeader f={f} o={back} drift={1} />
      </g>
    );
  }

  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room floor="console" f={f} glow={glow} />
      {id.startsWith('s2') ? <ellipse cx={540} cy={1000} rx={520} ry={360} fill={C.oxide} opacity={0.12 * st[76].o} filter="url(#v145soft)" /> : null}
      <g transform={cam}>
        <Panel state={st} f={f} />
      </g>
      {over}
      {press}
    </svg>
  );
};
export default V145Panel;
