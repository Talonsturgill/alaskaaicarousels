import React from 'react';
import {EASE, FPS, H, W, bareWord, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';

// 2026-12-25-velocity-1, "The Second Flag". One component draws every shot; the switch is the shot id.
type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const NAVY = '#0f1a2b';
const NAVY2 = '#16263d';
const SLATE = '#1b2a40';
const CREAM = '#f3ead8';
const RED = '#d64532';
const AMBER = '#e8a33a';
const MUTED = '#7f8ea6';
const INK = '#0a1220';

const backOut = (x: number) => {
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};

const Chip: React.FC<{x: number; y: number; text: string; k: number; color?: string; fill?: string; size?: number}> =
  ({x, y, text, k, color = CREAM, fill = INK, size = 50}) => {
    if (k <= 0) return null;
    // Round 2: room for the glyphs plus their letter spacing and a 34 px margin each side (clean lettering).
    const w = text.length * (size * 0.62 + 2) + 68;
    const h = size + 34;
    return (
      <g opacity={clamp01(k * 1.4)} transform={`translate(${x},${y + (1 - k) * 18})`}>
        <rect x={0} y={0} width={w} height={h} rx={12} fill={fill} opacity={0.94} stroke={color} strokeWidth={3} />
        <text x={w / 2} y={h / 2 + size * 0.36} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={size} letterSpacing={2} fill={color}>{text}</text>
      </g>
    );
  };

// A webcam still of a test taker: a figure at a kitchen table, never a face.
const Photo: React.FC<{x: number; y: number; w: number; h: number; v: number; tint?: string; tintK?: number}> =
  ({x, y, w, h, v, tint, tintK = 0}) => {
    const b = Math.max(5, w * 0.03);
    const iw = w - 2 * b, ih = h - 2 * b;
    const hx = x + b + iw * (0.5 + 0.05 * Math.sin(v * 1.7));
    const hy = y + b + ih * (0.42 + 0.03 * Math.cos(v * 2.3));
    const r = ih * 0.17;
    return (
      <g>
        <rect x={x} y={y} width={w} height={h} rx={4} fill={CREAM} />
        <rect x={x + b} y={y + b} width={iw} height={ih} fill="#3a4a5e" />
        <rect x={x + b + iw * 0.62} y={y + b + ih * 0.1} width={iw * 0.3} height={ih * 0.36} fill="#55708c" />
        <path d={`M${x + b + iw * 0.62} ${y + b + ih * 0.42} l${iw * 0.1} ${-ih * 0.14} l${iw * 0.08} ${ih * 0.08} l${iw * 0.12} ${-ih * 0.12} v${ih * 0.18} z`} fill="#c9d4df" opacity={0.75} />
        <path d={`M${hx - iw * 0.3} ${y + b + ih} C${hx - iw * 0.28} ${hy + r * 1.3} ${hx - r * 1.2} ${hy + r * 1.05} ${hx} ${hy + r * 1.05} C${hx + r * 1.2} ${hy + r * 1.05} ${hx + iw * 0.28} ${hy + r * 1.3} ${hx + iw * 0.3} ${y + b + ih} Z`} fill="#202a38" />
        <circle cx={hx} cy={hy} r={r} fill="#202a38" />
        <rect x={x + b} y={y + b + ih * 0.86} width={iw} height={ih * 0.14} fill="#6a5040" />
        {tint && tintK > 0 && <rect x={x + b} y={y + b} width={iw} height={ih} fill={tint} opacity={0.35 * tintK} />}
      </g>
    );
  };

const Flag: React.FC<{x: number; top: number; bottom: number; raise: number; color?: string; filled?: boolean; size?: number; fillK?: number}> =
  ({x, top, bottom, raise, color = CREAM, filled = false, size = 1, fillK}) => {
    const fh = 54 * size, fw = 84 * size;
    const py = lerp(bottom - fh - 8, top, raise);
    return (
      <g>
        <line x1={x} y1={top - 10} x2={x} y2={bottom} stroke={CREAM} strokeWidth={6 * size} strokeLinecap="round" />
        <circle cx={x} cy={top - 12} r={8 * size} fill={CREAM} />
        <path d={`M${x + 3} ${py} L${x + fw} ${py + fh / 2} L${x + 3} ${py + fh} Z`} fill={filled ? color : fillK ? color : 'none'}
          fillOpacity={filled ? 1 : fillK ?? 1} stroke={color} strokeWidth={5 * size} strokeLinejoin="round" />
      </g>
    );
  };

// The strip of webcam stills along the bottom of frame 0 and of the last shot (the loop).
const Strip: React.FC<{off: number; flags: number}> = ({off, flags}) => {
  const y0 = 860, h = 230; // round 3: strip 30 px lower, poles start at 690 so no lettering crosses them
  const cells = [];
  for (let i = -1; i < 6; i++) {
    const x = 60 + i * 250 + (((off % 250) + 250) % 250) - 250;
    cells.push(<Photo key={i} x={x} y={y0 + 22} w={226} h={h - 44} v={i - Math.floor(off / 250)} />);
  }
  const holes = [];
  for (let i = -1; i < 24; i++) {
    const x = i * 50 + (((off % 50) + 50) % 50) - 50;
    holes.push(<rect key={`a${i}`} x={x + 16} y={y0 + 6} width={20} height={11} rx={3} fill={NAVY} />);
    holes.push(<rect key={`b${i}`} x={x + 16} y={y0 + h - 17} width={20} height={11} rx={3} fill={NAVY} />);
  }
  return (
    <g>
      <rect x={0} y={y0} width={W} height={h} fill="#05080e" />
      {holes}
      {cells}
      <Flag x={402} top={690} bottom={y0} raise={flags} color={flags > 0.05 ? AMBER : CREAM} fillK={clamp01(flags)} />
      <Flag x={652} top={690} bottom={y0} raise={flags} color={flags > 0.05 ? RED : CREAM} fillK={clamp01(flags)} />
    </g>
  );
};

const Bg: React.FC<{c1?: string; c2?: string; id: string}> = ({c1 = NAVY2, c2 = NAVY, id}) => (
  <>
    <defs>
      <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={c1} />
        <stop offset="1" stopColor={c2} />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={W} height={H} fill={`url(#${id})`} />
  </>
);

const Mountains: React.FC<{x: number; y: number; w: number; h: number}> = ({x, y, w, h}) => (
  <g>
    <path d={`M${x} ${y + h} L${x + w * 0.18} ${y + h * 0.45} L${x + w * 0.3} ${y + h * 0.62} L${x + w * 0.5} ${y + h * 0.2} L${x + w * 0.68} ${y + h * 0.55} L${x + w * 0.82} ${y + h * 0.38} L${x + w} ${y + h * 0.7} L${x + w} ${y + h} Z`} fill="#cfd9e4" />
    <path d={`M${x + w * 0.5} ${y + h * 0.2} L${x + w * 0.58} ${y + h * 0.36} L${x + w * 0.52} ${y + h * 0.33} L${x + w * 0.46} ${y + h * 0.38} L${x + w * 0.42} ${y + h * 0.33} Z`} fill="#ffffff" />
    {[0.05, 0.14, 0.24, 0.66, 0.78, 0.9].map((p, i) => {
      const tx = x + w * p, th = h * (0.42 + 0.12 * ((i * 7) % 3) / 2);
      return <path key={i} d={`M${tx} ${y + h - th} L${tx + 22} ${y + h} L${tx - 22} ${y + h} Z`} fill="#0d1a22" />;
    })}
  </g>
);

const Tester: React.FC<{x: number; y: number; s: number; lean: number}> = ({x, y, s, lean}) => (
  <g transform={`translate(${x + lean * 14},${y + lean * 10}) scale(${s})`}>
    <path d="M-210 340 C-200 150 -120 110 0 105 C120 110 200 150 210 340 Z" fill="#141c28" />
    <rect x={-30} y={60} width={60} height={60} fill="#101722" />
    <ellipse cx={0} cy={0} rx={82} ry={92} fill="#1a2330" />
    <path d="M-80 -10 C-80 -80 80 -80 80 -10 C60 -50 -60 -50 -80 -10 Z" fill="#0c121b" />
  </g>
);

// Round 2 (T1, sound_off_ease): captions run from each line's first word to its last, as whole phrases of
// the signed words keyed to the word clock: [first word index, last word index, text]. Numbers as numerals.
const CHUNKS: [number, number, string][][] = [
  [[0, 1, 'Two violations'], [2, 3, 'and Alaskans'], [4, 6, 'testing at home'], [7, 10, 'fail the DMV test'],
    [11, 13, 'the state wrote'], [14, 15, 'December 23rd']],
  [[0, 3, 'Yet the state wrote'], [4, 7, 'that the watching is'], [8, 10, 'more AI recorded'], [11, 14, 'versus a human person']],
  [[0, 4, 'So a photo is taken'], [5, 10, 'every 25 to 30 seconds'], [11, 13, 'while you answer'], [14, 15, 'the questions']],
  [[0, 3, 'Still, in this update'], [4, 6, 'the state says'], [7, 10, 'a person can review'], [11, 13, 'why you were'],
    [14, 14, 'disqualified']],
  [[0, 3, 'Now the state counts'], [4, 11, '9,645 online tests'], [12, 15, 'in 2026']],
  [[0, 4, 'So the next step is'], [5, 7, 'January 4th, 2027'], [8, 11, 'when bids to run'], [12, 15, 'these tests are due']],
];
const CREDIT_AT = 32.95; // deck_reel draws the music credit in the caption band from 32.97 s; the caption clears for it

// Round 3 (T4): inside the safe area (x 120 to 900, y 240 to 1248), x 120 to 550, y 244 to 326. Every shot keeps
// its own lettering below y 336.
const TAG_X = 120, TAG_Y = 244, TAG_W = 430;
const Tag: React.FC = () => (
  <g>
    <rect x={TAG_X} y={TAG_Y} width={TAG_W} height={82} rx={12} fill={INK} opacity={0.92} stroke={AMBER} strokeWidth={3} />
    <text x={TAG_X + TAG_W / 2} y={TAG_Y + 41 + 17} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} letterSpacing={2} fill={AMBER}>ILLUSTRATION</text>
  </g>
);

const Caption: React.FC<{text: string; k: number}> = ({text, k}) => {
  if (k <= 0 || !text) return null;
  const fs = 64;
  const w = Math.min(900, text.length * fs * 0.6 + 64);
  return (
    <g opacity={k} transform={`translate(0,${(1 - k) * 8})`}>
      <rect x={510 - w / 2} y={1130} width={w} height={104} rx={18} fill="#0A1418" stroke="#F4EEE0" strokeWidth={3} />
      <text x={510} y={1204} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={fs} fill="#F4EEE0">{text}</text>
    </g>
  );
};

const V1Film: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const wt = (line: number, word: string, occ = 1): number => {
    const L = film.timing.lines.find((x) => x.line_id === `l${line}`);
    let n = 0;
    for (const x of L ? L.words : []) if (bareWord(x.w) === word && ++n === occ) return x.s;
    throw new Error(`V1Film: no word ${word} in l${line}`);
  };
  const lines = film.timing.lines;
  const r = (a: number, d: number) => clamp01((t - a) / d);
  const e = (a: number, d: number) => EASE.standard(r(a, d));
  const st = shot.from / FPS, sd = shot.dur / FPS;
  const u = clamp01((t - st) / sd);
  const id = shot.shot_id;
  let body: React.ReactNode = null;
  let capText = '';
  let capK = 0;
  lines.forEach((L, li) => {
    const ws = L.words;
    const ch = CHUNKS[li] || [];
    ch.forEach(([a, b, txt], ci) => {
      if (!ws[a] || !ws[b]) return;
      const on = ws[a].s - 0.06;
      const next = ci + 1 < ch.length && ws[ch[ci + 1][0]] ? ws[ch[ci + 1][0]].s - 0.06 : ws[ws.length - 1].e + 0.2;
      const off = Math.min(next, li === lines.length - 1 && ci === ch.length - 1 ? CREDIT_AT : 1e9);
      if (t >= on && t < off) {
        capText = txt;
        const first = ci === 0;
        const last = ci === ch.length - 1;
        capK = Math.min(first ? EASE.decel(clamp01((t - on) / 0.1)) : 1, last ? clamp01((off - t) / 0.1) : 1);
      }
    });
  });

  if (id === 's1a') {
    const raise = backOut(r(wt(1, 'violations') - 0.14, 0.3));
    body = (
      <>
        <Bg id="g1a" />
        <text x={540} y={448} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={84} fill={CREAM}>TWO VIOLATIONS</text>
        <Chip x={540 - (16 * (50 * 0.62 + 2) + 68) / 2} y={486} text="AT HOME DMV TEST" k={1} />
        <Strip off={-24 * t} flags={raise} />
      </>
    );
  } else if (id === 's1b') {
    const push = 1 + 0.06 * EASE.inOut(u);
    const fk = wt(1, 'fail') + 0.25; // round 3: lands at 2.85 s, the stamp hit in reel.mp4.sfx.json
    const lean = e(wt(1, 'testing') - 0.13, 0.3);
    const sk = r(fk - 0.13, 0.13);
    const sc = lerp(1.9, 1, EASE.decel(sk));
    const shake = sk >= 1 ? Math.sin((t - fk) * 60) * 7 * Math.max(0, 1 - (t - fk) / 0.3) : 0;
    const stars = [[600, 360], [700, 410], [840, 350], [910, 430], [640, 470], [780, 380]];
    body = (
      <>
        <Bg id="g1b" c1="#1f3446" c2="#122030" />
        <g transform={`translate(${540 + shake},700) scale(${push}) translate(-540,-700)`}>
          <g transform="translate(30,40)">
          <rect x={560} y={320} width={400} height={360} fill="#0b1830" stroke="#3b2c22" strokeWidth={18} />
          {stars.map(([sx, sy], i) => <circle key={i} cx={sx} cy={sy} r={3 + (i % 2)} fill="#ffffff" opacity={0.5 + 0.4 * Math.sin(t * 3 + i)} />)}
          <Mountains x={569} y={500} w={382} h={171} />
          <line x1={760} y1={320} x2={760} y2={680} stroke="#3b2c22" strokeWidth={10} />
          </g>
          <rect x={0} y={880} width={W} height={H} fill="#5a3e2b" />
          <rect x={0} y={880} width={W} height={14} fill="#6e4d36" />
          <rect x={300} y={540} width={480} height={330} rx={14} fill="#202634" />
          <rect x={318} y={558} width={444} height={294} rx={4} fill="#e9eef4" />
          <circle cx={540} cy={549} r={5} fill="#0a0d12" />
          <rect x={340} y={580} width={400} height={40} rx={6} fill="#2d4a6b" />
          <rect x={350} y={640} width={360} height={16} rx={8} fill="#9aa8b8" />
          <rect x={350} y={666} width={300} height={16} rx={8} fill="#9aa8b8" />
          {[0, 1, 2].map((i) => (
            <g key={i}>
              <rect x={350} y={700 + i * 48} width={380} height={36} rx={18} fill="#ffffff" stroke="#b7c2cf" strokeWidth={3} />
              <circle cx={372} cy={718 + i * 48} r={9} fill="none" stroke="#2d4a6b" strokeWidth={3} />
            </g>
          ))}
          <path d="M270 870 L810 870 L850 900 L230 900 Z" fill="#2a303d" />
          {sk > 0 && (
            <g transform={`translate(540,715) rotate(-9) scale(${sc})`} opacity={clamp01(sk * 1.5)}>
              <rect x={-190} y={-78} width={380} height={156} rx={14} fill="none" stroke={RED} strokeWidth={14} />
              <text x={0} y={46} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={130} letterSpacing={10} fill={RED}>FAIL</text>
            </g>
          )}
          <Tester x={230} y={860} s={1.15} lean={lean} />
        </g>
      </>
    );
  } else if (id === 's1c') {
    const push = 1 + 0.08 * EASE.inOut(u);
    const hl = e(wt(1, 'wrote') - 0.03, 0.36);
    const sk = r(wt(1, '23rd') - 0.02, 0.1);
    const amendAt = wt(1, 'test') + 0.12;
    body = (
      <>
        <Bg id="g1c" c1="#2a2420" c2="#18130f" />
        <g transform={`translate(540,760) scale(${push}) translate(-540,-760) translate(540,1110) scale(0.88) translate(-540,-1110) rotate(-2 540 700)`}>
          <rect x={150} y={300} width={780} height={820} fill="#f6f0e2" />
          <rect x={150} y={300} width={780} height={820} fill="none" stroke="#d8ccb4" strokeWidth={2} />
          <text x={200} y={372} fontFamily={MONO} fontWeight={700} fontSize={48} fill="#3a3a3a">STATE OF ALASKA</text>
          <text x={200} y={430} fontFamily={MONO} fontWeight={700} fontSize={48} fill="#5a5a5a">DEPT. OF ADMINISTRATION</text>
          <line x1={200} y1={456} x2={880} y2={456} stroke="#3a3a3a" strokeWidth={3} />
          <g opacity={e(amendAt, 0.25)} transform={`translate(0,${(1 - e(amendAt, 0.25)) * 14})`}>
            <text x={200} y={548} fontFamily={SERIF} fontWeight={700} fontSize={72} fill="#1a1a1a">AMENDMENT ONE</text>
          </g>
          {[600, 636, 672].map((yy, i) => <rect key={i} x={200} y={yy} width={i === 2 ? 420 : 660} height={16} rx={8} fill="#c9c1b2" />)}
          <rect x={192} y={712} width={680 * hl} height={130} fill={AMBER} opacity={0.5} />
          <text x={204} y={764} fontFamily={SERIF} fontSize={50} fill="#1a1a1a">"the second violation</text>
          <text x={204} y={824} fontFamily={SERIF} fontSize={50} fill="#1a1a1a">is an automatic failure."</text>
          {[880, 916, 952, 988].map((yy, i) => <rect key={i} x={200} y={yy} width={i === 3 ? 360 : 660} height={16} rx={8} fill="#c9c1b2" />)}
          {sk > 0 && (
            <g transform={`translate(700,1010) rotate(8) scale(${lerp(1.6, 1, EASE.decel(sk))})`} opacity={0.88 * clamp01(sk * 1.5)}>
              <rect x={-205} y={-70} width={410} height={140} rx={12} fill="none" stroke={RED} strokeWidth={9} />
              <text x={0} y={30} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={84} letterSpacing={4} fill={RED}>DEC 23</text>
            </g>
          )}
        </g>
      </>
    );
  } else if (id === 's2a') {
    const push = 1 + 0.12 * EASE.inOut(u);
    const iris = lerp(78, 54, e(wt(2, 'watching') - 0.05, 0.5));
    const led = e(wt(2, 'recorded'), 0.1);
    const rot = (t - st) * 14;
    body = (
      <>
        <Bg id="g2a" c1="#0d121b" c2="#07090e" />
        <defs>
          <radialGradient id="glass" cx="0.42" cy="0.38" r="0.7">
            <stop offset="0" stopColor="#3a5a86" />
            <stop offset="0.55" stopColor="#0f1d33" />
            <stop offset="1" stopColor="#03060b" />
          </radialGradient>
          <filter id="ledglow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation={14} /></filter>
        </defs>
        <g transform={`translate(540,700) scale(${push}) translate(-540,-700)`}>
          <rect x={-40} y={470} width={1160} height={460} rx={60} fill="#171a21" />
          <rect x={-40} y={890} width={1160} height={60} fill="#e9eef4" opacity={0.9} />
          <circle cx={540} cy={690} r={180} fill="#22262f" />
          <circle cx={540} cy={690} r={150} fill="#0c0f14" stroke="#363b46" strokeWidth={6} />
          <g transform={`rotate(${rot} 540 690)`}>
            {Array.from({length: 12}).map((_, i) => (
              <line key={i} x1={540 + Math.cos(i * Math.PI / 6) * (iris + 6)} y1={690 + Math.sin(i * Math.PI / 6) * (iris + 6)}
                x2={540 + Math.cos(i * Math.PI / 6) * 128} y2={690 + Math.sin(i * Math.PI / 6) * 128} stroke="#2a303b" strokeWidth={4} />
            ))}
          </g>
          <circle cx={540} cy={690} r={128} fill="none" stroke="#2c3442" strokeWidth={4} />
          <circle cx={540} cy={690} r={iris} fill="url(#glass)" />
          <ellipse cx={515} cy={662} rx={iris * 0.32} ry={iris * 0.2} fill="#ffffff" opacity={0.35} transform="rotate(-30 515 662)" />
          <circle cx={800} cy={690} r={16} fill="#3a1e1e" />
          {led > 0 && <circle cx={800} cy={690} r={30} fill={RED} opacity={0.8 * led} filter="url(#ledglow)" />}
          <circle cx={800} cy={690} r={16} fill={RED} opacity={led} />
        </g>
        <Chip x={120} y={1000} text="WEBCAM" k={EASE.decel(r(wt(2, 'watching') + 0.12, 0.22))} />
      </>
    );
  } else if (id === 's2b') {
    // Round 2 (adds_beyond_words, pairs_mean): the reverse angle at the kitchen table. The webcam's amber
    // view cone holds the test taker; on "human" a light finds the empty chair beside the table, where no
    // person sits. Faceless on purpose (no face box, no face matching).
    // Round 3 (polish): solid silhouettes, no stray scan line; the table has legs and the empty chair stands on
    // the floor beside it, under its own light.
    const hk = wt(2, 'human') + 0.08;
    const spot = e(hk - 0.18, 0.3);
    const FL = 1100; // floor line
    body = (
      <>
        <Bg id="g2b" c1="#34485f" c2="#22324a" />
        <rect x={0} y={FL} width={W} height={H - FL} fill="#2a1f18" />
        <rect x={0} y={FL} width={W} height={10} fill="#3a2b20" />
        <rect x={130} y={360} width={260} height={300} fill="#0b1830" stroke="#3b2c22" strokeWidth={16} />
        <Mountains x={138} y={520} w={244} h={132} />
        <line x1={260} y1={360} x2={260} y2={660} stroke="#3b2c22" strokeWidth={9} />
        <defs>
          <linearGradient id="cone2b" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0" stopColor={AMBER} stopOpacity={0.1} />
            <stop offset="1" stopColor={AMBER} stopOpacity={0.34} />
          </linearGradient>
        </defs>
        <path d="M540 742 L405 380 L675 380 Z" fill="url(#cone2b)" />
        <path d="M335 928 C345 700 430 650 540 646 C650 650 735 700 745 928 Z" fill="#0d131c" />
        <rect x={510} y={600} width={60} height={60} fill="#0b1018" />
        <ellipse cx={540 + Math.sin(t * 1.4) * 4} cy={530} rx={100} ry={112} fill="#111823" />
        <path d="M440 520 C436 420 644 420 640 520 C610 468 470 468 440 520 Z" fill="#0c121b" />
        <rect x={250} y={930} width={500} height={170} fill="#0a0f17" opacity={0.55} />
        <rect x={190} y={862} width={620} height={30} rx={6} fill="#7a5638" />
        <rect x={190} y={890} width={620} height={40} fill="#5a3e2b" />
        <rect x={222} y={930} width={30} height={170} fill="#4e3626" />
        <rect x={748} y={930} width={30} height={170} fill="#4e3626" />
        <path d="M336 866 L744 866 L722 722 L358 722 Z" fill="#1b2029" stroke="#566075" strokeWidth={5} strokeLinejoin="round" />
        <circle cx={540} cy={742} r={8} fill="#0a0d12" />
        <circle cx={566} cy={742} r={6} fill={RED} />
        {spot > 0 && <path d={`M870 330 L990 330 L${930 + 170} ${FL + 10} L${930 - 170} ${FL + 10} Z`} fill="#f3ead8" opacity={0.1 * spot} />}
        {spot > 0 && <ellipse cx={930} cy={FL + 12} rx={150 * spot} ry={26 * spot} fill="#f3ead8" opacity={0.22} />}
        <g>
          <rect x={858} y={700} width={22} height={250} rx={5} fill="#7a5638" />
          <rect x={980} y={700} width={22} height={250} rx={5} fill="#7a5638" />
          <rect x={850} y={700} width={160} height={30} rx={8} fill="#8a6442" />
          <rect x={858} y={790} width={144} height={18} rx={5} fill="#7a5638" />
          <rect x={846} y={940} width={168} height={30} rx={8} fill="#8a6442" />
          <rect x={856} y={970} width={22} height={FL - 966} rx={5} fill="#6a4a30" />
          <rect x={982} y={970} width={22} height={FL - 966} rx={5} fill="#6a4a30" />
        </g>
      </>
    );
  } else if (id === 's3a') {
    const pk = wt(3, 'photo') + 0.1;
    const fl = t < pk - 0.077 ? 0 : Math.max(0, 1 - (t - pk) / 0.22) * (t < pk ? (t - pk + 0.077) / 0.077 : 1);
    const k = EASE.standard(r(pk, 0.2));
    const s = 0.86 * lerp(1, 0.8, k); // round 3: the frame starts below the tag
    body = (
      <>
        <Bg id="g3a" />
        <g transform={`translate(540,690) scale(${s}) translate(-540,-690)`}>
          {k > 0 && <rect x={70} y={270} width={940} height={840} fill={CREAM} />}
          <g style={{filter: `saturate(${1 - 0.7 * k})`}}>
            <rect x={100} y={300} width={880} height={780} fill="#3d4f66" />
            <rect x={620} y={360} width={300} height={300} fill="#284a72" stroke="#2a2018" strokeWidth={12} />
            <Mountains x={626} y={520} w={288} h={134} />
            <path d="M210 1080 C230 860 380 820 540 815 C700 820 850 860 870 1080 Z" fill="#202a38" />
            <rect x={505} y={740} width={70} height={90} fill="#1b2430" />
            <ellipse cx={540 + Math.sin(t * 2) * 4} cy={650} rx={110} ry={126} fill="#222c3a" />
            <path d="M432 640 C430 540 650 540 648 640 C620 580 460 580 432 640 Z" fill="#141b26" />
            <rect x={100} y={1000} width={880} height={80} fill="#6a5040" opacity={0.9} />
            <rect x={100} y={300} width={880} height={780} fill="#9fc3ff" opacity={0.08} />
          </g>
        </g>
        {fl > 0 && <rect x={0} y={0} width={W} height={H} fill="#ffffff" opacity={0.85 * fl} />}
      </>
    );
  } else if (id === 's3b' || id === 's4a') {
    const s3b0 = film.plan.beats[2].lines[0].shots[1].start_s;
    const off = -120 * (t - s3b0);
    const big = id === 's4a';
    const sc = big ? 1.55 : 1;
    const fx = (i: number) => 90 + i * 300 + off;
    const plant = backOut(r(wt(3, 'answer') - 0.08, 0.15));
    const rk = wt(4, 'still') + 0.12;
    const red = r(rk - 0.15, 0.15);
    const shake = big && red >= 1 ? Math.sin((t - rk) * 70) * 9 * Math.max(0, 1 - (t - rk) / 0.35) : 0;
    const cxFocus = big ? (fx(2) + fx(3) + 260) / 2 : 540;
    const frames = [];
    for (let i = -1; i < 8; i++) {
      const x = fx(i);
      if (x < -320 || x > 1100) continue;
      const birth = clamp01((x - 700) / 200);
      frames.push(
        <g key={i}>
          <Photo x={x} y={640} w={260} h={200} v={i} tint={i === 3 ? RED : undefined} tintK={i === 3 ? red : 0} />
          {birth > 0 && birth < 1 && <rect x={x} y={640} width={260} height={200} fill="#ffffff" opacity={0.5 * (1 - birth)} />}
        </g>,
      );
    }
    const holes = [];
    for (let i = -2; i < 26; i++) {
      const x = i * 50 + (((off % 50) + 50) % 50);
      holes.push(<rect key={`a${i}`} x={x} y={604} width={22} height={14} rx={3} fill={NAVY} />);
      holes.push(<rect key={`b${i}`} x={x} y={862} width={22} height={14} rx={3} fill={NAVY} />);
    }
    const b1 = fx(1) + 130, b2 = fx(2) + 130;
    const bk = EASE.decel(r(wt(3, 'thirty') - 0.1, 0.12));
    body = (
      <>
        <Bg id="g3b" />
        <g transform={`translate(${540 + shake},${big ? 800 : 740}) scale(${sc}) translate(${-cxFocus},-740)`}>
          <rect x={-400} y={590} width={2000} height={300} fill="#05080e" />
          {holes}
          {frames}
          {!big && bk > 0 && (
            <g opacity={bk}>
              <path d={`M${b1} 585 L${b1} 560 L${b2} 560 L${b2} 585`} fill="none" stroke={AMBER} strokeWidth={5} />
              <line x1={(b1 + b2) / 2} y1={560} x2={(b1 + b2) / 2} y2={545} stroke={AMBER} strokeWidth={5} />
            </g>
          )}
          {r(wt(3, 'answer') - 0.08, 0.15) > 0 && (
            <g transform={`translate(0,${(1 - Math.min(1, plant)) * -260})`}>
              <Flag x={fx(2) + 40} top={470} bottom={642} raise={1} color={AMBER} filled />
            </g>
          )}
          {red > 0 && (
            <g transform={`translate(0,${(1 - EASE.accel(red)) * -320})`}>
              <Flag x={fx(3) + 40} top={470} bottom={642} raise={1} color={RED} filled />
            </g>
          )}
        </g>
        {!big && <Chip x={120} y={960} text="STILLS, NOT VIDEO" k={backOut(r(wt(3, 'thirty') - 0.05, 0.22))} />}
        {!big && <Chip x={fx(2) + 150} y={440} text="WARNING" k={backOut(r(wt(3, 'answer') + 0.2, 0.22))} color={AMBER} />}
        {big && <Chip x={120} y={1040} text="AUTOMATIC FAILURE" k={backOut(r(wt(4, 'update') + 0.0, 0.1))} color="#ff6b57" size={48} />}
      </>
    );
  } else if (id === 's4b') {
    const turn = e(wt(4, 'person') - 0.2, 0.3);
    const draw = e(wt(4, 'review') - 0.33, 0.45);
    const onMon = backOut(r(wt(4, 'review') + 0.07, 0.25));
    const path = 'M265 512 C265 450 520 428 650 438 C760 448 790 480 790 530'; // round 3: flattened under the chip
    body = (
      <>
        <Bg id="g4b" />
        <defs>
          <mask id="loopmask">
            <path d={path} fill="none" stroke="#fff" strokeWidth={20} pathLength={1} strokeDasharray={`${draw} 1`} />
          </mask>
        </defs>
        <rect x={0} y={900} width={W} height={H} fill="#3b3f48" />
        <rect x={0} y={900} width={W} height={12} fill="#50555f" />
        <Photo x={110} y={520} w={310} h={240} v={3} tint={RED} tintK={1} />
        <Flag x={150} top={458} bottom={522} raise={1} color={RED} filled size={0.8} />
        <rect x={600} y={530} width={380} height={290} rx={12} fill="#1d222b" />
        <rect x={616} y={546} width={348} height={258} rx={4} fill="#d9e2ec" />
        {onMon > 0 && (
          <g transform={`translate(790,675) scale(${onMon}) translate(-790,-675)`}>
            <Photo x={665} y={580} w={250} h={192} v={3} tint={RED} tintK={1} />
          </g>
        )}
        <rect x={770} y={820} width={40} height={60} fill="#1d222b" />
        <rect x={720} y={876} width={140} height={18} rx={6} fill="#1d222b" />
        <path d={path} fill="none" stroke={AMBER} strokeWidth={8} strokeDasharray="4 22" strokeLinecap="round" mask="url(#loopmask)" />
        {draw > 0.95 && <path d="M772 508 L790 540 L808 508" fill="none" stroke={AMBER} strokeWidth={8} strokeLinecap="round" />}
        <g transform={`translate(${lerp(700, 760, turn) + Math.sin(t * 1.3) * 6},${935 + Math.sin(t * 2.6) * 7}) rotate(${lerp(-6, 6, turn) + Math.sin(t * 1.9) * 1.5})`}>
          <path d="M-190 300 C-180 120 -110 90 0 85 C110 90 180 120 190 300 Z" fill="#141c28" />
          <ellipse cx={lerp(-10, 14, turn)} cy={0} rx={74} ry={84} fill="#1a2330" />
          <path d="M-72 -12 C-72 -76 72 -76 72 -12 C54 -48 -54 -48 -72 -12 Z" fill="#0c121b" />
        </g>
        <Chip x={120} y={336} text="NEW IN AMENDMENT ONE" k={backOut(r(wt(4, 'disqualified') + 0.05, 0.22))} color={AMBER} size={48} />
      </>
    );
  } else if (id === 's5a' || id === 's5b') {
    // Round 2: a living field of test sessions, not a card. s5a cranes up off the reviewer's flagged
    // screen (the centre tile) until it is one laptop among many; s5b rolls the rows up the frame, every
    // screen flashing as its webcam photo is taken, and 9,645 lands whole above them.
    const big = id === 's5b';
    const cols = 12, rows = big ? 16 : 10, pitch = 70, x0 = 120;
    const scroll = big ? ((t - st) * 34) % pitch : 0;
    const y0 = big ? 740 - scroll : 430; // round 3: below the tag and the NOT TO SCALE chip
    const cA = 5, rA = 6;
    const crane = big ? 1 + 0.05 * EASE.inOut(u) : lerp(5.2, 1, EASE.inOut(clamp01((t - st) / 1.4)));
    const fx0 = x0 + cA * pitch + 35, fy0 = 430 + rA * pitch + 30;
    const tiles = [];
    for (let rI = 0; rI < rows; rI++) {
      for (let c = 0; c < cols; c++) {
        const x = x0 + c * pitch, y = y0 + rI * pitch;
        if (big && (y < 720 || y > 1050)) continue;
        const centre = !big && c === cA && rI === rA;
        const d = Math.abs(c - cA) + Math.abs(rI - rA);
        const on = big ? 1 : centre ? 1 : r(wt(5, 'counts') - 0.05 + d * 0.045, 0.16);
        const seed = (c * 37 + rI * 101) % 97;
        const ph = ((t * 1.6 + seed / 97 * 4) % 4);
        const flash = big ? Math.max(0, 1 - ph / 0.18) * (ph < 0.18 ? 1 : 0) : 0;
        tiles.push(
          <g key={`${rI}-${c}`} opacity={0.25 + 0.75 * on}>
            <rect x={x + 6} y={y + 4} width={58} height={40} rx={4} fill={on > 0.5 ? '#22303f' : '#1a2433'} stroke={on > 0.5 ? CREAM : MUTED} strokeWidth={3} />
            {on > 0.5 && <rect x={x + 10} y={y + 8} width={50} height={32} fill={centre ? '#5a2a2a' : '#3a4a5e'} />}
            {on > 0.5 && <circle cx={x + 35} cy={y + 20} r={6} fill="#141c28" />}
            {on > 0.5 && <path d={`M${x + 23} ${y + 40} C${x + 24} ${y + 28} ${x + 46} ${y + 28} ${x + 47} ${y + 40} Z`} fill="#141c28" />}
            <path d={`M${x} ${y + 46} L${x + 70} ${y + 46} L${x + 62} ${y + 54} L${x + 8} ${y + 54} Z`} fill={on > 0.5 ? AMBER : MUTED} />
            {flash > 0 && <rect x={x + 10} y={y + 8} width={50} height={32} fill="#ffffff" opacity={0.9 * flash} />}
          </g>,
        );
      }
    }
    const land = r(wt(5, 'five') + 0.05, 0.09);
    body = (
      <>
        <Bg id="g5" />
        <g transform={big ? `translate(540,820) scale(${crane}) translate(-540,-820)` : `translate(${fx0},${fy0}) scale(${crane}) translate(${-fx0},${-fy0})`}>{tiles}</g>
        {big && <rect x={0} y={200} width={W} height={350} fill={NAVY} opacity={0.0} />}
        {!big && <Chip x={120} y={336} text="NOT TO SCALE" k={EASE.decel(r(st + 0.9, 0.25))} size={48} />}
        {big && land > 0 && (
          <g transform={`translate(540,505) scale(${lerp(1.1, 1, EASE.decel(land))})`} opacity={clamp01(land * 2)}>
            <text x={0} y={0} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={196} fill={CREAM}>9,645</text>
            <text x={0} y={102} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={52} letterSpacing={4} fill={CREAM}>KNOWLEDGE TESTS</text>
          </g>
        )}
        {big && <rect x={0} y={1100} width={W} height={20} fill={NAVY} opacity={0} />}
        {big && <Chip x={540 - (7 * (50 * 0.62 + 2) + 68) / 2} y={630} text="IN 2026" k={backOut(r(wt(5, 'twenty') + 0.03, 0.22))} color={AMBER} />}
      </>
    );
  } else if (id === 's6a') {
    // The old deadline, close on a wall calendar: struck on "step", torn off its nail on "January".
    const strike = e(wt(6, 'step') + 0.06, 0.14);
    const tear = r(wt(6, 'january') - 0.05, 0.5);
    const fall = EASE.accel(tear);
    body = (
      <>
        <Bg id="g6a" c1="#2c3a4c" c2="#1c2735" />
        <rect x={0} y={1000} width={W} height={300} fill="#3b2c22" />
        <g transform="translate(0,100)">
        <circle cx={540} cy={262} r={12} fill="#8a8f98" />
        <g>
          <rect x={200} y={290} width={680} height={600} rx={20} fill={CREAM} />
          <rect x={200} y={290} width={680} height={120} rx={20} fill={RED} />
          <rect x={200} y={380} width={680} height={30} fill={RED} />
          <text x={540} y={378} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={72} letterSpacing={8} fill={CREAM}>JAN</text>
        </g>
        <g transform={`translate(${200 + fall * 60},${290 + fall * 900}) rotate(${fall * 24})`} opacity={1 - clamp01((tear - 0.75) * 4)}>
          <rect x={0} y={0} width={680} height={600} rx={20} fill="#efe5d0" stroke="#d8ccb4" strokeWidth={3} />
          <rect x={0} y={0} width={680} height={120} rx={20} fill="#9a3427" />
          <rect x={0} y={90} width={680} height={30} fill="#9a3427" />
          <text x={340} y={88} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={72} letterSpacing={8} fill={CREAM}>DEC</text>
          <text x={340} y={390} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={250} fill="#1a1a1a">29</text>
          <text x={340} y={510} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#4a4a4a">OLD BID DEADLINE</text>
          {strike > 0 && <line x1={60} y1={440} x2={60 + 560 * strike} y2={440 - 330 * strike} stroke={RED} strokeWidth={24} strokeLinecap="round" />}
        </g>
        </g>
      </>
    );
  } else if (id === 's6b') {
    // Payoff: the office wall. The calendar flips to JAN 4, 2027, sealed bids to run these tests travel into
    // the BIDS DUE box, the clock hand sweeps to two, over the strip and lowered flags of frame 0 (the loop).
    // Round 3 (clean lettering, moving_holds_one_focal): a quieter end board. Calendar flips to JAN 4 2027 on
    // "4th", BIDS DUE stamps in on "bids", 2 PM ALASKA TIME on "due", then one slow push on the board. The strip
    // and lowered flags of frame 0 hold still under it (the loop), and every letter sits clear of the poles.
    const flip = r(wt(6, '4th') + 0.08, 0.3);
    const sy = Math.abs(Math.cos(Math.PI * flip));
    const shownew = flip >= 0.5;
    const boxK = backOut(r(wt(6, 'bids') + 0.1, 0.22));
    const timeK = backOut(r(wt(6, 'due') + 0.05, 0.22));
    const push = 1 + 0.025 * EASE.inOut(u);
    body = (
      <>
        <Bg id="g6b" c1="#24334a" c2="#141f30" />
        <g transform={`translate(510,500) scale(${push}) translate(-510,-500)`}>
          <circle cx={275} cy={352} r={9} fill="#8a8f98" />
          <g transform={`translate(275,505) scale(1,${Math.max(0.03, sy)}) translate(-275,-505)`}>
            <rect x={140} y={364} width={270} height={290} rx={16} fill={CREAM} />
            <rect x={140} y={364} width={270} height={76} rx={16} fill={RED} />
            <rect x={140} y={416} width={270} height={24} fill={RED} />
            <text x={275} y={420} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={52} letterSpacing={6} fill={CREAM}>JAN</text>
            {shownew && (
              <g>
                <text x={275} y={572} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={140} fill="#1a1a1a">4</text>
                <text x={275} y={632} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={50} letterSpacing={2} fill="#7a2418">2027</text>
              </g>
            )}
          </g>
          <g opacity={clamp01(boxK * 1.4)} transform={`translate(0,${(1 - Math.min(1, boxK)) * 18})`}>
            <rect x={470} y={372} width={400} height={96} rx={12} fill={INK} stroke={CREAM} strokeWidth={4} />
            <text x={670} y={439} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={56} letterSpacing={2} fill={CREAM}>BIDS DUE</text>
          </g>
          <g opacity={clamp01(timeK * 1.4)} transform={`translate(0,${(1 - Math.min(1, timeK)) * 18})`}>
            <text x={670} y={578} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={104} fill={AMBER}>2 PM</text>
            <text x={670} y={636} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} letterSpacing={2} fill={AMBER}>ALASKA TIME</text>
          </g>
        </g>
        <Strip off={0} flags={0} />
      </>
    );
  }

  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      {body}
      <Tag />
      <Caption text={capText} k={capK} />
    </svg>
  );
};

export default V1Film;
