import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, Model, Card, Label, wf, landK, fromK, pulse, Tag} from './V1Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3a: the machine learning model at its own board, a generic test network with no grid named. It holds up
// its guess on "guesses", one line trips on "outages", and the failure runs on "spread".
const N: [number, number][] = [[630, 470], [790, 450], [950, 500], [970, 650], [890, 800], [730, 830], [610, 720], [770, 640]];
const E: [number, number][] = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 0], [7, 1], [7, 3], [7, 5], [7, 6]];
const ORDER = [7, 3, 1, 5, 4, 2];
const V1Guess: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const g = wf(film, 'l3', 'guesses');
  const o = wf(film, 'l3', 'outages');
  const sp = wf(film, 'l3', 'spread');
  const mach = wf(film, 'l3', 'machine');
  const boot = landK(f, mach - sec(0.05), 0.3);
  const up = EASE.standard(clamp01((f - (g - sec(0.25))) / sec(0.3)));
  const trip = clamp01((f - o) / sec(0.1));
  const flash = trip * (1 - clamp01((f - o - sec(0.2)) / sec(0.6)));
  const lab = fromK(f, o, 0.25);
  const run = (i: number) => landK(f, sp + sec(0.1 * i), 0.2);
  const redNode = (n: number) => { const k = ORDER.indexOf(n); return n === 6 || n === 0 ? trip : k >= 0 ? run(k) : 0; };
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>
        <rect x={0} y={0} width={1080} height={1920} fill="#16242a" />
        <rect x={0} y={0} width={1080} height={1000} fill="#1d3238" />
        <rect x={0} y={1000} width={1080} height={920} fill="#2b3f3f" />
        <rect x={540} y={360} width={520} height={560} rx={14} fill="#0e1a1f" stroke={C.teal} strokeWidth={4} />
        <g opacity={0.35 + 0.65 * boot}>
        {E.map(([a, b], i) => {
          const tripped = (a === 6 && b === 0);
          const r = Math.min(redNode(a), redNode(b));
          return <line key={i} x1={N[a][0]} y1={N[a][1]} x2={N[b][0]} y2={N[b][1]} stroke={tripped && trip > 0 ? C.red : r > 0.5 ? C.red : '#6fb7ad'} strokeWidth={tripped ? 9 : 6} strokeDasharray={tripped && trip > 0 ? '14 10' : undefined} opacity={0.9} />;
        })}
        {N.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={20 + 3 * pulse(f, i)} fill={redNode(i) > 0.5 ? C.red : C.teal} opacity={0.95} />)}
        </g>
        {flash > 0 ? <circle cx={620} cy={595} r={30 + 90 * flash} fill={C.bulb} opacity={flash * 0.8} /> : null}
        <Label x={680} y={1000} text="ONE LINE OUT" k={lab} fs={50} anchor="middle" w={440} />
        <Model x={250} y={1010} s={1.3} f={f} plate="ML MODEL" lens={-0.6 + 0.7 * boot + up * 0.4}
          armL={[-15, -20]} armR={[20 + 150 * up, -10 * up]}
          heldR={up > 0.05 ? <g transform={`scale(${0.5 + 0.35 * up})`}><Card text="SPREADS" w={300} fs={52} /></g> : undefined} />
        <text x={500} y={410} fontFamily={SANS} fontSize={34} fontWeight={700} fill="#8fb8b2" opacity={0}>.</text>
      <Tag />
      </svg>
    </div>
  );
};
export default V1Guess;
