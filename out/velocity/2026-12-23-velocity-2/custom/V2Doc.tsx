import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';

// 2026-12-23-velocity-2. The document inserts, drawn flat in screen space so every letter is at
// least 52 px and inside x 120 to 900: the State's notice (s1c), the firm's technology question
// (s2b, s2c), the client file and its PRIVILEGED stamp (s3b), and the terms page with its NOT
// BINDING stamp (s4b). Each acts on its own word.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#f4efe3';
const EDGE = '#cfc6b2';
const INK = '#1f2a36';
const SOFT = '#4b5666';
const RED = '#b8322a';
const NAVY = '#1f3a5c';
const AMBER = '#f2c14e';
const MANILA = '#e3c88f';

const at = (film: FilmData, line: string, word: string, occurrence?: number) =>
  resolveAt(occurrence ? {line, word, occurrence} : {line, word}, film.timing);
const ease = (frame: number, t: number, dur = 0.3) => EASE.decel(clamp01((frame - t) / sec(dur)));

export const Tag: React.FC<{dark?: boolean}> = ({dark}) => (
  <g>
    <rect x={120} y={244} width={420} height={70} rx={12} fill={dark ? '#0d1117' : '#1b222c'} opacity={0.88} />
    <text x={330} y={298} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={52}
      fill={AMBER} letterSpacing={2}>ILLUSTRATION</text>
  </g>
);

// A clean rubber stamp mark: double border, one weight of type, no texture mask.
const Stamp: React.FC<{x: number; y: number; w: number; text: string; k: number; rot: number; size: number}> =
  ({x, y, w, text, k, rot, size}) => {
    if (k <= 0) return null;
    const s = lerp(1.35, 1, k);
    return (
      <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={Math.min(1, k * 1.6)}>
        <rect x={-w / 2} y={-62} width={w} height={124} rx={10} fill="none" stroke={RED} strokeWidth={9} />
        <rect x={-w / 2 + 14} y={-48} width={w - 28} height={96} rx={6} fill="none" stroke={RED} strokeWidth={3} />
        <text x={0} y={size * 0.36} textAnchor="middle" fontFamily="'Arial Black', 'DejaVu Sans', Arial, sans-serif"
          fontWeight={900} fontSize={size} fill={RED} letterSpacing={3}>{text}</text>
      </g>
    );
  };

const Wall: React.FC<{tone: string}> = ({tone}) => (
  <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, background: tone}} />
);

const V2Doc: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const t0 = shot.from;
  const t1 = shot.from + shot.dur;
  const prog = clamp01((frame - t0) / Math.max(1, t1 - t0));
  // a slow push toward the active row, kept small so every letter stays inside x 120 to 900
  const push = lerp(1.0, 1.03, EASE.inOut(prog));
  const focusY = 720;
  const wrap = (children: React.ReactNode, bg: string, dark = false) => (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden'}}>
      <Wall tone={bg} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(510 ${focusY}) scale(${push}) translate(-510 ${-focusY})`}>{children}</g>
        <Tag dark={dark} />
      </svg>
    </div>
  );

  if (id === 's1c') {
    // The State's notice, read on "cap", then "excluding attachments" ticked on "reply".
    const kCap = ease(frame, at(film, 'l1', 'cap'), 0.28);
    const kReply = ease(frame, at(film, 'l1', 'reply'), 0.25);
    return wrap(
      <>
        <rect x={142} y={352} width={760} height={720} rx={10} fill="#000" opacity={0.25} />
        <rect x={130} y={340} width={760} height={720} rx={10} fill={PAPER} stroke={EDGE} strokeWidth={2} />
        <rect x={130} y={340} width={760} height={135} rx={10} fill={NAVY} />
        <rect x={130} y={445} width={760} height={30} fill={NAVY} />
        <text x={170} y={398} fontFamily={MONO} fontWeight={700} fontSize={52} fill={PAPER} letterSpacing={2}>STATE OF ALASKA</text>
        <text x={170} y={456} fontFamily={MONO} fontSize={52} fill="#c9d4e3">DEPT OF LAW</text>
        <text x={170} y={544} fontFamily={SERIF} fontWeight={800} fontSize={60} fill={INK}>Request for</text>
        <text x={170} y={608} fontFamily={SERIF} fontWeight={800} fontSize={60} fill={INK}>Information</text>
        <text x={170} y={676} fontFamily={MONO} fontSize={52} fill={SOFT}>ISSUED DECEMBER 23RD</text>
        {/* the limit row */}
        <rect x={150} y={704} width={720 * kCap} height={170} rx={10} fill={AMBER} opacity={0.85} />
        <text x={170} y={770} fontFamily={SERIF} fontWeight={600} fontSize={56} fill={INK}>Responses may not</text>
        <text x={170} y={846} fontFamily={SERIF} fontWeight={600} fontSize={56} fill={INK}>exceed <tspan fontWeight={900} fill={RED}>20 pages</tspan></text>
        {/* excluding attachments, ticked on "reply" */}
        <rect x={170} y={898} width={58} height={58} rx={8} fill="none" stroke={INK} strokeWidth={5} />
        <path d="M181 927 L197 944 L222 908" fill="none" stroke={RED} strokeWidth={9} strokeLinecap="round"
          strokeLinejoin="round" strokeDasharray={80} strokeDashoffset={80 * (1 - kReply)} />
        <text x={250} y={944} fontFamily={SERIF} fontSize={54} fill={INK}>Excluding</text>
        <text x={250} y={1008} fontFamily={SERIF} fontSize={54} fill={INK}>attachments</text>
      </>, '#2a3240');
  }

  if (id === 's2b' || id === 's2c') {
    // The firm's copy of the one technology question: tools ticked down the list, then the red
    // GENERATIVE AI line lands at its foot on "generative".
    const kMatter = ease(frame, at(film, 'l2', 'matter'), 0.25);
    const kE = ease(frame, at(film, 'l2', 'technology'), 0.25);
    const tGen = at(film, 'l2', 'generative');
    const kGen = id === 's2c' ? EASE.decel(clamp01((frame - tGen) / sec(0.22))) : 0;
    const close = id === 's2c';
    const rows: [string, string, number][] = [
      ['E-discovery', 'tools', kE],
      ['Matter management', 'systems', kMatter],
    ];
    const body = (
      <>
        <rect x={142} y={352} width={760} height={580} rx={6} fill="#000" opacity={0.22} />
        <rect x={130} y={340} width={760} height={580} rx={6} fill="#fbfaf6" stroke={EDGE} strokeWidth={2} />
        <text x={170} y={406} fontFamily={MONO} fontWeight={700} fontSize={52} fill={RED}>QUESTION</text>
        <text x={170} y={478} fontFamily={SERIF} fontWeight={800} fontSize={58} fill={INK}>Describe your use</text>
        <text x={170} y={544} fontFamily={SERIF} fontWeight={800} fontSize={58} fill={INK}>of technology</text>
        <line x1={170} x2={850} y1={574} y2={574} stroke={EDGE} strokeWidth={3} />
        {rows.map(([a, b, k], i) => {
          const y = 604 + i * 152;
          return (
            <g key={a}>
              <rect x={170} y={y} width={60} height={60} rx={8} fill="none" stroke={INK} strokeWidth={5} />
              <path d={`M${181} ${y + 30} L${197} ${y + 47} L${222} ${y + 11}`} fill="none" stroke={RED} strokeWidth={9}
                strokeLinecap="round" strokeLinejoin="round" strokeDasharray={80} strokeDashoffset={80 * (1 - k)} />
              <text x={256} y={y + 48} fontFamily={SERIF} fontWeight={600} fontSize={56} fill={INK}>{a}</text>
              <text x={256} y={y + 116} fontFamily={SERIF} fontSize={56} fill={SOFT}>{b}</text>
            </g>
          );
        })}
        {/* the generative AI line, a red band that snaps onto the foot of the question */}
        <g opacity={kGen > 0 ? 1 : 0} transform={`translate(0 ${lerp(60, 0, kGen)})`}>
          <rect x={150} y={910} width={720} height={130} rx={14} fill={RED} />
          <text x={510} y={998} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={64}
            fill="#fff" letterSpacing={3}>GENERATIVE AI</text>
        </g>
      </>
    );
    if (close) {
      // the insert: nearer on the foot of the same question, where the AI line lands
      return wrap(
        <g transform="rotate(-2 510 700)">
          <rect x={142} y={372} width={760} height={710} rx={6} fill="#000" opacity={0.25} />
          <rect x={130} y={360} width={760} height={710} rx={6} fill="#fbfaf6" stroke={EDGE} strokeWidth={2} />
          <rect x={170} y={410} width={72} height={72} rx={10} fill="none" stroke={INK} strokeWidth={6} />
          <path d="M183 446 L203 468 L232 424" fill="none" stroke={RED} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" />
          <text x={268} y={468} fontFamily={SERIF} fontWeight={600} fontSize={64} fill={INK}>Matter management</text>
          <text x={268} y={544} fontFamily={SERIF} fontSize={64} fill={SOFT}>systems</text>
          <g opacity={kGen > 0 ? 1 : 0} transform={`translate(0 ${lerp(70, 0, kGen)}) scale(1)`}>
            <rect x={150} y={620} width={720} height={180} rx={16} fill={RED} />
            <text x={510} y={737} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={76}
              fill="#fff" letterSpacing={2}>GENERATIVE AI</text>
          </g>
          <text x={170} y={908} fontFamily={MONO} fontSize={52} fill={SOFT} opacity={kGen}>SAME QUESTION</text>
          <text x={170} y={974} fontFamily={MONO} fontSize={52} fill={SOFT} opacity={kGen}>ON THE STATE'S FORM</text>
        </g>, '#3a2f2f');
    }
    return wrap(body, '#3b3f47');
  }

  if (id === 's3b') {
    // The client file, stamped PRIVILEGED on "privilege".
    const tP = at(film, 'l3', 'privilege');
    const kS = EASE.decel(clamp01((frame - tP) / sec(0.16)));
    const block = clamp01((frame - (tP - sec(0.3))) / sec(0.3));
    const lift = clamp01((frame - tP) / sec(0.35));
    // the block slides in level with the stamp line and slides out the same way, so it never
    // passes over the file's text rows above it
    const blockY = 0;
    const blockX = frame < tP ? lerp(640, 0, EASE.decel(block)) : lerp(0, 640, EASE.accel(lift));
    return wrap(
      <>
        {/* folder back and tab */}
        <rect x={150} y={340} width={250} height={100} rx={14} fill="#d2b57a" />
        <text x={180} y={404} fontFamily={MONO} fontWeight={700} fontSize={52} fill={INK}>FILE</text>
        <rect x={130} y={420} width={760} height={660} rx={12} fill="#000" opacity={0.25} transform="translate(12 12)" />
        <rect x={130} y={420} width={760} height={660} rx={12} fill={MANILA} stroke="#b89a5e" strokeWidth={3} />
        <text x={180} y={516} fontFamily={MONO} fontWeight={700} fontSize={56} fill={INK}>CLIENT FILE</text>
        <line x1={180} x2={840} y1={546} y2={546} stroke="#b89a5e" strokeWidth={3} />
        <text x={180} y={622} fontFamily={SERIF} fontSize={56} fill={SOFT}>Communications</text>
        <text x={180} y={692} fontFamily={SERIF} fontSize={56} fill={SOFT}>Legal advice</text>
        <text x={180} y={762} fontFamily={SERIF} fontSize={56} fill={SOFT}>Case strategy</text>
        <Stamp x={510} y={958} w={680} text="PRIVILEGED" k={kS} rot={-6} size={88} />
        {/* the stamp block comes down onto the file and lifts away, never over the tag */}
        {frame < tP + sec(0.4) && (
          <g transform={`translate(${510 + blockX} ${988 + blockY})`} opacity={frame < tP - sec(0.3) ? 0 : 1}>
            <rect x={-80} y={-185} width={160} height={75} rx={30} fill="#5a3b26" />
            <rect x={-200} y={-120} width={400} height={70} rx={12} fill="#3a2a1e" />
            <rect x={-190} y={-52} width={380} height={30} rx={6} fill="#7a1f1a" />
          </g>
        )}
      </>, '#2b2f36', true);
  }

  // s4b: the State's own terms page, NOT BINDING landing on "contract".
  const kS = EASE.decel(clamp01((frame - at(film, 'l4', 'contract')) / sec(0.16)));
  const kRow = ease(frame, at(film, 'l4', 'commit'), 0.3);
  return wrap(
    <>
      <rect x={142} y={352} width={760} height={740} rx={10} fill="#000" opacity={0.25} />
      <rect x={130} y={340} width={760} height={740} rx={10} fill={PAPER} stroke={EDGE} strokeWidth={2} />
      <rect x={130} y={340} width={760} height={104} rx={10} fill={NAVY} />
      <rect x={130} y={414} width={760} height={30} fill={NAVY} />
      <text x={170} y={410} fontFamily={MONO} fontWeight={700} fontSize={52} fill={PAPER}>TERMS</text>
      <text x={170} y={510} fontFamily={SERIF} fontWeight={800} fontSize={58} fill={INK}>This request is</text>
      <text x={170} y={574} fontFamily={SERIF} fontWeight={800} fontSize={58} fill={INK}>for information</text>
      <rect x={150} y={604} width={720 * kRow} height={220} rx={10} fill={AMBER} opacity={0.8} />
      <text x={170} y={666} fontFamily={SERIF} fontSize={54} fill={INK}>It does not commit the</text>
      <text x={170} y={730} fontFamily={SERIF} fontSize={54} fill={INK}>department to award</text>
      <text x={170} y={794} fontFamily={SERIF} fontSize={54} fill={INK}>a contract</text>
      <text x={170} y={880} fontFamily={MONO} fontSize={52} fill={SOFT}>FORM REV. FEB 2024</text>
      <Stamp x={510} y={985} w={700} text="NOT BINDING" k={kS} rot={-5} size={84} />
    </>, '#2f3a33');
};
export default V2Doc;
