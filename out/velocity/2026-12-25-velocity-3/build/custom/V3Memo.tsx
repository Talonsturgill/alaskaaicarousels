import React from 'react';
import {EASE, clamp01, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';

// 2026-12-25-velocity-3. SOMBER: document only. Paper, type and red editor's ink; no person, no image.
// The footnote is cropped before its description of the conduct.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const RED = '#b3261e';
const INK = '#1e1d1b';
const PAPER = '#f4f1e9';
const DESK = '#16181c';
const MEMO = "'Liberation Serif', 'Times New Roman', serif";
const MONO = "'JetBrains Mono', monospace";

const ease = (x: number) => EASE.standard(clamp01(x));

const Page: React.FC<{x: number; y: number; w: number; h: number; r?: number; z?: number; children?: React.ReactNode; lift?: number}> = ({x, y, w, h, r = 0, children, lift = 0}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, transform: `rotate(${r}deg)`, transformOrigin: '50% 50%',
    background: `linear-gradient(170deg, #f8f6ef 0%, ${PAPER} 55%, #ebe7dc 100%)`,
    boxShadow: `0 ${18 + lift * 50}px ${40 + lift * 70}px rgba(0,0,0,${0.45 + lift * 0.15}), 0 3px 8px rgba(0,0,0,0.35)`}}>
    {children}
  </div>
);

const Ink: React.FC<{k: number; children: React.ReactNode; w?: number}> = ({k, children, w = 0.085}) => (
  <span style={{backgroundImage: `linear-gradient(${RED},${RED})`, backgroundRepeat: 'no-repeat',
    backgroundSize: `${k * 100}% ${w}em`, backgroundPosition: '0 96%', paddingBottom: '0.06em'}}>{children}</span>
);

const Wash: React.FC<{k: number; children: React.ReactNode}> = ({k, children}) => (
  <span style={{backgroundImage: 'linear-gradient(rgba(236,196,92,0.55),rgba(236,196,92,0.55))', backgroundRepeat: 'no-repeat',
    backgroundSize: `${k * 100}% 100%`, backgroundPosition: '0 0'}}>{children}</span>
);

const Box: React.FC<{k: number; children: React.ReactNode}> = ({k, children}) => (
  <span style={{position: 'relative', display: 'inline-block', whiteSpace: 'nowrap', margin: '0 16px 0 10px'}}>
    {children}
    <span style={{position: 'absolute', left: -10, right: -10, top: -4, bottom: -6, border: `4px solid ${RED}`, borderRadius: 6,
      clipPath: `inset(0 ${(1 - k) * 100}% 0 0)`}} />
  </span>
);

const Bracket: React.FC<{k: number; children: React.ReactNode}> = ({k, children}) => (
  <span style={{position: 'relative'}}>
    <span style={{color: RED, fontWeight: 700, opacity: k, marginRight: 4, display: 'inline-block', transform: `translateX(${(1 - k) * -40}px)`}}>[</span>
    {children}
    <span style={{color: RED, fontWeight: 700, opacity: k, marginLeft: 4, display: 'inline-block', transform: `translateX(${(1 - k) * 40}px)`}}>]</span>
  </span>
);

const Chip: React.FC<{x: number; y: number; k: number; children: React.ReactNode; size?: number; dark?: boolean}> = ({x, y, k, children, size = 46, dark = true}) => (
  <div style={{position: 'absolute', left: x, top: y + (1 - k) * 18, opacity: k, fontFamily: MONO, fontWeight: 700, fontSize: size,
    letterSpacing: 1, color: dark ? '#f4f1e9' : INK, background: dark ? 'rgba(22,24,28,0.92)' : 'rgba(244,241,233,0.95)',
    padding: '10px 20px', borderLeft: `8px solid ${RED}`, lineHeight: 1.15, maxWidth: 820}}>{children}</div>
);

const P9 = (k: {tail?: number; st?: number; lo?: number; tr?: number; wash?: number}, size: number) => (
  <div style={{fontFamily: MEMO, fontSize: size, lineHeight: 1.45, color: INK, textAlign: 'left'}}>
    <Wash k={k.wash || 0}>And if federal options prove unavailable,</Wash> the Department will coordinate with its{' '}
    <Ink k={k.st || 0}>state,</Ink> <Ink k={k.lo || 0}>local,</Ink> and <Ink k={k.tr || 0}>tribal partners</Ink> to ensure that
    justice is served in the appropriate forum.
  </div>
);

const Footnote: React.FC<{size: number; al: number; bx: number; fadeTail?: boolean}> = ({size, al, bx, fadeTail = true}) => (
  <div style={{fontFamily: MEMO, fontSize: size, lineHeight: 1.5, color: INK}}>
    <sup style={{fontSize: size * 0.62}}>7</sup> ... <i>See also, e.g.</i>, <i>United States v. Herrera</i>,{' '}
    <Box k={bx}>No. 3:24-cr-00091-SLG-KFR</Box> (<Ink k={al}>D. Alaska</Ink> June 24, 2026){' '}
    {fadeTail ? <span style={{WebkitMaskImage: 'linear-gradient(90deg, #000 0%, rgba(0,0,0,0.5) 45%, transparent 85%)', maskImage: 'linear-gradient(90deg, #000 0%, rgba(0,0,0,0.5) 45%, transparent 85%)'}}>(guilty plea by an Army soldier</span> : null}
  </div>
);

const V3Memo: React.FC<Props> = ({film, shot, frame}) => {
  const at = (line: string, word: string, off = 0) => resolveAt({line, word, offset_s: off}, film.timing as any);
  const from = shot.from;
  const dur = Math.max(1, shot.dur);
  const p = clamp01((frame - from) / dur);
  const pe = ease(p);
  // an action that lands on its word: starts b frames before, completes a frames after
  const on = (line: string, word: string, b = 4, a = 5, off = 0) => ease((frame - (at(line, word, off) - b)) / (a + b));
  const total = Math.round((((film as any).plan && (film as any).plan.length_s) || 32.23) * 30);
  const ph = ((frame / total) * 2) % 1; // two passes of window light across the film, same at frame 0 and the end
  const lightA = -70 + ph * 190;

  let world: React.ReactNode = null;
  let overlay: React.ReactNode = null;
  let camT = 'none';
  let camO = '540px 640px';
  const cam = (z0: number, z1: number, ox: number, oy: number, dx = 0, dy = 0) => {
    const z = z0 + (z1 - z0) * pe;
    camT = `translate(${dx * pe}px, ${dy * pe}px) scale(${z})`;
    camO = `${ox}px ${oy}px`;
  };
  const id = shot.shot_id;

  if (id === 's1a' || id === 's6b') {
    const first = id === 's1a';
    const settle = first ? ease(frame / 15) : 1;
    const al = first ? on('l1', 'alaska', 4, 6) : 1;
    const bx = first ? on('l1', 'case', 3, 7) : 1;
    const st = first ? 0 : on('l6', 'state', 3, 5);
    const lo = first ? 0 : on('l6', 'local', 3, 5);
    const tr = first ? 0 : on('l6', 'tribal', 3, 7);
    if (first) cam(1.0, 1.05, 540, 900); else camT = 'none';
    world = (
      <>
        <Page x={60} y={330} w={960} h={1400} r={-1.6}>
          <div style={{position: 'absolute', left: 70, top: 470, width: 260, height: 2, background: INK, opacity: 0.7}} />
          <div style={{position: 'absolute', left: 64, top: 492, width: 840}}>
            <Footnote size={42} al={al} bx={bx} />
          </div>
        </Page>
        <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `translate(0px, ${(1 - settle) * -26}px) rotate(${(1 - settle) * 0.6}deg)`}}>
          <Page x={40} y={-560} w={990} h={1330} r={1.1}>
            <div style={{position: 'absolute', left: 80, top: 905, width: 850}}>{P9({st, lo, tr}, 46)}</div>
          </Page>
        </div>
      </>
    );
  } else if (id === 's1b') {
    const open = on('l1', 'white', 6, 8);
    cam(1.1, 1.0, 540, 760);
    const n = 18;
    const sheets = [];
    for (let i = 0; i < n; i++) {
      const a = (-34 + (68 * i) / (n - 1)) * open;
      const isFn = i === 7;
      sheets.push(
        <div key={i} style={{position: 'absolute', left: 540 - 230, top: 1040 - 640, width: 460, height: 600, transformOrigin: '50% 100%',
          transform: `rotate(${a}deg)`, background: i % 2 ? '#f2efe6' : PAPER, boxShadow: '0 6px 18px rgba(0,0,0,0.35)', border: '1px solid rgba(0,0,0,0.06)'}}>
          {isFn ? <div style={{position: 'absolute', left: 40, top: -46, width: 64, height: 50, background: RED, opacity: on('l1', 'seven', 3, 6),
            color: '#fff', fontFamily: MONO, fontWeight: 700, fontSize: 34, textAlign: 'center', lineHeight: '50px'}}>7</div> : null}
          {i === n - 1 ? (
            <div style={{position: 'absolute', left: 34, top: 40, fontFamily: MEMO, fontSize: 19, lineHeight: 1.7, color: INK, fontWeight: 700}}>
              FROM: SUPER INTELLIGENCE FORCE<br />TO: HEADS OF FEDERAL AGENCIES
            </div>
          ) : null}
        </div>,
      );
    }
    world = <>{sheets}</>;
    overlay = (
      <>
        <Chip x={120} y={185} k={on('l1', 'memo', 2, 6)} size={60}>18 PAGES</Chip>
        <Chip x={560} y={1010} k={on('l1', 'seven', 2, 6)} size={48}>FOOTNOTE 7</Chip>
      </>
    );
  } else if (id === 's2a') {
    cam(1.0, 1.07, 520, 560);
    const stamp = on('l2', 'december', 3, 3);
    world = (
      <>
        <div style={{position: 'absolute', left: 90, top: 170, width: 900, height: 400, transform: 'rotate(-2.5deg)', background: '#e8e2d2',
          boxShadow: '0 16px 40px rgba(0,0,0,0.5)', padding: '34px 44px', boxSizing: 'border-box', fontFamily: MEMO, color: INK}}>
          <div style={{fontSize: 58, fontWeight: 700, letterSpacing: 3}}>GOVERNMENT EXECUTIVE</div>
          <div style={{height: 6, borderTop: `2px solid ${INK}`, borderBottom: `2px solid ${INK}`, margin: '14px 0 24px'}} />
          <div style={{fontSize: 44, fontStyle: 'italic', lineHeight: 1.35}}>"in a Tuesday memo to all agency heads"</div>
        </div>
        <div style={{position: 'absolute', left: 120, top: 640, width: 860, height: 420, transform: 'rotate(2.8deg)', background: '#ece7d9',
          boxShadow: '0 16px 40px rgba(0,0,0,0.5)', padding: '34px 44px', boxSizing: 'border-box', fontFamily: MEMO, color: INK}}>
          <div style={{fontSize: 52, fontWeight: 700, letterSpacing: 2}}>THE ASSOCIATED PRESS</div>
          <div style={{height: 6, borderTop: `2px solid ${INK}`, borderBottom: `2px solid ${INK}`, margin: '14px 0 22px'}} />
          <div style={{fontSize: 40, fontStyle: 'italic', lineHeight: 1.35}}>"took the unusual step Tuesday of laying out the suite of federal laws that already exists"</div>
        </div>
        <div style={{position: 'absolute', left: 330, top: 450, padding: '14px 30px', border: `7px solid ${RED}`, borderRadius: 8, color: RED,
          fontFamily: MONO, fontWeight: 800, fontSize: 70, letterSpacing: 4, opacity: 0.92 * stamp, transform: `rotate(-7deg) scale(${1.5 - 0.5 * stamp})`,
          transformOrigin: '50% 50%', background: 'rgba(244,241,233,0.35)'}}>DECEMBER 22ND</div>
      </>
    );
    overlay = <Chip x={120} y={1000} k={on('l2', 'second', 2, 6)} size={48}>THE MEMO PDF PRINTS NO DATE</Chip>;
  } else if (id === 's2b0') {
    cam(1.0, 1.0, 540, 640, -50, 0);
    const w = on('l2', 'agencies', 8, 4);
    world = (
      <Page x={-40} y={120} w={1200} h={1700} r={-0.6}>
        <div style={{position: 'absolute', left: 150, top: 330, fontFamily: MEMO, fontSize: 62, fontWeight: 700, color: INK, lineHeight: 1.9}}>
          FROM: SUPER INTELLIGENCE FORCE<br /><Wash k={w}>TO: HEADS OF FEDERAL AGENCIES</Wash>
        </div>
      </Page>
    );
  } else if (id === 's2b') {
    cam(1.0, 1.09, 540, 620);
    const u = on('l2', 'enforce', 4, 8);
    world = (
      <Page x={50} y={110} w={980} h={1500} r={0.5}>
        <div style={{position: 'absolute', left: 80, top: 80, fontFamily: MEMO, fontSize: 32, fontWeight: 700, color: INK, lineHeight: 1.8}}>
          FROM: SUPER INTELLIGENCE FORCE<br />TO: HEADS OF FEDERAL AGENCIES
        </div>
        <div style={{position: 'absolute', left: 80, top: 250, width: 820, height: 2, background: INK, opacity: 0.6}} />
        <div style={{position: 'absolute', left: 80, top: 360, width: 820, fontFamily: MEMO, fontSize: 46, lineHeight: 1.5, color: INK, display: 'flex'}}>
          <span style={{marginRight: 26}}>&#8226;</span>
          <span><Ink k={u} w={0.1}>Vigorously enforce existing federal law</Ink> to protect the American people and our way of life; to protect our
            critical infrastructure; to defend our national security; and to protect the federal government's information systems;</span>
        </div>
      </Page>
    );
  } else if (id === 's3a') {
    cam(0.96, 1.04, 540, 640);
    const d = on('l3', 'four', 7, 6);
    const cards = [0, 1, 2, 3].map((i) => {
      const y = 640 + (300 + i * 210 - 640) * d;
      const r = (1 - d) * (i * 3 - 4);
      return (
        <div key={i} style={{position: 'absolute', left: 540 - 300 + (1 - d) * i * 6, top: y - 100, width: 600, height: 200,
          transform: `rotate(${r}deg)`, background: i === 0 ? '#f7f4ec' : '#efebe1', boxShadow: '0 12px 28px rgba(0,0,0,0.45)',
          display: 'flex', alignItems: 'center', padding: '0 36px', boxSizing: 'border-box', zIndex: 4 - i}}>
          <div style={{fontFamily: MEMO, fontSize: 120, color: RED, width: 100}}>{i === 0 ? '1' : ''}</div>
          {i === 0 ? <div style={{fontFamily: MEMO, fontSize: 38, color: INK, lineHeight: 1.2, marginLeft: 20}}>Harms children<br />and families</div> : (
            <div style={{marginLeft: 20, display: 'flex', flexDirection: 'column', gap: 18}}>
              <div style={{width: 330, height: 3, background: 'rgba(30,29,27,0.18)'}} />
              <div style={{width: 250, height: 3, background: 'rgba(30,29,27,0.18)'}} />
            </div>
          )}
        </div>
      );
    });
    world = <>{cards.reverse()}</>;
    overlay = <Chip x={640} y={92} k={d} size={44}>1 OF 4</Chip>;
  } else if (id === 's3b') {
    cam(1.0, 1.06, 400, 520);
    const u = on('l3', 'harms', 4, 8);
    world = (
      <Page x={-30} y={140} w={1160} h={1500} r={-0.4}>
        <div style={{position: 'absolute', left: 140, top: 260, width: 860, fontFamily: MEMO, color: INK}}>
          <div style={{fontSize: 70, lineHeight: 1.3}}>1. <Ink k={u} w={0.09}>Harms children and families</Ink>,</div>
          <div style={{fontSize: 46, lineHeight: 1.5, marginTop: 20, opacity: 0.9}}>primarily addressed by the Federal Trade Commission, the Department of
            Justice, and the Federal Communications Commission.</div>
        </div>
      </Page>
    );
  } else if (id === 's4a') {
    cam(1.0, 1.07, 520, 560);
    const bx = on('l4', 'cites', 3, 8);
    world = (
      <Page x={-20} y={-300} w={1120} h={1500} r={0.4}>
        <div style={{position: 'absolute', left: 120, top: 640, width: 300, height: 2, background: INK, opacity: 0.7}} />
        <div style={{position: 'absolute', left: 110, top: 670, width: 880}}><Footnote size={50} al={1} bx={bx} fadeTail={false} /></div>
      </Page>
    );
    overlay = <Chip x={120} y={930} k={on('l4', 'footnote', 2, 6)} size={48}>DISTRICT OF ALASKA</Chip>;
  } else if (id === 's4b') {
    cam(1.0, 1.0, 540, 600, -70, 0);
    // a red rule reads along under the words as the voice says them, landing on Army
    const a0 = at('l4', 'guilty');
    const a1 = at('l4', 'soldier', 0.35);
    const u = ease((frame - a0) / Math.max(1, a1 - a0));
    world = (
      <Page x={-60} y={60} w={1260} h={1500} r={0.3}>
        <div style={{position: 'absolute', left: 150, top: 320, width: 960, fontFamily: MEMO, fontSize: 78, lineHeight: 1.45, color: INK}}>
          (D. Alaska June 24, 2026) (<Ink k={u} w={0.08}>guilty plea by an Army soldier</Ink>
        </div>
      </Page>
    );
    overlay = (
      <>
        <Chip x={120} y={800} k={on('l4', 'ai', 2, 6)} size={48}>THE MEMO SAYS SI TOOLS</Chip>
        <Chip x={120} y={960} k={1} size={40} dark={false}>REST OF FOOTNOTE CROPPED</Chip>
      </>
    );
  } else if (id === 's5a' || id === 's5b') {
    const low = id === 's5b';
    const b = low ? 1 : on('l5', 'no', 4, 7);
    const u = low ? on('l5', 'united', 4, 8) : 0;
    if (low) cam(1.0, 1.0, 540, 640, 0, -40); else cam(1.0, 1.07, 540, 600);
    const para = (
      <div style={{fontFamily: MEMO, fontSize: low ? 64 : 46, lineHeight: 1.55, color: INK}}>
        This memorandum is intended to improve the internal management of the Executive Branch and{' '}
        <Bracket k={b}>does not create any right or benefit</Bracket>, substantive or procedural, enforceable at law or in equity by any party{' '}
        <Ink k={u} w={0.09}>against the United States</Ink> ...
      </div>
    );
    world = low ? (
      <div style={{position: 'absolute', inset: 0, perspective: 1400}}>
        <div style={{position: 'absolute', left: -60, top: -260, width: 1200, height: 1700, transform: 'rotateX(24deg) rotateZ(-3deg)', transformOrigin: '50% 100%',
          background: PAPER, boxShadow: '0 30px 60px rgba(0,0,0,0.5)'}}>
          <div style={{position: 'absolute', left: 120, top: 440, width: 980}}>{para}</div>
        </div>
      </div>
    ) : (
      <Page x={60} y={150} w={960} h={1500} r={-0.8}>
        <div style={{position: 'absolute', left: 80, top: 200, width: 800}}>{para}</div>
      </Page>
    );
  } else if (id === 's5c') {
    cam(1.0, 1.0, 540, 640);
    const l = on('l5', 'states', 4, 18, 0.28);
    world = (
      <>
        <Page x={250} y={250} w={580} h={760} r={3}><div /></Page>
        <Page x={240} y={240} w={580} h={760} r={-2}>
          <div style={{position: 'absolute', left: 44, top: 380, width: 490}}>{P9({}, 21)}</div>
        </Page>
        <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920,
          transform: `translate(${l * 420}px, ${l * -520}px) rotate(${l * 14}deg) scale(${1 + l * 0.1})`, transformOrigin: '540px 620px'}}>
          <Page x={245} y={236} w={580} h={760} r={0.5} lift={l}>
            <div style={{position: 'absolute', left: 44, top: 120, width: 490, fontFamily: MEMO, fontSize: 21, lineHeight: 1.55, color: INK}}>
              This memorandum is intended to improve the internal management of the Executive Branch and{' '}
              <span style={{color: RED}}>[</span>does not create any right or benefit<span style={{color: RED}}>]</span>, substantive or
              procedural, enforceable at law or in equity by any party <Ink k={1}>against the United States</Ink> ...
            </div>
          </Page>
        </div>
      </>
    );
  } else if (id === 's6a') {
    cam(0.95, 1.02, 540, 560);
    const turn = ease((frame - from) / 10);
    const w = on('l6', 'unavailable', 14, 4);
    world = (
      <div style={{position: 'absolute', inset: 0, transform: `translate(${(1 - turn) * 160}px, 0px) rotate(${(1 - turn) * 4}deg)`, transformOrigin: '540px 640px'}}>
        <Page x={70} y={60} w={940} h={1300} r={0.8}>
          <div style={{position: 'absolute', left: 80, top: 330, width: 780}}>{P9({wash: w}, 46)}</div>
        </Page>
      </div>
    );
  }

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden',
      background: `radial-gradient(ellipse at 50% 34%, #2a2d33 0%, ${DESK} 62%, #0e0f12 100%)`}}>
      <div style={{position: 'absolute', inset: 0, transform: camT, transformOrigin: camO}}>{world}</div>
      <div style={{position: 'absolute', inset: 0, pointerEvents: 'none',
        background: `linear-gradient(112deg, rgba(0,0,0,0) ${lightA}%, rgba(255,238,205,0.10) ${lightA + 10}%, rgba(0,0,0,0) ${lightA + 20}%, rgba(0,0,0,0.16) ${lightA + 34}%, rgba(0,0,0,0) ${lightA + 48}%)`}} />
      <div style={{position: 'absolute', left: 120, top: 96, fontFamily: MONO, fontWeight: 700, fontSize: 30, letterSpacing: 2,
        color: '#e9c46a', background: 'rgba(22,24,28,0.85)', padding: '10px 16px', lineHeight: 1.15}}>MEMO TEXT RESET IN TYPE</div>
      {overlay}
    </div>
  );
};

export default V3Memo;
