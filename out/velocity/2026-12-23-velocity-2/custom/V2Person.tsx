import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World} from '../World';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';

// 2026-12-23-velocity-2. The person shots. Each puppet acts on a prop drawn in the same frame:
// the official presents the State's notice (s1b), the lawyer points at the technology question
// (s2a), reaches and closes the client file on her desk (s3a), the official looks at the terms
// page and shakes his head on "not" (s4a), and the lawyer walks to the reply desk (s5a).
// The camera is set here (CAMS) so the overlay props sit in the puppet's own plane; the kit's
// invisible target chips sit at the same world points (build/kit_gen.py uses the same numbers).

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#f4efe3';
const EDGE = '#cfc6b2';
const INK = '#1f2a36';
const SOFT = '#4b5666';
const RED = '#b8322a';
const NAVY = '#1f3a5c';
const AMBER = '#f2c14e';
const MANILA = '#e3c88f';

// z0, cx, cy at the shot's start; z1, cx1, cy1 at its end
const CAMS: Record<string, {z: [number, number]; cx: [number, number]; cy: [number, number]}> = {
  s1b: {z: [1.3, 1.34], cx: [461, 470], cy: [1081, 1075]},
  s2a: {z: [1.55, 1.6], cx: [677, 670], cy: [1053, 1050]},
  s3a: {z: [1.5, 1.56], cx: [500, 512], cy: [1337, 1330]},
  s4a: {z: [1.4, 1.46], cx: [646, 636], cy: [1336, 1330]},
  s5a: {z: [1.2, 1.22], cx: [542, 610], cy: [1217, 1217]},
};

const Tag: React.FC = () => (
  <g>
    <rect x={120} y={244} width={420} height={70} rx={12} fill="#1b222c" opacity={0.88} />
    <text x={330} y={298} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={52}
      fill={AMBER} letterSpacing={2}>ILLUSTRATION</text>
  </g>
);

const at = (film: FilmData, line: string, word: string) => resolveAt({line, word}, film.timing);

const V2Person: React.FC<Props> = ({film, shot, frame, scene}) => {
  const id = shot.shot_id;
  const c = CAMS[id];
  const p = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const z = lerp(c.z[0], c.z[1], p);
  const cx = lerp(c.cx[0], c.cx[1], p);
  const cy = lerp(c.cy[0], c.cy[1], p);
  const cam: Cam = {cx, cy, zoom: z, dolly: 0, panX: 0, panY: 0, roll: 0, focus: 1, aperture: 0};
  // overlay drawn in screen px at the start camera, carried by the live camera
  const z0 = c.z[0];
  const tx = 540 + z * (c.cx[0] - cx);
  const ty = 960 + z * (c.cy[0] - cy);
  const carry = `translate(${tx} ${ty}) scale(${z / z0}) translate(-540 -960)`;

  let fg: React.ReactNode = null;   // props in front of the puppet (desks)
  let bg: React.ReactNode = null;   // props on the wall behind the gesture (notices)

  if (id === 's1b') {
    const k = EASE.decel(clamp01((frame - at(film, 'l1', 'court')) / sec(0.3)));
    bg = (
      <g>
        <rect x={142} y={362} width={760} height={460} rx={10} fill="#000" opacity={0.22} />
        <rect x={130} y={350} width={760} height={460} rx={10} fill={PAPER} stroke={EDGE} strokeWidth={2} />
        <rect x={130} y={350} width={760} height={135} rx={10} fill={NAVY} />
        <rect x={130} y={455} width={760} height={30} fill={NAVY} />
        <text x={170} y={410} fontFamily={MONO} fontWeight={700} fontSize={52} fill={PAPER} letterSpacing={2}>STATE OF ALASKA</text>
        <text x={170} y={468} fontFamily={MONO} fontSize={52} fill="#c9d4e3">DEPT OF LAW</text>
        <text x={170} y={560} fontFamily={SERIF} fontWeight={800} fontSize={62} fill={INK}>Outside counsel</text>
        <rect x={150} y={592} width={720 * k} height={170} rx={10} fill={AMBER} opacity={0.8} />
        <text x={170} y={660} fontFamily={SERIF} fontSize={56} fill={INK}>Tort and employment</text>
        <text x={170} y={734} fontFamily={SERIF} fontSize={56} fill={INK}>claims in court</text>
      </g>
    );
  } else if (id === 's2a') {
    const k = EASE.decel(clamp01((frame - at(film, 'l2', 'describe')) / sec(0.3)));
    bg = (
      <g>
        <rect x={142} y={362} width={740} height={340} rx={6} fill="#000" opacity={0.22} />
        <rect x={130} y={350} width={740} height={340} rx={6} fill="#fbfaf6" stroke={EDGE} strokeWidth={2} />
        <text x={170} y={420} fontFamily={MONO} fontWeight={700} fontSize={52} fill={RED}>ONE QUESTION</text>
        <rect x={150} y={450} width={700 * k} height={170} rx={10} fill={AMBER} opacity={0.8} />
        <text x={170} y={518} fontFamily={SERIF} fontWeight={800} fontSize={58} fill={INK}>Describe your use</text>
        <text x={170} y={590} fontFamily={SERIF} fontWeight={800} fontSize={58} fill={INK}>of technology</text>
        <rect x={170} y={648} width={520} height={16} rx={8} fill="#d8d1c2" />
      </g>
    );
  } else if (id === 's3a') {
    // the client file lies open on the desk; its cover swings shut as she reaches on "protects"
    const tR = at(film, 'l3', 'protects');
    const shut = EASE.inOut(clamp01((frame - (tR - sec(0.05))) / sec(0.45)));
    fg = (
      <g>
        {/* desk: top surface, back edge, front panel */}
        <rect x={0} y={900} width={W} height={220} fill="#8a6040" />
        <rect x={0} y={896} width={W} height={8} fill="#6b4a30" />
        <rect x={0} y={1120} width={W} height={800} fill="#5b3b26" />
        <rect x={0} y={1114} width={W} height={10} fill="#3f2919" />
        <g transform="translate(470 935) rotate(-3)">
          <rect x={10} y={14} width={420} height={160} rx={8} fill="#000" opacity={0.28} />
          {/* inside page, lined */}
          <rect x={0} y={0} width={420} height={160} rx={8} fill={PAPER} stroke={EDGE} strokeWidth={2} />
          <rect x={30} y={30} width={300} height={12} rx={6} fill="#c9c1b0" />
          <rect x={30} y={66} width={350} height={12} rx={6} fill="#c9c1b0" />
          <rect x={30} y={102} width={250} height={12} rx={6} fill="#c9c1b0" />
          {/* the cover, hinged at the left edge */}
          <g transform={`scale(${lerp(-1, 1, shut)} 1)`}>
            <rect x={0} y={-26} width={130} height={34} rx={8} fill="#cdb070" />
            <rect x={0} y={0} width={430} height={164} rx={8} fill={shut > 0.5 ? MANILA : '#d4b97c'} stroke="#b89a5e" strokeWidth={3} />
            {shut > 0.5 && (
              <text x={34} y={104} fontFamily={MONO} fontWeight={700} fontSize={54} fill={INK}>CLIENT FILE</text>
            )}
          </g>
        </g>
      </g>
    );
  } else if (id === 's4a') {
    const k = EASE.decel(clamp01((frame - at(film, 'l4', 'Department')) / sec(0.3)));
    fg = (
      <g>
        <rect x={0} y={900} width={W} height={220} fill="#5d6a78" />
        <rect x={0} y={896} width={W} height={8} fill="#454f5b" />
        <rect x={0} y={1120} width={W} height={800} fill="#36404b" />
        <rect x={0} y={1114} width={W} height={10} fill="#262e37" />
        {/* the terms page lying on the desk, under the official's eye */}
        <g transform="translate(140 920) rotate(-5)">
          <rect x={10} y={14} width={440} height={170} rx={6} fill="#000" opacity={0.28} />
          <rect x={0} y={0} width={440} height={170} rx={6} fill={PAPER} stroke={EDGE} strokeWidth={2} />
          <rect x={0} y={0} width={440} height={64} rx={6} fill={NAVY} />
          <text x={28} y={50} fontFamily={MONO} fontWeight={700} fontSize={52} fill={PAPER}>TERMS</text>
          <rect x={20} y={80} width={380 * (0.3 + 0.7 * k)} height={70} rx={8} fill={AMBER} opacity={0.85} />
          <text x={28} y={134} fontFamily={MONO} fontWeight={700} fontSize={52} fill={INK}>INFO ONLY</text>
        </g>
      </g>
    );
  } else if (id === 's5a') {
    fg = (
      <g>
        {/* the reply desk, the twenty page stack waiting on it */}
        {/* a desk at waist height: top at her hip, front panel down to the floor in front of her feet */}
        <polygon points="610,1000 1080,1000 1080,1048 590,1048" fill="#6b4a32" />
        <rect x={590} y={1048} width={490} height={290} fill="#4e3423" />
        <rect x={590} y={1044} width={490} height={8} fill="#3a2618" />
        <rect x={590} y={1330} width={490} height={14} rx={4} fill="#2e1e13" />
        {Array.from({length: 8}).map((_, i) => (
          <rect key={i} x={680 + i * 1.5} y={986 - i * 6} width={220} height={26} rx={4} fill={i === 7 ? PAPER : '#e6dfcf'}
            stroke={EDGE} strokeWidth={2} />
        ))}
        <text x={700} y={1112} fontFamily={MONO} fontWeight={700} fontSize={52} fill={PAPER}>REPLY</text>
      </g>
    );
  }

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden'}}>
      <World sc={scene} f={frame} cam={cam} angle={'front'} film={film} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, pointerEvents: 'none'}}>
        <g transform={carry}>{fg}</g>
      </svg>
      {bg && (
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <g transform={carry}>{bg}</g>
        </svg>
      )}
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <Tag />
      </svg>
    </div>
  );
};
export default V2Person;
