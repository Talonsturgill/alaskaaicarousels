// The kit's compositions. Registered from src/kit-index.ts, so the engine's own Root is untouched.
import React from 'react';
import {Composition} from 'remotion';
import {RigLook} from './Looks';
import {PlanFilm} from './PlanFilm';
import {normalizePlan} from './core';
import type {FilmData} from './core';
import {DEMO} from './demo';

export const KitRoot: React.FC = () => (
  <>
    <Composition id="PlanFilm" component={PlanFilm as unknown as React.FC<Record<string, unknown>>} fps={30} width={1080} height={1920}
      durationInFrames={90} defaultProps={DEMO as unknown as Record<string, unknown>}
      calculateMetadata={({props}) => ({durationInFrames: Math.max(1, normalizePlan((props as unknown as FilmData).plan, (props as unknown as FilmData).kit).totalFrames)})} />
    <Composition id="KitRigLook" component={RigLook} durationInFrames={60} fps={30} width={1080} height={1920} />
  </>
);
