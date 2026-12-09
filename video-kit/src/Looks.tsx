// Contact sheets for the kit's parts, rendered as stills to look at before a film uses them.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import castData from './cast.json';
import {Puppet} from './Puppet';
import {actorState, resolveSkeleton, actorGestures} from './rig';
import type {CastData} from './rig';
import type {ActorEvent, FilmData, GestureName} from './core';

const CAST = castData as unknown as CastData;
const EMPTY: FilmData = {plan: {} as never, kit: {scenes: {}}, timing: {lines: []}};

/** every cast member in a row, then one actor through the gesture library, each frozen at its peak + 8 */
export const RigLook: React.FC<{gestures?: GestureName[]; who?: string}> = ({gestures = ['point', 'holdup', 'shrug', 'react', 'present', 'talk', 'tap', 'walk'], who = 'reader'}) => {
  const f = useCurrentFrame();
  const ids = Object.keys(CAST.cast);
  const draw = (id: string, x: number, y: number, s: number, ev: (ActorEvent & {peak: number})[], frame: number, facing: 1 | -1 = 1, speaks = false) => {
    const c = CAST.cast[id];
    const sk = resolveSkeleton(CAST, c.skeleton);
    const spec = {id: id + x, cast: id, x, y, scale: s, facing, speaks};
    const gs = actorGestures(spec.id, ev.map((e) => ({...e, actor: spec.id})), x);
    const film = speaks ? {...EMPTY, visemes: {fps: 30, start_frame: 0, track: 'XBCDEFGHADCB'.repeat(20)}} : EMPTY;
    const st = actorState(spec, frame, {skeleton: sk, film, target: () => null, gestures: gs});
    return <Puppet key={id + x + y} st={st} sk={sk} look={c.look} uid={`p${Math.round(x)}_${Math.round(y)}`} />;
  };
  return (
    <AbsoluteFill style={{background: '#d9cdb5'}}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        {ids.map((id, i) => draw(id, 120 + i * 210, 640, 0.95, [], f + i * 17, i % 2 ? -1 : 1, i === 0))}
        {gestures.map((g, i) => {
          const col = i % 4, row = Math.floor(i / 4);
          const peak = 40;
          const ev = [{actor: '', gesture: g, at: {s: 0}, peak, to_x: g === 'walk' ? 260 * col + 200 : undefined}] as (ActorEvent & {peak: number})[];
          return draw(who, 150 + col * 260, 1180 + row * 640, 0.9, ev, peak + 8 + (g === 'walk' ? -14 : 0), 1, true);
        })}
      </svg>
    </AbsoluteFill>
  );
};
