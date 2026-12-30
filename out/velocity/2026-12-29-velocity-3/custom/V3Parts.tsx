import React from 'react';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';
import {C, MONO, SANS, SAFE} from './V3Kit';
import {V3_BOX, V3_DOTS} from './V3Geo';

/** A forecaster: flat drawn figure, no face. nn = a neural net model (node-mesh head, ice coat). */
export const Forecaster: React.FC<{
  x: number; y: number; s?: number; nn?: boolean; card?: number; head?: number; walk?: number;
  bob?: number; tone?: string; id: string; cardFill?: number; seated?: boolean; point?: number; noCard?: boolean;
}> = ({x, y, s = 1, nn = false, card = 0, head = 0, walk = 0, bob = 0, tone, id, cardFill = 0, seated = false, point = 0, noCard = false}) => {
  const coat = tone || (nn ? C.coatNN : C.coat);
  const legA = Math.sin(walk) * 16;
  const armUp = card; // 0 arm down, 1 card held up
  const sh = -110; // shoulder y
  const handX = 34 + 10 * armUp + 70 * point;
  const handY = sh + 70 - 120 * armUp - 66 * point;
  return (
    <g transform={`translate(${x} ${y + bob}) scale(${s})`}>
      {/* legs */}
      {seated ? (
        <path d="M-14 -40 L-14 -6 L10 -6 M14 -40 L14 -6 L34 -6" stroke={C.ink} strokeWidth={13} strokeLinecap="round" fill="none" />
      ) : (
        <>
          <line x1={-10} y1={-46} x2={-10 + legA} y2={0} stroke={C.ink} strokeWidth={14} strokeLinecap="round" />
          <line x1={10} y1={-46} x2={10 - legA} y2={0} stroke={C.ink} strokeWidth={14} strokeLinecap="round" />
        </>
      )}
      {/* coat */}
      <path d={`M-32 ${sh} Q-40 -70 -36 -36 L36 -36 Q40 -70 32 ${sh} Q0 ${sh - 12} -32 ${sh} Z`} fill={coat} stroke={C.ink} strokeWidth={3} />
      <line x1={0} y1={sh + 4} x2={0} y2={-38} stroke={C.ink} strokeWidth={2} opacity={0.5} />
      {/* back arm */}
      <line x1={-28} y1={sh + 10} x2={-36} y2={sh + 72} stroke={coat} strokeWidth={14} strokeLinecap="round" />
      {/* head */}
      <g transform={`translate(0 ${sh - 34}) rotate(${head})`}>
        {nn ? (
          <>
            <polygon points="0,-30 26,-15 26,15 0,30 -26,15 -26,-15" fill="#17394B" stroke={C.ice} strokeWidth={3} />
            {[[-12, -10], [12, -10], [0, 0], [-12, 12], [12, 12]].map(([a, b], i) => (
              <circle key={i} cx={a} cy={b} r={4} fill={C.ice} />
            ))}
            <path d="M-12 -10 L0 0 L12 -10 M-12 12 L0 0 L12 12 M-12 -10 L-12 12 M12 -10 L12 12" stroke={C.ice} strokeWidth={1.5} opacity={0.8} />
          </>
        ) : (
          <>
            <circle cx={0} cy={0} r={27} fill={C.skin} stroke={C.ink} strokeWidth={3} />
            <path d="M-27 -4 Q-24 -30 0 -30 Q24 -30 27 -4 Q14 -16 -27 -4 Z" fill={C.ink} />
          </>
        )}
      </g>
      {/* front arm and the forecast card */}
      <line x1={26} y1={sh + 10} x2={handX} y2={handY} stroke={coat} strokeWidth={14} strokeLinecap="round" />
      {noCard ? <circle cx={handX} cy={handY} r={8} fill={C.skin} stroke={C.ink} strokeWidth={2} /> : null}
      <g transform={`translate(${handX + 4} ${handY - 46})`} opacity={noCard ? 0 : 1}>
        <rect x={0} y={0} width={58} height={74} rx={4} fill={C.paper} stroke={C.ink} strokeWidth={3} />
        <clipPath id={`cf-${id}`}><rect x={6} y={8} width={46} height={58} /></clipPath>
        <g clipPath={`url(#cf-${id})`}>
          {[0, 1, 2, 3].map((i) => (
            <rect key={i} x={9 + i * 11} y={62 - (14 + i * 9) * cardFill} width={7} height={(14 + i * 9) * cardFill} fill={nn ? '#3C8DB5' : '#B7853F'} />
          ))}
        </g>
      </g>
    </g>
  );
};

/** Alaska drawn from the kit's own outline, at x, y, width w, with illustrative quake dots and the test box. */
export const AkMap: React.FC<{x: number; y: number; w: number; frame: number; glow?: number; dots?: number; box?: number; id: string}> = ({
  x, y, w, frame, glow = 0, dots = 1, box = 1, id,
}) => {
  const s = w / 1000;
  const boxPts = V3_BOX.map(([lo, la]) => akProject(lo, la, {x, y, w}));
  return (
    <g>
      <path d={AK_GEO_PATH} transform={`translate(${x} ${y}) scale(${s})`} fill="#1D3446" stroke={C.ice} strokeWidth={2 / s} strokeOpacity={0.55} />
      {box > 0 ? (
        <polygon points={boxPts.map((p) => p.join(',')).join(' ')} fill="none" stroke={C.gold} strokeWidth={2.5} strokeDasharray="10 8" opacity={0.75 * box} />
      ) : null}
      <g opacity={dots}>
        {V3_DOTS.map(([lo, la, r], i) => {
          const [px, py] = akProject(lo, la, {x, y, w});
          const tw = 0.5 + 0.5 * Math.sin(frame / 7 + r * 40);
          const a = 0.28 + 0.3 * tw + 0.42 * glow;
          const rad = 3 + 2.5 * r + 3.5 * glow * (0.6 + 0.4 * tw);
          return <circle key={`${id}-${i}`} cx={px} cy={py} r={rad} fill={glow > 0.5 && r > 0.6 ? C.gold : C.ice} opacity={a} />;
        })}
      </g>
    </g>
  );
};

/** One on-screen label: real type, 48 px or larger, on a dark plate. The text is set to an exact length
 *  (textLength) and shifted to stay inside the safe box x 120 to 900, so no letter can leave it. */
export const Tag: React.FC<{x: number; y: number; text: string; size?: number; o?: number; color?: string; anchor?: 'start' | 'middle'; mono?: boolean; plate?: boolean; weight?: number; dy?: number}> = ({
  x, y, text, size = 52, o = 1, color = C.snow, anchor = 'start', mono = false, plate = true, weight = 700, dy = 0,
}) => {
  const wdt = text.length * size * (mono ? 0.6 : 0.62);
  let tx = anchor === 'middle' ? x - wdt / 2 : x;
  tx = Math.max(SAFE.x0 + 4, Math.min(tx, SAFE.x1 - 4 - wdt));
  const pad = size * 0.3;
  return (
    <g opacity={o} transform={dy ? `translate(0 ${dy})` : undefined}>
      {plate ? <rect x={tx - pad} y={y - size * 0.92} width={wdt + 2 * pad} height={size * 1.22} rx={8} fill="#08111A" opacity={0.84} /> : null}
      <text x={tx} y={y} textLength={wdt} lengthAdjust="spacingAndGlyphs" fontFamily={mono ? MONO : SANS} fontSize={size} fontWeight={weight} fill={color}>
        {text}
      </text>
    </g>
  );
};

/** A rubber stamp: the words are set to the border's inner width, so they never print past it. */
export const Stamp: React.FC<{cx: number; cy: number; rot: number; w: number; h: number; text: string; size: number; o: number; s: number; color?: string; plate?: boolean}> = ({
  cx, cy, rot, w, h, text, size, o, s, color = C.red, plate = true,
}) => (
  <g opacity={o} transform={`translate(${cx} ${cy}) rotate(${rot}) scale(${s})`}>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={10} fill={plate ? '#08111A' : 'none'} fillOpacity={0.8} stroke={color} strokeWidth={8} />
    <text x={-w / 2 + w * 0.07} y={size * 0.36} textLength={w * 0.86} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={size} fontWeight={800} fill={color}>
      {text}
    </text>
  </g>
);

/** The night sky every scene shares, a soft light that breathes, and the ILLUSTRATION tag inside the safe box. */
export const Room: React.FC<{frame: number; id: string; warm?: boolean; snow?: number}> = ({frame, id, warm = false, snow = 70}) => (
  <>
    <defs>
      <linearGradient id={`bg-${id}`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={warm ? '#1B1A1F' : '#0B1620'} />
        <stop offset="1" stopColor={warm ? '#2A2218' : '#14283A'} />
      </linearGradient>
      <radialGradient id={`lamp-${id}`} cx="510" cy="620" r="700" gradientUnits="userSpaceOnUse">
        <stop offset="0" stopColor={warm ? '#5A4426' : '#284A64'} stopOpacity={0.55 + 0.08 * Math.sin(frame / 11)} />
        <stop offset="1" stopColor="#000" stopOpacity={0} />
      </radialGradient>
    </defs>
    <rect x={0} y={0} width={1080} height={1920} fill={`url(#bg-${id})`} />
    <rect x={0} y={0} width={1080} height={1920} fill={`url(#lamp-${id})`} />
    {Array.from({length: snow}).map((_, i) => {
      const r1 = ((i * 7919) % 1000) / 1000, r2 = ((i * 104729) % 1000) / 1000, r3 = ((i * 1299709) % 1000) / 1000;
      const sp = 1.4 + 2.2 * r3;
      const yy = ((r2 * 1920 + frame * sp) % 1980) - 30;
      const xx = r1 * 1080 + 26 * Math.sin(frame / 23 + i);
      return <circle key={`sn-${id}-${i}`} cx={xx} cy={yy} r={2.5 + 3 * r3} fill={warm ? '#F3D9A8' : '#E6F3FA'} opacity={0.14 + 0.24 * r2} />;
    })}
  </>
);

/** The ILLUSTRATION tag, drawn last so nothing covers it: letters from about y 257 to 292, x 301 to 719. */
export const Illo: React.FC = () => (
  <g>
    <rect x={286} y={246} width={448} height={60} rx={10} fill="#08111A" opacity={0.7} />
    <text x={510} y={292} textAnchor="middle" textLength={400} lengthAdjust="spacingAndGlyphs" fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.dim}>ILLUSTRATION</text>
  </g>
);

/** A forecaster who holds a sign with both hands. Feet at (x, y). up 0 holds it at the chest, 1 high over the head.
 *  sign: card (forecast bars filling), down (red, a marker below the line), up (gold), none. */
export const Holder: React.FC<{
  x: number; y: number; s?: number; nn?: boolean; tone?: string; up?: number; sign?: 'card' | 'down' | 'up' | 'none';
  fill?: number; walk?: number; bob?: number; head?: number; seated?: boolean; id: string; lean?: number; red?: number;
}> = ({x, y, s = 1, nn = false, tone, up = 0, sign = 'card', fill = 1, walk = 0, bob = 0, head = 0, seated = false, id, lean = 0, red = 0}) => {
  const coat = tone || (nn ? C.coatNN : C.coat);
  const legA = Math.sin(walk) * 18;
  const hy = -70 - 135 * up;
  const sh = -110;
  const cardCol = nn ? '#3C8DB5' : '#B7853F';
  return (
    <g transform={`translate(${x} ${y + bob}) scale(${s}) rotate(${lean})`}>
      {seated ? (
        <path d="M-14 -40 L-14 -4 L12 -4 M14 -40 L14 -4 L36 -4" stroke={C.ink} strokeWidth={14} strokeLinecap="round" fill="none" />
      ) : (
        <>
          <line x1={-11} y1={-46} x2={-11 + legA} y2={0} stroke={C.ink} strokeWidth={15} strokeLinecap="round" />
          <line x1={11} y1={-46} x2={11 - legA} y2={0} stroke={C.ink} strokeWidth={15} strokeLinecap="round" />
          <ellipse cx={-11 + legA} cy={2} rx={13} ry={5} fill={C.ink} />
          <ellipse cx={11 - legA} cy={2} rx={13} ry={5} fill={C.ink} />
        </>
      )}
      <path d={`M-33 ${sh} Q-42 -70 -37 -36 L37 -36 Q42 -70 33 ${sh} Q0 ${sh - 12} -33 ${sh} Z`} fill={coat} stroke={C.ink} strokeWidth={3} />
      <line x1={0} y1={sh + 4} x2={0} y2={-38} stroke={C.ink} strokeWidth={2} opacity={0.5} />
      <g transform={`translate(0 ${sh - 34}) rotate(${head})`}>
        {nn ? (
          <>
            <polygon points="0,-30 26,-15 26,15 0,30 -26,15 -26,-15" fill="#17394B" stroke={C.ice} strokeWidth={3} />
            {[[-12, -10], [12, -10], [0, 0], [-12, 12], [12, 12]].map(([a, b], i) => <circle key={i} cx={a} cy={b} r={4} fill={C.ice} />)}
            <path d="M-12 -10 L0 0 L12 -10 M-12 12 L0 0 L12 12 M-12 -10 L-12 12 M12 -10 L12 12" stroke={C.ice} strokeWidth={1.5} opacity={0.8} />
          </>
        ) : (
          <>
            <circle cx={0} cy={0} r={27} fill={C.skin} stroke={C.ink} strokeWidth={3} />
            <path d="M-27 -4 Q-24 -30 0 -30 Q24 -30 27 -4 Q14 -16 -27 -4 Z" fill={C.ink} />
          </>
        )}
      </g>
      {/* both arms to the sign's lower corners */}
      <line x1={-27} y1={sh + 10} x2={-26} y2={hy} stroke={coat} strokeWidth={14} strokeLinecap="round" />
      <line x1={27} y1={sh + 10} x2={26} y2={hy} stroke={coat} strokeWidth={14} strokeLinecap="round" />
      {sign !== 'none' ? (
        <g transform={`translate(0 ${hy})`}>
          <rect x={-37} y={-62} width={74} height={66} rx={5} fill={sign === 'card' ? C.paper : sign === 'up' ? C.gold : C.red} stroke={C.ink} strokeWidth={3} />
          {sign === 'card' ? (
            <>
              <clipPath id={`cf-${id}`}><rect x={-30} y={-56} width={60} height={54} /></clipPath>
              <g clipPath={`url(#cf-${id})`}>
                {[0, 1, 2, 3].map((i) => (
                  <rect key={i} x={-28 + i * 15} y={-4 - (12 + i * 9) * fill} width={10} height={(12 + i * 9) * fill} fill={red > 0 ? C.red : cardCol} />
                ))}
              </g>
            </>
          ) : sign === 'down' ? (
            <path d="M-18 -42 L18 -42 L0 -12 Z" fill={C.paper} />
          ) : (
            <path d="M-18 -16 L18 -16 L0 -46 Z" fill={C.ink} />
          )}
          <circle cx={-26} cy={0} r={8} fill={C.skin} stroke={C.ink} strokeWidth={2} />
          <circle cx={26} cy={0} r={8} fill={C.skin} stroke={C.ink} strokeWidth={2} />
        </g>
      ) : null}
    </g>
  );
};

/** Ground that is a place: California's dry gold hills or Alaska's snow peaks and spruce, a surface the figures
 *  stand on (top at `top`), and the place name lettered on its front edge (letters y about 1063 to 1110). */
export const Ground: React.FC<{ak: boolean; frame: number; top?: number; label?: boolean; id: string; depth?: number}> = ({ak, frame, top = 960, id, depth = 100}) => {
  const surf = ak ? '#9ED0EA' : C.sand;
  const face = ak ? '#2E5A74' : '#7D5F38';
  const deep = ak ? '#14303F' : '#3A2A17';
  const hill = ak ? '#1F3B4E' : '#5B4426';
  const hill2 = ak ? '#2A4C62' : '#7A5B33';
  return (
    <g>
      <defs>
        <linearGradient id={`gf-${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={face} />
          <stop offset="0.35" stopColor={deep} />
          <stop offset="1" stopColor="#081018" />
        </linearGradient>
      </defs>
      {ak ? (
        <>
          <path d={`M0 ${top - 20} L90 ${top - 250} L170 ${top - 150} L300 ${top - 380} L420 ${top - 170} L520 ${top - 300} L640 ${top - 120} L780 ${top - 420} L930 ${top - 160} L1080 ${top - 300} L1080 ${top} L0 ${top} Z`} fill={hill} />
          <path d={`M245 ${top - 290} L300 ${top - 380} L352 ${top - 296} L322 ${top - 310} L300 ${top - 280} L276 ${top - 306} Z M735 ${top - 345} L780 ${top - 420} L826 ${top - 340} L800 ${top - 356} L780 ${top - 330} L758 ${top - 352} Z`} fill="#E8F3F8" opacity={0.9} />
          {Array.from({length: 14}).map((_, i) => {
            const tx = 20 + i * 78 + ((i * 37) % 30), th = 70 + ((i * 53) % 60);
            return <path key={i} d={`M${tx} ${top} L${tx + 18} ${top - th} L${tx + 36} ${top} Z`} fill="#10261F" />;
          })}
        </>
      ) : (
        <>
          <path d={`M0 ${top - 120} Q140 ${top - 260} 300 ${top - 170} Q430 ${top - 100} 560 ${top - 220} Q720 ${top - 330} 880 ${top - 180} Q980 ${top - 110} 1080 ${top - 190} L1080 ${top} L0 ${top} Z`} fill={hill} />
          <path d={`M0 ${top - 40} Q200 ${top - 140} 420 ${top - 70} Q620 ${top - 10} 820 ${top - 110} Q960 ${top - 160} 1080 ${top - 80} L1080 ${top} L0 ${top} Z`} fill={hill2} />
          {[[150, 60], [690, 75], [930, 55]].map(([tx, th], i) => (
            <g key={i}>
              <line x1={tx} y1={top - 30} x2={tx} y2={top - 30 - th} stroke="#3B2A14" strokeWidth={8} />
              <circle cx={tx} cy={top - 40 - th} r={th * 0.45} fill="#4C5A2A" />
            </g>
          ))}
        </>
      )}
      <path d={`M0 ${top} L1080 ${top} L1080 ${top + depth} L0 ${top + depth} Z`} fill={surf} />
      {[top + 0.3 * depth, top + 0.62 * depth, top + 0.88 * depth].map((yy, i) => (
        <line key={i} x1={0} y1={yy} x2={1080} y2={yy} stroke={face} strokeWidth={2} opacity={0.3} />
      ))}
      <rect x={0} y={top + depth} width={1080} height={1920 - top - depth} fill={`url(#gf-${id})`} />
      {[[220, top + 45, 0], [520, top + 70, 1.7], [820, top + 40, 3.1]].map(([cx, cy, ph], i) => {
        const t = ((frame / 30 + ph) % 2.2) / 2.2;
        return <ellipse key={i} cx={cx} cy={cy} rx={20 + 80 * t} ry={(20 + 80 * t) * 0.2} fill="none" stroke={ak ? '#F7FCFF' : '#FFF4DD'} strokeWidth={3} opacity={0.55 * (1 - t)} />;
      })}
    </g>
  );
};

/** The place name lettered on the ground's front edge, outside any camera push (letters y about 1063 to 1108). */
export const PlaceName: React.FC<{ak: boolean; o?: number}> = ({ak, o = 1}) => (
  <text x={ak ? 340 : 260} y={1108} opacity={o} textLength={ak ? 340 : 500} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={64} fontWeight={800} fill={ak ? '#D8EEF8' : '#F1D9AE'}>
    {ak ? 'ALASKA' : 'CALIFORNIA'}
  </text>
);


/** The paper's author, drawn without a likeness. Feet at (x, y), facing left. The pen hand reaches toward
 *  `target` (screen px) by k, and the pen's tip lands exactly on it at k = 1. */
export const Author: React.FC<{x: number; y: number; s: number; target: [number, number]; k: number; bob?: number; pen?: boolean; tool?: React.ReactNode}> = ({
  x, y, s, target, k, bob = 0, pen = true,
}) => {
  const coat = '#C8B79A';
  const yy = y + bob;
  const sx = x - 22 * s, sy = yy - 100 * s;               // front shoulder
  const rest: [number, number] = [x - 30 * s, yy - 36 * s];
  const penLen = pen ? 34 * s : 0;
  const dx = target[0] - sx, dy = target[1] - sy, d = Math.max(1, Math.hypot(dx, dy));
  const reachHand: [number, number] = [target[0] - (dx / d) * penLen, target[1] - (dy / d) * penLen];
  const hx = rest[0] + (reachHand[0] - rest[0]) * k, hy = rest[1] + (reachHand[1] - rest[1]) * k;
  const ex = (sx + hx) / 2 + 10 * s, ey = (sy + hy) / 2 + 22 * s;  // elbow, bent down
  const ux = hx - sx, uy = hy - sy, ud = Math.max(1, Math.hypot(ux, uy));
  const px = hx + (ux / ud) * penLen, py = hy + (uy / ud) * penLen;
  return (
    <g>
      <g transform={`translate(${x} ${yy}) scale(${s})`}>
        <line x1={-11} y1={-46} x2={-14} y2={0} stroke={C.ink} strokeWidth={15} strokeLinecap="round" />
        <line x1={11} y1={-46} x2={14} y2={0} stroke={C.ink} strokeWidth={15} strokeLinecap="round" />
        <ellipse cx={-20} cy={2} rx={14} ry={5} fill={C.ink} />
        <ellipse cx={8} cy={2} rx={14} ry={5} fill={C.ink} />
        <line x1={24} y1={-100} x2={30} y2={-40} stroke={coat} strokeWidth={14} strokeLinecap="round" />
        <path d="M-33 -110 Q-42 -70 -37 -36 L37 -36 Q42 -70 33 -110 Q0 -122 -33 -110 Z" fill={coat} stroke={C.ink} strokeWidth={3} />
        <g transform="translate(-4 -144)">
          <circle cx={0} cy={0} r={27} fill={C.skin} stroke={C.ink} strokeWidth={3} />
          <path d="M-29 4 Q-28 -30 0 -30 Q26 -30 24 -14 Q8 -20 -10 -12 Q-20 -6 -29 4 Z" fill="#5A4636" transform="scale(-1 1)" />
          <path d="M-27 -2 L-34 4 L-27 8" fill={C.skin} stroke={C.ink} strokeWidth={2} />
          <rect x={-26} y={-6} width={20} height={12} rx={4} fill="none" stroke={C.ink} strokeWidth={2.5} />
        </g>
      </g>
      <path d={`M${sx} ${sy} L${ex} ${ey} L${hx} ${hy}`} stroke={coat} strokeWidth={14 * s} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      {pen ? <line x1={hx} y1={hy} x2={px} y2={py} stroke="#E8C14A" strokeWidth={5 * s} strokeLinecap="round" /> : null}
      <circle cx={hx} cy={hy} r={8 * s} fill={C.skin} stroke={C.ink} strokeWidth={2} />
    </g>
  );
};

const V3Parts: React.FC = () => null;
export default V3Parts;
