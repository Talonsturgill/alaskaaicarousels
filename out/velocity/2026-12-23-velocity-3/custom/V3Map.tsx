import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import {World} from '../World';
import type {RScene} from '../World';
import {IllTag, inSet} from './V3Pod';

// 2026-12-23-velocity-3, s2b. The kit's map prop (coast draw on "first", one gazetteer pin on
// Anchorage on "Alaska") on a terminal display panel instead of the office wall, with the 56 px tag.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V3Map: React.FC<Props> = ({film, shot, frame, cam, scene}) => (
  <>
    <World sc={inSet(scene, 'v3panel')} f={frame} cam={cam} angle={shot.angle} film={film} />
    <IllTag />
  </>
);
export default V3Map;
