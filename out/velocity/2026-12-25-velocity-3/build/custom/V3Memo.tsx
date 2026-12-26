import React from 'react';
import {EASE, clamp01, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';

// 2026-12-25-velocity-3. SOMBER: document only. Paper, type and red editor's ink; no person, no image.
// The footnote is cropped before its description of the conduct.
// Round 2: every line of type sits in x 150 to 870 and y 260 to 1110 (Reels safe area, captions below),
// and no type is under 48 px on screen.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const RED = '#b3261e';
const INK = '#1e1d1b';
const PAPER = '#f4f1e9';
const DESK = '#16181c';
const MEMO = "'Liberation Serif', 'Times New Roman', serif";
const MONO = "'JetBrains Mono', monospace";
const LX = 158; // left edge of type (round 3: 158, so rotated pages and serif overhangs still start at x 150 or more)
const TW = 720; // type column width, so type ends by x 870

const ease = (x: number) => EASE.standard(clamp01(x));

const Page: React.FC<{x: number; y: number; w: number; h: number; r?: number; children?: React.ReactNode; lift?: number}> = ({x, y, w, h, r = 0, children, lift = 0}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, transform: `rotate(${r}deg)`, transformOrigin: '50% 50%',
    background: `linear-gradient(170deg, #f8f6ef 0%, ${PAPER} 55%, #ebe7dc 100%)`,
    boxShadow: `0 ${18 + lift * 50}px ${40 + lift * 70}px rgba(0,0,0,${0.45 + lift * 0.15}), 0 3px 8px rgba(0,0,0,0.35)`}}>
    {children}
  </div>
);

// type placed in frame coordinates on a page that starts at (px, py)
const At: React.FC<{px: number; py: number; x: number; y: number; w?: number; children: React.ReactNode}> = ({px, py, x, y, w = TW, children}) => (
  <div style={{position: 'absolute', left: x - px, top: y - py, width: w}}>{children}</div>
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
  <span style={{position: 'relative', display: 'inline-block', whiteSpace: 'nowrap', margin: '0 12px 0 8px'}}>
    {children}
    <span style={{position: 'absolute', left: -8, right: -8, top: -2, bottom: -4, border: `4px solid ${RED}`, borderRadius: 6,
      clipPath: `inset(0 ${(1 - k) * 100}% 0 0)`}} />
  </span>
);

const Bracket: React.FC<{k: number; children: React.ReactNode}> = ({k, children}) => (
  <span>
    <span style={{color: RED, fontWeight: 700, opacity: k, marginRight: 4, display: 'inline-block', transform: `translateX(${(1 - k) * -30}px)`}}>[</span>
    {children}
    <span style={{color: RED, fontWeight: 700, opacity: k, marginLeft: 4, display: 'inline-block', transform: `translateX(${(1 - k) * 30}px)`}}>]</span>
  </span>
);

const Chip: React.FC<{x?: number; y: number; k: number; children: React.ReactNode; size?: number; dark?: boolean}> = ({x = LX, y, k, children, size = 48, dark = true}) => (
  <div style={{position: 'absolute', left: x, top: y + (1 - k) * 14, opacity: k, fontFamily: MONO, fontWeight: 700, fontSize: size,
    letterSpacing: 1, color: dark ? '#f4f1e9' : INK, background: dark ? 'rgba(22,24,28,0.92)' : 'rgba(244,241,233,0.95)',
    padding: '8px 18px', borderLeft: `8px solid ${RED}`, lineHeight: 1.15, maxWidth: 912 - x - 44, boxSizing: 'content-box'}}>{children}</div>
);

const P9 = (k: {st?: number; lo?: number; tr?: number; wash?: number}) => (
  <div style={{fontFamily: MEMO, fontSize: 54, lineHeight: 1.42, color: INK}}>
    <Wash k={k.wash || 0}>And if federal options prove unavailable,</Wash> the Department will coordinate with its{' '}
    <Ink k={k.st || 0}>state,</Ink> <Ink k={k.lo || 0}>local,</Ink> and <Ink k={k.tr || 0}>tribal partners</Ink> to ensure that
    justice is served in the appropriate forum.
  </div>
);

// page nine, set the same way in s5c (under the lifted page), s6a and s6b
const P9Page: React.FC<{k: {st?: number; lo?: number; tr?: number; wash?: number}}> = ({k}) => (
  <Page x={80} y={170} w={920} h={1580} r={0.4}>
    <div style={{position: 'absolute', left: LX - 80, top: 300 - 170, width: 220, height: 3, background: INK, opacity: 0.35}} />
    <At px={80} py={170} x={LX} y={360}>{P9(k)}</At>
  </Page>
);

const Citation: React.FC<{size: number; al: number; bx: number; fadeTail?: boolean}> = ({size, al, bx, fadeTail = true}) => (
  <div style={{fontFamily: MEMO, fontSize: size, lineHeight: 1.5, color: INK}}>
    <i>See also, e.g.</i>, <i>United States v. Herrera</i>,{' '}
    <Box k={bx}>No. 3:24-cr-00091-SLG-KFR</Box> (<Ink k={al}>D. Alaska</Ink> June 24, 2026){' '}
    {fadeTail ? <span style={{WebkitMaskImage: 'linear-gradient(90deg, #000 0%, rgba(0,0,0,0.45) 45%, transparent 90%)', maskImage: 'linear-gradient(90deg, #000 0%, rgba(0,0,0,0.45) 45%, transparent 90%)'}}>(guilty plea by an Army soldier</span> : null}
  </div>
);

// the hook page: footnote 7 of the memo. Frame 0 and the last frame.
const FnPage: React.FC<{al: number; bx: number}> = ({al, bx}) => (
  <Page x={70} y={170} w={940} h={1580} r={-0.4}>
    <At px={70} py={170} x={LX} y={262} w={200}>
      <div style={{fontFamily: MEMO, fontSize: 230, lineHeight: 1, color: RED, fontWeight: 700}}>7</div>
    </At>
    <At px={70} py={170} x={330} y={300} w={540}>
      <div style={{fontFamily: MONO, fontSize: 50, fontWeight: 700, color: INK, lineHeight: 1.3, letterSpacing: 1}}>FOOTNOTE 7<br />WHITE HOUSE MEMO</div>
    </At>
    <div style={{position: 'absolute', left: LX - 70, top: 545 - 170, width: 300, height: 3, background: INK, opacity: 0.7}} />
    <At px={70} py={170} x={LX} y={575}><Citation size={56} al={al} bx={bx} /></At>
  </Page>
);

const V3Memo: React.FC<Props> = ({film, shot, frame}) => {
  const at = (line: string, word: string, off = 0) => resolveAt({line, word, offset_s: off}, film.timing as any);
  const from = shot.from;
  const dur = Math.max(1, shot.dur);
  const p = clamp01((frame - from) / dur);
  const pe = ease(p);
  // an action that lands on its word: starts b frames before, completes a frames after
  const on = (line: string, word: string, b = 4, a = 5, off = 0) => ease((frame - (at(line, word, off) - b)) / (a + b));
  const total = Math.round((((film as any).plan && (film as any).plan.length_s) || 33.7) * 30);
  // round 3: one repeating band of window light that slides exactly one period over the film, so the light is
  // still moving on the last frame and the last frame flows into frame 0
  const LP = 3270; // px along the 112 degree gradient line
  const lightO = (frame / total) * LP - LP - 600;

  let world: React.ReactNode = null;
  let overlay: React.ReactNode = null;
  let camT = 'none';
  let camO = '540px 640px';
  const cam = (z0: number, z1: number, ox: number, oy: number, dx = 0, dy = 0) => {
    const z = z0 + (z1 - z0) * pe;
    camT = `translate(${dx * pe}px, ${dy * pe}px) scale(${z})`;
    // round 3 (T4): every push scales about the type's left edge, so no line starts left of x 150
    camO = `${LX}px ${oy}px`;
    void ox;
  };
  const id = shot.shot_id;

  if (id === 's1a') {
    const al = on('l1', 'alaska', 4, 6);
    const bx = on('l1', 'case', 3, 7);
    cam(1.0, 1.03, 540, 640);
    world = <FnPage al={al} bx={bx} />;
  } else if (id === 's6b') {
    const st = on('l6', 'state', 3, 5);
    const lo = on('l6', 'local', 3, 5);
    const tr = on('l6', 'tribal', 3, 7);
    // after "partners" the page nine sheet is drawn off to the left, uncovering the frame 0 footnote page
    const lift = ease((frame - (at('l6', 'partners') + 12)) / 26);
    // the camera eases back over the whole hold and lands on the frame 0 framing
    // round 3: a linear ease back, so the camera is still moving on the last frame and lands on frame 0's framing
    const z = 1.04 - 0.04 * p;
    camT = `scale(${z})`;
    camO = `${LX}px 640px`;
    world = (
      <>
        <FnPage al={1} bx={1} />
        <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920,
          transform: `translate(${-1250 * lift}px, ${-40 * lift}px) rotate(${-7 * lift}deg)`, transformOrigin: '540px 1500px'}}>
          <div style={{position: 'absolute', inset: 0}}>
            <Page x={80} y={170} w={920} h={1580} r={0.4} lift={lift}>
              <div style={{position: 'absolute', left: LX - 80, top: 300 - 170, width: 220, height: 3, background: INK, opacity: 0.35}} />
              <At px={80} py={170} x={LX} y={360}>{P9({st, lo, tr, wash: 1})}</At>
            </Page>
          </div>
        </div>
      </>
    );
  } else if (id === 's1b') {
    const open = on('l1', 'white', 6, 8);
    cam(1.08, 1.0, 540, 700);
    const n = 18;
    const sheets = [];
    for (let i = 0; i < n; i++) {
      const a = (-32 + (64 * i) / (n - 1)) * open;
      const isFn = i === 7;
      sheets.push(
        <div key={i} style={{position: 'absolute', left: 540 - 220, top: 930 - 580, width: 440, height: 580, transformOrigin: '50% 100%',
          transform: `rotate(${a}deg)`, background: i % 2 ? '#f2efe6' : PAPER, boxShadow: '0 6px 18px rgba(0,0,0,0.35)', border: '1px solid rgba(0,0,0,0.06)'}}>
          {isFn ? <div style={{position: 'absolute', left: 40, top: -58, width: 78, height: 62, background: RED, opacity: on('l1', 'seven', 3, 6),
            color: '#fff', fontFamily: MONO, fontWeight: 700, fontSize: 52, textAlign: 'center', lineHeight: '62px'}}>7</div> : null}
          {i === n - 1 ? (
            <div style={{position: 'absolute', left: 40, top: 50, display: 'flex', flexDirection: 'column', gap: 26}}>
              {[300, 340, 0, 360, 360, 330, 360, 250, 0, 360, 300].map((w, j) => (
                <div key={j} style={{width: w, height: w ? 6 : 10, background: 'rgba(30,29,27,0.22)'}} />
              ))}
            </div>
          ) : null}
        </div>,
      );
    }
    world = <>{sheets}</>;
    overlay = (
      <>
        <Chip y={270} k={on('l1', 'memo', 2, 6)} size={60}>18 PAGES</Chip>
        <Chip y={985} k={on('l1', 'seven', 2, 6)}>FOOTNOTE 7</Chip>
      </>
    );
  } else if (id === 's2a') {
    cam(1.0, 1.04, 520, 640);
    const stamp = on('l2', 'december', 3, 3);
    world = (
      <>
        <div style={{position: 'absolute', left: LX, top: 262, width: TW, transform: 'rotate(-1.2deg)', background: '#e8e2d2',
          boxShadow: '0 16px 40px rgba(0,0,0,0.5)', padding: '28px 30px', boxSizing: 'border-box', fontFamily: MEMO, color: INK}}>
          <div style={{fontSize: 50, fontWeight: 700}}>GOVERNMENT EXECUTIVE</div>
          <div style={{height: 6, borderTop: `2px solid ${INK}`, borderBottom: `2px solid ${INK}`, margin: '12px 0 18px'}} />
          <div style={{fontSize: 48, fontStyle: 'italic', lineHeight: 1.3}}>"in a Tuesday memo to all agency heads"</div>
        </div>
        <div style={{position: 'absolute', left: LX, top: 655, width: TW, transform: 'rotate(1.3deg)', background: '#ece7d9',
          boxShadow: '0 16px 40px rgba(0,0,0,0.5)', padding: '28px 30px', boxSizing: 'border-box', fontFamily: MEMO, color: INK}}>
          <div style={{fontSize: 50, fontWeight: 700}}>THE ASSOCIATED PRESS</div>
          <div style={{height: 6, borderTop: `2px solid ${INK}`, borderBottom: `2px solid ${INK}`, margin: '12px 0 18px'}} />
          <div style={{fontSize: 48, fontStyle: 'italic', lineHeight: 1.3}}>"took the unusual step Tuesday of laying out the suite of federal laws that already exists"</div>
        </div>
        <div style={{position: 'absolute', left: 240, top: 548, padding: '8px 26px', border: `7px solid ${RED}`, borderRadius: 8, color: RED,
          fontFamily: MONO, fontWeight: 800, fontSize: 60, letterSpacing: 3, lineHeight: 1.1, opacity: 0.92 * stamp, transform: `rotate(-6deg) scale(${1.08 - 0.08 * stamp})`,
          transformOrigin: '50% 50%', background: 'rgba(244,241,233,0.55)'}}>DECEMBER 22ND</div>
      </>
    );
    overlay = <Chip y={1000} k={on('l2', 'second', 2, 6)}>THE MEMO PDF PRINTS NO DATE</Chip>;
  } else if (id === 's2b0') {
    cam(1.0, 1.0, 540, 640, -30, 0);
    const w = on('l2', 'agencies', 8, 4);
    world = (
      <Page x={110} y={150} w={920} h={1650} r={-0.4}>
        <At px={110} py={150} x={LX + 30} y={330} w={TW - 30}>
          <div style={{fontFamily: MEMO, fontSize: 56, fontWeight: 700, color: INK, lineHeight: 1.45}}>
            FROM: SUPER<br />INTELLIGENCE FORCE<br /><br /><Wash k={w}>TO: HEADS OF</Wash><br /><Wash k={w}>FEDERAL AGENCIES</Wash>
          </div>
        </At>
      </Page>
    );
  } else if (id === 's2b') {
    cam(1.0, 1.04, 540, 620);
    const u = on('l2', 'enforce', 4, 8);
    world = (
      <Page x={80} y={150} w={920} h={1600} r={0.4}>
        <At px={80} py={150} x={LX} y={430}>
          <div style={{fontFamily: MEMO, fontSize: 52, lineHeight: 1.42, color: INK}}>
            &#8226; <Ink k={u} w={0.1}>Vigorously enforce existing federal law</Ink> to protect the American people and our way of life; to protect our
            critical infrastructure; to defend our national security;
          </div>
        </At>
      </Page>
    );
    overlay = <Chip y={262} k={ease((frame - from - 6) / 8)}>MEMO TEXT RESET IN TYPE</Chip>;
  } else if (id === 's3a') {
    cam(1.0, 1.04, 540, 700);
    const d = on('l3', 'four', 7, 6);
    const cards = [0, 1, 2, 3].map((i) => {
      const y = 700 + (450 + i * 185 - 700) * d;
      const r = (1 - d) * (i * 3 - 4);
      return (
        <div key={i} style={{position: 'absolute', left: 540 - 320 + (1 - d) * i * 6, top: y - 85, width: 640, height: 170,
          transform: `rotate(${r}deg)`, background: i === 0 ? '#f7f4ec' : '#efebe1', boxShadow: '0 12px 28px rgba(0,0,0,0.45)',
          display: 'flex', alignItems: 'center', padding: '0 30px', boxSizing: 'border-box', zIndex: 4 - i}}>
          <div style={{fontFamily: MEMO, fontSize: 120, color: RED, width: 90, lineHeight: 1}}>{i === 0 ? '1' : ''}</div>
          {i === 0 ? <div style={{fontFamily: MEMO, fontSize: 50, color: INK, lineHeight: 1.15, marginLeft: 16}}>Harms children<br />and families</div> : (
            <div style={{marginLeft: 16, display: 'flex', flexDirection: 'column', gap: 22}}>
              <div style={{width: 360, height: 6, background: 'rgba(30,29,27,0.18)'}} />
              <div style={{width: 270, height: 6, background: 'rgba(30,29,27,0.18)'}} />
            </div>
          )}
        </div>
      );
    });
    world = <>{cards.reverse()}</>;
    overlay = <Chip y={262} k={d}>1 OF 4</Chip>;
  } else if (id === 's3b') {
    cam(1.0, 1.04, 540, 600);
    const u = on('l3', 'harms', 4, 8);
    world = (
      <Page x={80} y={150} w={920} h={1600} r={-0.3}>
        <At px={80} py={150} x={LX} y={320}>
          <div style={{fontFamily: MEMO, color: INK}}>
            <div style={{fontSize: 70, lineHeight: 1.3}}>1. <Ink k={u} w={0.09}>Harms children and families</Ink>,</div>
            <div style={{fontSize: 50, lineHeight: 1.45, marginTop: 22, opacity: 0.92}}>primarily addressed by the Federal Trade Commission, the Department of
              Justice, and the Federal Communications Commission.</div>
          </div>
        </At>
      </Page>
    );
  } else if (id === 's4a') {
    cam(1.0, 1.04, 540, 600);
    const bx = on('l4', 'cites', 3, 8);
    world = (
      <Page x={80} y={220} w={920} h={1000} r={0.3}>
        <div style={{position: 'absolute', left: LX - 80, top: 360 - 220, width: 300, height: 3, background: INK, opacity: 0.7}} />
        <At px={80} py={220} x={LX} y={330 + 50}>
          <div style={{fontFamily: MEMO, fontSize: 56, color: RED, fontWeight: 700, lineHeight: 1, marginBottom: 18}}>7</div>
          <Citation size={56} al={1} bx={bx} fadeTail={false} />
        </At>
      </Page>
    );
    overlay = <Chip y={985} k={on('l4', 'footnote', 2, 6)}>DISTRICT OF ALASKA</Chip>;
  } else if (id === 's4b') {
    cam(1.0, 1.0, 540, 600, -25, 0);
    // a red rule reads along under the words as the voice says them, landing on Army
    const a0 = at('l4', 'guilty');
    const a1 = at('l4', 'soldier', 0.35);
    const u = ease((frame - a0) / Math.max(1, a1 - a0));
    world = (
      <Page x={105} y={150} w={920} h={1600} r={0.3}>
        <At px={105} py={150} x={LX + 25} y={330} w={TW - 25}>
          <div style={{fontFamily: MEMO, fontSize: 76, lineHeight: 1.4, color: INK}}>
            (D. Alaska June 24, 2026) (<Ink k={u} w={0.08}>guilty plea by an Army soldier</Ink>
          </div>
        </At>
      </Page>
    );
    overlay = <Chip y={985} k={on('l4', 'ai', 2, 6)}>THE MEMO SAYS SI TOOLS</Chip>;
  } else if (id === 's5a') {
    cam(1.0, 1.04, 540, 600);
    const b = on('l5', 'no', 4, 7);
    world = (
      <Page x={80} y={200} w={920} h={1060} r={-0.5}>
        <At px={80} py={200} x={LX} y={320}>
          <div style={{fontFamily: MEMO, fontSize: 52, lineHeight: 1.42, color: INK}}>
            This memorandum is intended to improve the internal management of the Executive Branch and{' '}
            <Bracket k={b}>does not create any right or benefit</Bracket>, substantive or procedural, enforceable at law or in equity by any party
            against the United States ...
          </div>
        </At>
      </Page>
    );
  } else if (id === 's5b') {
    cam(1.0, 1.0, 540, 640, 0, -30);
    const u = on('l5', 'united', 4, 8);
    world = (
      <div style={{position: 'absolute', inset: 0, perspective: 1500}}>
        <div style={{position: 'absolute', left: 80, top: 100, width: 920, height: 1700, transform: 'rotateX(9deg) rotateZ(-2deg)', transformOrigin: '50% 100%',
          background: PAPER, boxShadow: '0 30px 60px rgba(0,0,0,0.5)'}}>
          <At px={80} py={100} x={LX + 10} y={380} w={690}>
            <div style={{fontFamily: MEMO, fontSize: 72, lineHeight: 1.4, color: INK}}>
              substantive or procedural, enforceable at law or in equity by any party <Ink k={u} w={0.09}>against the United States</Ink> ...
            </div>
          </At>
        </div>
      </div>
    );
  } else if (id === 's5c') {
    cam(1.0, 1.03, 540, 640);
    const l = on('l5', 'states', 4, 18, 0.28);
    world = (
      <>
        <P9Page k={{}} />
        <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920,
          transform: `translate(${-1250 * l}px, ${-30 * l}px) rotate(${-6 * l}deg)`, transformOrigin: '540px 1500px'}}>
          <Page x={80} y={160} w={920} h={1600} r={-0.6} lift={l}>
            <At px={80} py={160} x={LX} y={360}>
              <div style={{fontFamily: MEMO, fontSize: 60, lineHeight: 1.42, color: INK}}>
                <span style={{color: RED, fontWeight: 700}}>[</span>does not create any right or benefit<span style={{color: RED, fontWeight: 700}}>]</span>, substantive or
                procedural, enforceable at law or in equity by any party <Ink k={1} w={0.09}>against the United States</Ink> ...
              </div>
            </At>
          </Page>
        </div>
      </>
    );
  } else if (id === 's6a') {
    cam(1.0, 1.035, 540, 640);
    const turn = ease((frame - from) / 10);
    const w = on('l6', 'unavailable', 14, 4);
    world = (
      <div style={{position: 'absolute', inset: 0, transform: `translate(0px, ${(1 - turn) * 120}px)`}}>
        <P9Page k={{wash: w}} />
      </div>
    );
  }

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden',
      background: `radial-gradient(ellipse at 50% 34%, #2a2d33 0%, ${DESK} 62%, #0e0f12 100%)`}}>
      <div style={{position: 'absolute', inset: 0, transform: camT, transformOrigin: camO}}>{world}</div>
      <div style={{position: 'absolute', inset: 0, pointerEvents: 'none',
        background: `repeating-linear-gradient(112deg, rgba(0,0,0,0) ${lightO}px, rgba(255,238,205,0.12) ${lightO + 172}px, rgba(0,0,0,0) ${lightO + 344}px, rgba(0,0,0,0.16) ${lightO + 585}px, rgba(0,0,0,0) ${lightO + 825}px, rgba(0,0,0,0) ${lightO + LP}px)`}} />
      {overlay}
    </div>
  );
};

export default V3Memo;
