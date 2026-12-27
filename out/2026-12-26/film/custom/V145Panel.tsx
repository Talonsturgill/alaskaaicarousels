import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, Honesty, MONOF, Panel, PANEL, Room, Tag, at, panelState, rise, stamp, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// The annunciator: s1a (front, the 27 gold), s2a (low and close, the oxide half), s6b (front, the payoff plate).
const V145Panel: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const id = String(shot.shot_id);
  const f = frame;
  const end = String(shot.shot_id).startsWith('s6') ? shot.from + shot.dur : 1e9;
  const st = panelState(film, f, end);
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  let cam = '';
  let header: React.ReactNode = null;
  let plate: React.ReactNode = null;
  let tag: React.ReactNode = null;

  if (id.startsWith('s1')) {
    const s = 1.0 + 0.035 * EASE.inOut(k);
    cam = `translate(540 700) scale(${s}) translate(-540 -700)`;
    const t27 = at(film, 'l1', 'active');
    const a = rise(f, t27, 0.3);
    header = (
      <g opacity={a} transform={`translate(${-20 * (1 - a)} 0)`}>
        <text x={160} y={265} fontFamily={DISP} fontWeight={650} fontSize={130} fill={C.gold} letterSpacing={-3}>27%</text>
      </g>
    );
    plate = <text x={540} y={PANEL.y + PANEL.h - 48} textAnchor="middle" fontFamily={MONOF} fontSize={26} letterSpacing={3} fill={C.grey}>ACTIVE DRILLING RIGS</text>;
    tag = <Tag x={862} y={PANEL.y + 110} rot={8 * Math.sin(f / 14)} w={170} wireLen={70} />;
  } else if (id.startsWith('s2')) {
    // low angle, closer, rotated: the bottom half fills the frame
    const s = 1.5 + 0.08 * EASE.inOut(k);
    const rot = -4 + 2 * k;
    cam = `translate(540 760) rotate(${rot}) scale(${s}) translate(-540 -780)`;
    const t50 = at(film, 'l2', 'percent');
    const a = rise(f, t50, 0.3);
    header = (
      <g opacity={a}>
        <rect x={110} y={120} width={430} height={170} rx={14} fill="#0A141E" opacity={0.85} />
        <text x={140} y={250} fontFamily={DISP} fontWeight={650} fontSize={130} fill={C.oxide} letterSpacing={-3}>50%</text>
      </g>
    );
  } else {
    // payoff: front, the plate stamps the docket, then the date
    const s = 1.03 - 0.03 * EASE.inOut(clamp01((f - shot.from) / sec(1.0)));
    cam = `translate(540 700) scale(${s}) translate(-540 -700)`;
    const tD = at(film, 'l6', 'Administration');
    const tF = at(film, 'l6', 'February');
    const d = stamp(f, tD);
    const dt = stamp(f, tF);
    const fade = 1 - clamp01((f - (end - sec(0.45))) / sec(0.4));
    plate = (
      <g opacity={d.o * fade} transform={`translate(540 ${PANEL.y + PANEL.h - 50}) scale(${d.s}) translate(-540 ${-(PANEL.y + PANEL.h - 50)})`}>
        <text x={540} y={PANEL.y + PANEL.h - 46} textAnchor="middle" fontFamily={MONOF} fontSize={34} letterSpacing={4} fill={C.snow}>PUBLIC COMMENT PERIOD</text>
      </g>
    );
    header = (
      <g opacity={dt.o * fade} transform={`translate(160 200) scale(${dt.s}) translate(-160 -200)`}>
        <text x={160} y={175} fontFamily={BODY} fontWeight={700} fontSize={40} letterSpacing={4} fill={C.grey}>COMMENTS DUE</text>
        <text x={160} y={262} fontFamily={DISP} fontWeight={650} fontSize={60} letterSpacing={-1} fill={C.snow}>February 22nd, 2027</text>
      </g>
    );
    tag = <Tag x={862} y={PANEL.y + 110} rot={8 * Math.sin(f / 14)} w={170} wireLen={70} />;
  }

  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room />
      <g transform={cam}>
        <Panel state={st} plate={plate} f={f} />
        {tag}
      </g>
      {header}
      {id.startsWith('s1') ? (
        <g>
          <g transform="translate(520 0)"><Honesty y={128} /></g>
          <text x={940} y={236} textAnchor="end" fontFamily={BODY} fontWeight={650} fontSize={30} letterSpacing={2} fill={C.grey}>EACH WINDOW IS</text>
          <text x={940} y={276} textAnchor="end" fontFamily={BODY} fontWeight={650} fontSize={30} letterSpacing={2} fill={C.grey}>ONE PERCENT OF RIGS</text>
        </g>
      ) : null}
      {id.startsWith('s6') ? <g transform="translate(520 0)"><Honesty y={128} /></g> : null}
    </svg>
  );
};
export default V145Panel;
