import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, Model, Card, wf, Tag, ik} from './V1Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3b: close on the model. Its two cards trade places while it weighs them, and on "chance" it shrugs.
const V1Shrug: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const ch = wf(film, 'l3', 'chance');
  const shrug = EASE.standard(clamp01((f - (ch - sec(0.2))) / sec(0.25))) * (1 - 0.3 * EASE.standard(clamp01((f - ch - sec(0.6)) / sec(0.5))));
  const w = Math.sin(((f - shot.from) / 30) * Math.PI * 1.6);
  const l = 0.5 + 0.5 * w, r = 0.5 - 0.5 * w;
  // hands in screen space, kept so both cards sit inside x 120 to 900 on every frame
  const toL = (X: number, Y: number): [number, number] => [(X - 540) / 1.8 + 10, (Y - 1100) / 1.8];
  const L = toL(310 + 14 * l, 650 - 40 * l - 40 * shrug);
  const R = toL(750 - 14 * r, 640 - 40 * r - 40 * shrug);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>
        <rect x={0} y={0} width={1080} height={1920} fill="#1d3238" />
        <circle cx={540} cy={640} r={430} fill="#24414a" />
        <g transform="translate(540 1100) scale(1.8) translate(-540 -1100)">
          <Model x={530} y={1100} f={f} plate="ML MODEL" shrug={shrug} tilt={-8 * shrug} lens={0.2 - 0.2 * shrug}
            armL={ik(L[0] + 92, L[1] + 140 + 22 * shrug, 90, 84, -1)} armR={ik(R[0] - 92, R[1] + 140 + 22 * shrug, 90, 84, 1)}
            heldL={<g transform="scale(0.55)"><Card text="SPREADS" w={300} fs={52} /></g>}
            heldR={<g transform="scale(0.55)"><Card text="STAYS" w={300} fs={52} /></g>} />
        </g>
      <Tag />
      </svg>
    </div>
  );
};
export default V1Shrug;
