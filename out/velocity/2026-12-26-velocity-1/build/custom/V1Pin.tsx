import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Card, Frame, WALL, CW, CH, DROP, TEAL} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// Wordless Pinterest art: the linked wall of field reports, no labels, no tag, no captions.
const V1Pin: React.FC<Props> = ({frame: f}) => {
  const links: [number, number][] = [[DROP, 0], [DROP, 2], [DROP, 7], [2, 5], [0, 6]];
  const ctr = (i: number) => [WALL[i].x + CW / 2, WALL[i].y + CH / 2];
  return (
    <Frame tag={false}>
      <Board f={f} />
      <g transform="translate(0, 260)">
        {WALL.map((c, i) => <Card key={i} x={c.x} y={c.y} w={CW} h={CH} p={c.p} f={f + i * 9} glow={i === DROP ? 0.9 : 0} />)}
        {links.map(([a, b], i) => {
          const [x1, y1] = ctr(a);
          const [x2, y2] = ctr(b);
          return <line key={i} x1={x1} y1={y1} x2={x2} y2={y2} stroke={TEAL} strokeWidth={8} strokeLinecap="round" opacity={0.9} />;
        })}
      </g>
    </Frame>
  );
};
export default V1Pin;
