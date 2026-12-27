import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, Honesty, MONOF, Panel, PANEL, Press, Room, at, panelState, pressTravel, rise, stamp, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

/** The hook header: 27% and OFFSHORE DRILLING RIGS, already on screen at frame 0, drifting into place. */
const HookHeader: React.FC<{f: number; o: number; drift: number}> = ({o, drift}) => (
  <g opacity={o}>
    <g transform={`translate(${14 * drift} 0)`}>
      <text x={120} y={418} fontFamily={DISP} fontWeight={650} fontSize={150} fill={C.gold} letterSpacing={-3}>27%</text>
    </g>
    <text x={122} y={456} fontFamily={BODY} fontWeight={800} fontSize={36} letterSpacing={3} fill={C.snow}>OFFSHORE DRILLING RIGS</text>
    <g transform="translate(480 0)"><Honesty y={250} /></g>
  </g>
);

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
    cam = `translate(540 830) scale(${s}) translate(-540 -830)`;
    const drift = 1 - EASE.decel(clamp01(f / sec(1.0)));
    over = <HookHeader f={f} o={1} drift={drift} />;
  } else if (id.startsWith('s2')) {
    // low and skewed: the oxide rows light straight after the gold, two shares of the same hundred
    const sk = -5 + 3 * EASE.inOut(k);
    cam = `translate(540 850) skewY(${sk}) scale(0.92 0.95) translate(-540 -830)`;
    glow = C.oxide;
    const t50 = at(film, 'l2', 'percent');
    const a = rise(f, t50, 0.3);
    over = (
      <g>
        <text x={120} y={346} fontFamily={DISP} fontWeight={650} fontSize={104} fill={C.gold} letterSpacing={-2}>27%</text>
        <text x={124} y={394} fontFamily={BODY} fontWeight={800} fontSize={38} letterSpacing={2} fill={C.gold}>AUDITED IN</text>
        <text x={124} y={438} fontFamily={BODY} fontWeight={800} fontSize={38} letterSpacing={2} fill={C.gold}>THREE YEARS</text>
        <g opacity={a} transform={`translate(0 ${14 * (1 - a)})`}>
          <text x={570} y={346} fontFamily={DISP} fontWeight={650} fontSize={104} fill={C.oxide} letterSpacing={-2}>50%</text>
          <text x={574} y={394} fontFamily={BODY} fontWeight={800} fontSize={38} letterSpacing={2} fill={C.oxide}>NEVER</text>
          <text x={574} y={438} fontFamily={BODY} fontWeight={800} fontSize={38} letterSpacing={2} fill={C.oxide}>AUDITED</text>
        </g>
      </g>
    );
  } else {
    // payoff: the panel holds 27 gold and 50 oxide; a press stamps the date on its own comment plate on "February"
    cam = '';
    const tF = at(film, 'l6', 'February');
    const dt = stamp(f, tF);
    const out = 1 - EASE.inOut(clamp01((f - reset) / sec(0.45)));
    const back = EASE.inOut(clamp01((f - (resetEnd - sec(0.4))) / sec(0.4)));
    const p = pressTravel(f, shot.from + sec(0.25), tF, 0.3);
    const face = -60 + (440 - -60) * p;
    press = f < tF + sec(0.8) ? <Press x={540} face={face} w={640} color="#0E171F" /> : null;
    over = (
      <g>
        <g opacity={out}>
          <rect x={120} y={250} width={780} height={206} rx={14} fill="#0A141E" stroke="#56636E" strokeWidth={3} />
          <text x={150} y={294} fontFamily={MONOF} fontSize={26} letterSpacing={3} fill={C.grey}>PUBLIC COMMENT PERIOD</text>
          <g opacity={dt.o}>
            <text x={150} y={342} fontFamily={BODY} fontWeight={800} fontSize={30} letterSpacing={3} fill={C.snow}>COMMENTS DUE</text>
            <text x={150} y={424} fontFamily={DISP} fontWeight={650} fontSize={56} textLength={712} lengthAdjust="spacingAndGlyphs" fill={C.gold}>February 22nd, 2027</text>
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
