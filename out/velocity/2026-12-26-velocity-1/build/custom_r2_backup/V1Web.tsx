import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {WallView} from './V1Wall';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s6-a: the payoff. The same wall as frame 0, now linked by place, time and meaning, stamped as
// a research framework, then it settles back to frame 0's state so the film loops.
const V1Web: React.FC<Props> = ({film, shot, frame}) => <WallView film={film} f={frame} mode="web" from={shot.from} dur={shot.dur} />;
export default V1Web;
