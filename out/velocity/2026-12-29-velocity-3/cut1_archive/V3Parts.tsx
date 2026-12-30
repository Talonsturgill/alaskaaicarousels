import React from 'react';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';
import {C, MONO, SANS} from './V3Kit';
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

/** One on-screen label: real type, 48 px or larger, on a dark plate. */
export const Tag: React.FC<{x: number; y: number; text: string; size?: number; o?: number; color?: string; anchor?: 'start' | 'middle'; mono?: boolean; plate?: boolean; weight?: number}> = ({
  x, y, text, size = 52, o = 1, color = C.snow, anchor = 'start', mono = false, plate = true, weight = 700,
}) => {
  const cw = size * (mono ? 0.6 : 0.58);
  const wdt = text.length * cw + size * 0.7;
  const x0 = anchor === 'middle' ? x - wdt / 2 : x - size * 0.35;
  return (
    <g opacity={o}>
      {plate ? <rect x={x0} y={y - size * 0.98} width={wdt} height={size * 1.32} rx={8} fill="#08111A" opacity={0.82} /> : null}
      <text x={anchor === 'middle' ? x : x} y={y} textAnchor={anchor} fontFamily={mono ? MONO : SANS} fontSize={size} fontWeight={weight} fill={color} letterSpacing={mono ? 0 : 1}>
        {text}
      </text>
    </g>
  );
};

/** The night room every scene shares: a deep gradient and a soft light that breathes. */
export const Room: React.FC<{frame: number; id: string; warm?: boolean}> = ({frame, id, warm = false}) => (
  <>
    <defs>
      <linearGradient id={`bg-${id}`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={warm ? '#1B1A1F' : '#0B1620'} />
        <stop offset="1" stopColor={warm ? '#2A2218' : '#14283A'} />
      </linearGradient>
      <radialGradient id={`lamp-${id}`} cx="540" cy="620" r="700" gradientUnits="userSpaceOnUse">
        <stop offset="0" stopColor={warm ? '#5A4426' : '#284A64'} stopOpacity={0.55 + 0.08 * Math.sin(frame / 11)} />
        <stop offset="1" stopColor="#000" stopOpacity={0} />
      </radialGradient>
    </defs>
    <rect x={0} y={0} width={1080} height={1920} fill={`url(#bg-${id})`} />
    <rect x={0} y={0} width={1080} height={1920} fill={`url(#lamp-${id})`} />
    {Array.from({length: 150}).map((_, i) => {
      const r1 = ((i * 7919) % 1000) / 1000, r2 = ((i * 104729) % 1000) / 1000, r3 = ((i * 1299709) % 1000) / 1000;
      const sp = 1.4 + 2.2 * r3;
      const yy = ((r2 * 1920 + frame * sp) % 1980) - 30;
      const xx = r1 * 1080 + 26 * Math.sin(frame / 23 + i);
      return <circle key={`sn-${id}-${i}`} cx={xx} cy={yy} r={3 + 4 * r3} fill={warm ? '#F3D9A8' : '#E6F3FA'} opacity={0.18 + 0.3 * r2} />;
    })}
    <text x={540} y={196} textAnchor="middle" fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.dim} opacity={0.9} letterSpacing={6}>ILLUSTRATION</text>
  </>
);

const V3Parts: React.FC = () => null;
export default V3Parts;
