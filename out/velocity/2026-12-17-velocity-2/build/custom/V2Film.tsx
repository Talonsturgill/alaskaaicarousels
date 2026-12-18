import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const SANS = "Inter, 'Helvetica Neue', Arial, sans-serif";
const TABLE = '#17222e';
const TABLE2 = '#1d2a38';
const PAPER = '#efe7d4';
const MANILA = '#d6b06a';
const MANILA_D = '#b98f45';
const INK = '#1e2328';
const RED = '#b7352b';
const GOLD = '#d9a93f';
const NAVY = '#24406a';
const CASH = '#7d9a78';

// gazetteer (assets/geo/ak-gazetteer.json, GNIS): Houston 1416613, Anchorage
const HOUSTON: [number, number] = [-149.8180556, 61.6302778];
const ANCHORAGE: [number, number] = [-149.9002778, 61.2180556];

const Table: React.FC<{tone?: string}> = ({tone = TABLE}) => (
  <g>
    <rect x={-400} y={-400} width={W + 800} height={H + 800} fill={tone} />
    {Array.from({length: 22}).map((_, i) => (
      <line key={i} x1={-400} x2={W + 400} y1={-300 + i * 120 + (i % 3) * 17} y2={-290 + i * 120 + (i % 3) * 17}
        stroke="#ffffff" strokeOpacity={0.025} strokeWidth={3} />
    ))}
  </g>
);

const Folder: React.FC<{x: number; y: number; w: number; h: number; label?: string; open?: number; color?: string; dark?: string; ink?: string; sub?: string}> =
  ({x, y, w, h, label = 'AIDEA', open = 0, color = MANILA, dark = MANILA_D, ink = INK, sub}) => (
  <g>
    <rect x={x + 10} y={y + 14} width={w} height={h} rx={10} fill="#000" opacity={0.35} />
    <path d={`M${x} ${y + 30} L${x} ${y - 10} Q${x} ${y - 24} ${x + 14} ${y - 24} L${x + 220} ${y - 24} L${x + 250} ${y} L${x + w} ${y} L${x + w} ${y + h} L${x} ${y + h} Z`} fill={dark} />
    <rect x={x} y={y + 6 + open * 30} width={w} height={h - 6 - open * 30} rx={6} fill={color} />
    <text x={x + 26} y={y - 30 + 10} fontFamily={MONO} fontSize={30} fill={ink} opacity={0.0}>.</text>
    <text x={x + 40} y={y + 110 + open * 30} fontFamily={SANS} fontWeight={800} fontSize={label.length > 6 ? 62 : 84} letterSpacing={4} fill={ink}>{label}</text>
    {sub ? <text x={x + 42} y={y + 170 + open * 30} fontFamily={MONO} fontSize={34} fill={ink} opacity={0.75}>{sub}</text> : null}
  </g>
);

const CashStack: React.FC<{x: number; y: number; n?: number}> = ({x, y, n = 4}) => (
  <g>
    <rect x={x + 8} y={y + 12} width={170} height={100 + n * 6} rx={6} fill="#000" opacity={0.3} />
    {Array.from({length: n}).map((_, i) => (
      <g key={i} transform={`translate(${x + (i % 2) * 3}, ${y - i * 7})`}>
        <rect width={170} height={96} rx={6} fill={CASH} stroke="#5d7859" strokeWidth={2} />
        <rect x={10} y={10} width={150} height={76} rx={4} fill="none" stroke="#a9c1a3" strokeWidth={2} opacity={0.7} />
        <rect x={68} y={0} width={34} height={96} fill="#ece2c6" />
      </g>
    ))}
  </g>
);

const Label: React.FC<{x: number; y: number; text: string; size?: number; fill?: string; bg?: string; o?: number; anchor?: 'start' | 'middle' | 'end'; font?: string; weight?: number}> =
  ({x, y, text, size = 52, fill = PAPER, bg, o = 1, anchor = 'start', font = SANS, weight = 800}) => {
  const wpx = text.length * size * 0.62 + 40;
  const bx = anchor === 'middle' ? x - wpx / 2 : anchor === 'end' ? x - wpx : x - 20;
  return (
    <g opacity={o}>
      {bg ? <rect x={bx} y={y - size * 0.95} width={wpx} height={size * 1.35} rx={8} fill={bg} /> : null}
      <text x={x} y={y} textAnchor={anchor} fontFamily={font} fontWeight={weight} fontSize={size} letterSpacing={2} fill={fill}>{text}</text>
    </g>
  );
};

const V2Film: React.FC<Props> = ({film, shot, frame}) => {
  const at = (line: string, word: string, occurrence?: number) =>
    resolveAt(occurrence ? ({line, word, occurrence} as any) : ({line, word} as any), film.timing);
  const k = (f0: number, d = 0.35, ease = EASE.standard) => ease(clamp01((frame - f0) / sec(d)));
  const sp = (f0: number, d = 0.5) => settle(clamp01((frame - f0) / sec(d)));
  const u = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const id = shot.shot_id;

  // per-shot camera: scale and offset over the shot (ease in out)
  const camOf = (s0: number, s1: number, dx0 = 0, dx1 = 0, dy0 = 0, dy1 = 0, ease = EASE.inOut) => {
    const e = ease(u);
    return {s: lerp(s0, s1, e), dx: lerp(dx0, dx1, e), dy: lerp(dy0, dy1, e)};
  };
  const wrap = (c: {s: number; dx: number; dy: number}, body: React.ReactNode, cx = W / 2, cy = 680) => (
    <g transform={`translate(${cx + c.dx} ${cy + c.dy}) scale(${c.s}) translate(${-cx} ${-cy})`}>{body}</g>
  );

  let body: React.ReactNode = null;

  if (id === 's1' || id === 's14') {
    // overhead review table, AIDEA folder; s1 cash lands, s14 the pause band wraps it
    const c = id === 's1' ? camOf(1.0, 1.05) : camOf(1.0, 1.0);
    const fM = at('l1', 'million');
    const fD = at('l1', 'dollars');
    const fP = at('l6', 'pause');
    const stacks = [[110, 360], [310, 350], [580, 362], [790, 352]];
    const band = id === 's14' ? k(fP, 0.4, EASE.decel) : 0;
    body = wrap(c, (
      <g>
        <Table />
        <Folder x={250} y={520} w={580} h={420} />
        <text x={292} y={700} fontFamily={MONO} fontSize={34} fill={INK} opacity={0.7}>ALASKA INDUSTRIAL</text>
        <text x={292} y={744} fontFamily={MONO} fontSize={34} fill={INK} opacity={0.7}>DEVELOPMENT AND</text>
        <text x={292} y={788} fontFamily={MONO} fontSize={34} fill={INK} opacity={0.7}>EXPORT AUTHORITY</text>
        {id === 's1' ? stacks.map(([x, y], i) => {
          const f0 = fM + i * 3 - 4;
          const p = clamp01((frame - f0) / sec(0.28));
          const drop = (1 - EASE.accel(p)) * -260;
          return p <= 0 ? null : (
            <g key={i} transform={`translate(0 ${drop})`} opacity={clamp01(p * 3)}>
              <CashStack x={x} y={y} n={4} />
            </g>
          );
        }) : null}
        {id === 's1' ? (
          <g opacity={k(fD, 0.25)} transform={`translate(0 ${(1 - k(fD, 0.3, EASE.decel)) * 30})`}>
            <Label x={540} y={1075} text="$200 MILLION" size={110} fill={GOLD} anchor="middle" />
          </g>
        ) : null}
        {id === 's14' ? (
          <g>
            <g transform={`translate(540 740) rotate(-4) scale(${lerp(1.25, 1, band)}) translate(-540 -740)`} opacity={band}>
              <rect x={150} y={680} width={780} height={130} fill="#000" opacity={0.3} transform="translate(8 10)" />
              <rect x={150} y={680} width={780} height={130} fill={RED} />
              <text x={540} y={740} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={60} letterSpacing={3} fill={PAPER}>PAUSED</text>
              <text x={540} y={792} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={40} letterSpacing={2} fill={PAPER}>ALL DISCRETIONARY ACTION</text>
            </g>
            <g opacity={k(fP + sec(0.5), 0.35)}>
              <Label x={540} y={1060} text="AIDEA'S PLEDGE" size={52} fill={PAPER} bg="#00000066" anchor="middle" />
            </g>
          </g>
        ) : null}
      </g>
    ));
  } else if (id === 's2') {
    const c = camOf(1.0, 1.06, 30, -30);
    const fC = at('l1', 'committed');
    const fB = at('l1', 'board');
    const fO = at('l1', 'October');
    const fS = at('l1', 'says');
    const bar = k(fC, 0.9, EASE.inOut);
    const x0 = 150, x1 = 930;
    body = wrap(c, (
      <g>
        <Table tone={TABLE2} />
        <rect x={90} y={330} width={900} height={640} rx={8} fill={PAPER} />
        <text x={140} y={420} fontFamily={MONO} fontSize={36} fill={INK} opacity={0.7}>COMMITMENTS</text>
        {['OCT', 'NOV', 'DEC'].map((m, i) => (
          <g key={m}>
            <line x1={x0 + i * 260} x2={x0 + i * 260} y1={560} y2={760} stroke={INK} strokeOpacity={0.35} strokeWidth={3} />
            <text x={x0 + i * 260 + 14} y={810} fontFamily={MONO} fontWeight={700} fontSize={50} fill={INK} opacity={0.4 + 0.6 * k(fO + i * 4, 0.25)}>{m}</text>
          </g>
        ))}
        <rect x={x0} y={620} width={(x1 - x0) * bar} height={90} rx={6} fill={GOLD} />
        <text x={x0 + 20} y={680} fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK} opacity={clamp01(bar * 3 - 1.5)}>$200 MILLION</text>
        <g opacity={k(fB, 0.25)} transform={`translate(${(1 - k(fB, 0.3, EASE.decel)) * -40} 0)`}>
          <Label x={940} y={505} text="AIDEA BOARD" size={64} fill={INK} anchor="end" />
        </g>
        <g transform={`translate(${x0} ${620 - 10 + (1 - sp(fO, 0.5)) * -40})`} opacity={k(fO, 0.15)}>
          <line x1={0} x2={0} y1={0} y2={-130} stroke={RED} strokeWidth={6} />
          <path d="M0 -130 L90 -108 L0 -86 Z" fill={RED} />
        </g>
        <g opacity={k(fS, 0.25)} transform={`translate(0 ${(1 - k(fS, 0.35, EASE.decel)) * 60}) rotate(-2 540 1030)`}>
          <rect x={140} y={960} width={800} height={110} rx={4} fill="#fbf7ec" stroke={INK} strokeOpacity={0.25} strokeWidth={2} />
          <text x={540} y={1031} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={36} fill={INK}>WRITTEN STATEMENT, GOVERNOR'S OFFICE</text>
        </g>
      </g>
    ));
  } else if (id === 's3') {
    const c = camOf(1.0, 1.1, 0, 0, 0, 20);
    const fF = at('l2', 'four');
    const fR = at('l2', 'reports');
    body = wrap(c, (
      <g>
        <rect x={-400} y={-400} width={W + 800} height={H + 800} fill="#3a2c22" />
        {Array.from({length: 14}).map((_, i) => (
          <line key={i} x1={-400} x2={W + 400} y1={i * 140 - 100} y2={i * 140 - 60} stroke="#000" strokeOpacity={0.12} strokeWidth={4} />
        ))}
        <rect x={200} y={360} width={680} height={460} rx={6} fill="#000" opacity={0.3} transform="translate(10 14)" />
        <rect x={200} y={360} width={680} height={460} rx={6} fill="#fbf6ea" />
        <line x1={200} x2={880} y1={470} y2={470} stroke={RED} strokeOpacity={0.5} strokeWidth={3} />
        <text x={240} y={440} fontFamily={SANS} fontWeight={800} fontSize={52} fill={INK}>DAYS ON THE JOB</text>
        {[0, 1, 2, 3].map((i) => {
          const p = k(fF + i * 3, 0.16, EASE.decel);
          const x = 330 + i * 110;
          return <line key={i} x1={x} y1={560} x2={x + 10 * p} y2={560 + 200 * p} stroke={INK} strokeWidth={14} strokeLinecap="round" opacity={p > 0 ? 1 : 0} />;
        })}
        <g opacity={k(fR, 0.2)} transform={`translate(${(1 - k(fR, 0.3, EASE.decel)) * 120} 0) rotate(4 700 960)`}>
          <rect x={430} y={900} width={560} height={120} fill="#e9e4d8" />
          <text x={710} y={978} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={44} fill={INK}>KTUU, DECEMBER 16TH</text>
        </g>
      </g>
    ));
  } else if (id === 's4' || id === 's13') {
    const s4 = id === 's4';
    const c = s4 ? camOf(1.0, 1.05, 0, 0, 0, -10) : camOf(1.22, 1.26, 0, 0, -120, -150);
    const fB = at('l2', 'Becky');
    const fL = s4 ? at('l2', 'looking') : at('l6', 'reviews');
    const rows = ['Alaska Data Corporation data center investments', 'Houston state land transfer',
      'Proposed 3D seismic exploration program', 'Fiber project decisions, last month', 'How gains and losses were accounted'];
    const rowY = (i: number) => 520 + i * 86;
    // the magnifier: s4 travels from off frame onto row 1 on "looking"; s13 runs down rows 2 to 5 from "reviews"
    let mx: number, my: number;
    if (s4) {
      const m = k(fL - 8, 0.5, EASE.decel);
      mx = lerp(1250, 470, m); my = lerp(1150, rowY(0) - 12, m);
    } else {
      const r = clamp01((frame - (fL - 3)) / sec(1.2));
      const e = EASE.inOut(r);
      mx = lerp(470, 420, e); my = lerp(rowY(1) - 12, rowY(4) - 12, e);
    }
    const plate = s4 ? sp(fB - 2, 0.45) : 1;
    const lit = (i: number) => Math.abs(my + 12 - rowY(i)) < 60;
    body = wrap(c, (
      <g>
        <rect x={-400} y={-400} width={W + 800} height={H + 800} fill="#2e231b" />
        {Array.from({length: 16}).map((_, i) => (
          <line key={i} x1={-400} x2={W + 400} y1={i * 130 - 120} y2={i * 130 - 90} stroke="#000" strokeOpacity={0.14} strokeWidth={4} />
        ))}
        <rect x={110} y={330} width={860} height={560} rx={4} fill="#000" opacity={0.3} transform="translate(10 12)" />
        <rect x={110} y={330} width={860} height={560} rx={4} fill={PAPER} />
        <text x={150} y={400} fontFamily={MONO} fontSize={32} fill={INK} opacity={0.65}>AIDEA, UNDER REVIEW</text>
        <text x={150} y={460} fontFamily={SERIF} fontWeight={700} fontSize={56} fill={INK}>Recent decisions</text>
        {rows.map((t, i) => (
          <g key={i}>
            <rect x={140} y={rowY(i) - 48} width={800} height={70} fill={GOLD} opacity={lit(i) ? 0.35 : 0} />
            <text x={150} y={rowY(i)} fontFamily={SANS} fontWeight={600} fontSize={30} fill={INK}>{`0${i + 1}  ${t}`}</text>
          </g>
        ))}
        <g transform={`translate(0 ${(1 - plate) * 200})`} opacity={clamp01(plate * 3)}>
          <rect x={190} y={960} width={700} height={130} rx={6} fill="#000" opacity={0.35} transform="translate(8 10)" />
          <rect x={190} y={960} width={700} height={130} rx={6} fill="#5b3d22" />
          <rect x={215} y={978} width={650} height={94} rx={4} fill="#c9a24a" />
          <text x={540} y={1022} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} letterSpacing={2} fill="#2a1d10">BECKY WINDT PEARSON</text>
          <text x={540} y={1060} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={28} fill="#2a1d10">EXECUTIVE DIRECTOR, AIDEA</text>
        </g>
        <g transform={`translate(${mx} ${my})`}>
          <g transform="rotate(35)">
            <rect x={150} y={-26} width={330} height={52} rx={10} fill="#2b2b2b" />
            <rect x={460} y={-70} width={420} height={140} rx={40} fill="#1f3346" />
            <rect x={440} y={-74} width={44} height={148} rx={8} fill="#e9e4da" />
            <path d="M380 -60 Q330 -70 300 -40 L290 40 Q320 74 380 62 Q440 60 450 20 L450 -30 Q430 -62 380 -60 Z" fill="#d9ae8b" stroke="#7a5236" strokeWidth={4} />
            <path d="M330 -48 Q300 -88 268 -70 Q262 -52 300 -32" fill="#d9ae8b" stroke="#7a5236" strokeWidth={4} />
          </g>
          <circle r={128} fill="#ffffff" opacity={0.12} />
          <circle r={128} fill="none" stroke="#2b2b2b" strokeWidth={18} />
          <circle r={128} fill="none" stroke="#9aa3ad" strokeWidth={6} />
        </g>
      </g>
    ));
  } else if (id === 's5') {
    const c = camOf(1.04, 1.0, 0, 0, -30, 0);
    const fDe = at('l2', 'decisions');
    const flagged = [0, 2, 3, 5, 6, 8, 9, 10, 11, 12, 13];
    body = wrap(c, (
      <g>
        <Table tone={TABLE2} />
        <Label x={540} y={420} text="DUNLEAVY'S FINAL DAYS" size={58} fill={PAPER} anchor="middle" />
        <text x={540} y={480} textAnchor="middle" fontFamily={MONO} fontSize={34} fill={PAPER} opacity={0.7}>AS KTUU REPORTS IT</text>
        {Array.from({length: 14}).map((_, i) => {
          const col = i % 7, row = Math.floor(i / 7);
          const x = 95 + col * 130, y = 560 + row * 220;
          const fi = flagged.indexOf(i);
          const p = fi < 0 ? 0 : sp(fDe + fi * 2 - 3, 0.45);
          return (
            <g key={i}>
              <rect x={x} y={y} width={112} height={180} rx={6} fill={PAPER} />
              <rect x={x} y={y} width={112} height={36} rx={6} fill="#c9bfa8" />
              {fi >= 0 ? (
                <g transform={`translate(${x + 56} ${y + 120 - (1 - p) * 140})`} opacity={clamp01(p * 4)}>
                  <line x1={0} x2={0} y1={0} y2={-70} stroke={INK} strokeWidth={5} />
                  <path d="M0 -70 L42 -58 L0 -46 Z" fill={RED} />
                </g>
              ) : null}
            </g>
          );
        })}
      </g>
    ));
  } else if (id === 's6') {
    const c = camOf(1.0, 1.06, 0, 0, 30, -10);
    const fS = at('l3', 'station');
    const r = k(fS - 3, 0.35, EASE.decel);
    body = wrap(c, (
      <g>
        <rect x={-400} y={-400} width={W + 800} height={H + 800} fill="#202833" />
        <circle cx={540} cy={640} r={420} fill="#2c3644" />
        <rect x={520} y={760} width={40} height={460} fill="#14181d" />
        <ellipse cx={540} cy={520} rx={120} ry={190} fill="#2a2f35" />
        {Array.from({length: 9}).map((_, i) => (
          <line key={i} x1={430} x2={650} y1={400 + i * 28} y2={400 + i * 28} stroke="#5a626b" strokeWidth={4} />
        ))}
        <g transform={`translate(540 760)`}>
          <polygon points={`${-150 + 30 * (1 - r)},-60 ${150 - 30 * (1 - r)},-60 150,90 -150,90`} fill={NAVY} />
          <rect x={-150} y={-60} width={300} height={150} fill={lerp(0.4, 1, r) > 0.7 ? '#2c4f80' : '#1c3350'} />
          <text x={0} y={42} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={84} fill="#f4f1ea" opacity={r}
            transform={`scale(${lerp(0.2, 1, r)} 1)`}>KTUU</text>
        </g>
      </g>
    ));
  } else if (id === 's7') {
    const c = camOf(1.12, 1.0, 0, 0, -20, 0);
    const fA = at('l3', 'Attorney');
    const fR = at('l3', 'review');
    const d = sp(fA - 4, 0.45);
    const clip = k(fR - 6, 0.3, EASE.decel);
    body = wrap(c, (
      <g>
        <Table />
        <Folder x={80} y={470} w={460} h={420} />
        <g transform={`translate(${(1 - d) * 400} ${(1 - d) * -500}) rotate(${(1 - d) * 18} 760 650)`} opacity={clamp01(d * 4)}>
          <Folder x={450} y={530} w={500} h={420} label="ATTORNEY" color={NAVY} dark="#1a2f4f" ink={PAPER} sub="GENERAL'S OFFICE" />
        </g>
        <g transform={`translate(500 ${lerp(330, 470, clip)})`} opacity={clamp01(clip * 3)}>
          <rect x={-60} y={0} width={120} height={70} rx={8} fill="#9aa3ad" stroke="#5f666e" strokeWidth={4} />
          <path d="M-40 0 L-40 -60 L40 -60 L40 0" fill="none" stroke="#c4cbd2" strokeWidth={8} />
        </g>
        <g opacity={k(fR, 0.3)}>
          <Label x={540} y={1040} text="AS TOLD TO KTUU" size={54} fill={PAPER} bg="#00000066" anchor="middle" />
        </g>
      </g>
    ));
  } else if (id === 's8' || id === 's10') {
    const c = camOf(1.0, 1.08, 0, 0, 10, -20);
    const s8 = id === 's8';
    const fI = s8 ? at('l4', 'investments') : at('l5', 'also');
    const fC = at('l4', 'Corporation');
    const rise = k(fI - 4, 0.6, EASE.decel);
    body = wrap(c, (
      <g>
        <Table />
        <rect x={110} y={720} width={860} height={520} rx={10} fill={MANILA_D} />
        <g transform={`translate(0 ${lerp(380, 110, rise)})`}>
          <rect x={190} y={360} width={700} height={640} rx={4} fill="#000" opacity={0.25} transform="translate(8 10)" />
          <rect x={190} y={360} width={700} height={640} rx={4} fill={PAPER} />
          <text x={540} y={460} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={44} fill={INK}>
            {s8 ? 'DATA CENTER INVESTMENTS' : 'STATE LAND, HOUSTON'}</text>
          <line x1={240} x2={840} y1={500} y2={500} stroke={INK} strokeWidth={3} />
          {s8 ? Array.from({length: 6}).map((_, i) => (
            <rect key={i} x={240} y={550 + i * 58} width={[560, 480, 520, 400, 540, 450, 300][i]} height={18} rx={9} fill={INK} opacity={0.18} />
          )) : (
            <g>
              <path d="M330 600 L700 570 L760 820 L560 900 L300 860 Z" fill="none" stroke={INK} strokeWidth={6} strokeDasharray="22 12" />
              <text x={540} y={960} textAnchor="middle" fontFamily={MONO} fontSize={34} fill={INK} opacity={0.7}>PARCEL SKETCH, NOT A SURVEY</text>
            </g>
          )}
        </g>
        <rect x={110} y={980} width={860} height={300} rx={10} fill={MANILA} />
        <text x={160} y={1060} fontFamily={SANS} fontWeight={800} fontSize={60} fill={INK} letterSpacing={4}>AIDEA</text>
        {s8 ? (
          <g opacity={k(fC, 0.2)} transform={`translate(${(1 - k(fC, 0.3, EASE.decel)) * -160} 0) rotate(-3 350 380)`}>
            <rect x={40} y={320} width={640} height={140} rx={6} fill={GOLD} />
            <text x={360} y={382} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={42} fill={INK}>ALASKA DATA CORPORATION</text>
            <text x={360} y={434} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={30} fill={INK}>FORMED TO ATTRACT DATA CENTERS</text>
          </g>
        ) : null}
      </g>
    ));
  } else if (id === 's9') {
    const fR = at('l4', 'review');
    const p = k(fR - 3, 0.14, EASE.accel);
    const s = lerp(1.6, 1, p);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#12181f" />
        <ellipse cx={540} cy={680} rx={560} ry={520} fill="#f6e7b8" opacity={0.10} />
        <g transform="rotate(-3 540 680)">
          <rect x={170} y={330} width={740} height={660} rx={4} fill={PAPER} />
          <text x={540} y={430} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={46} fill={INK}>DATA CENTER INVESTMENTS</text>
          <line x1={220} x2={860} y1={470} y2={470} stroke={INK} strokeWidth={3} />
          {Array.from({length: 7}).map((_, i) => (
            <rect key={i} x={220} y={520 + i * 58} width={[600, 500, 560, 420, 580, 470, 330, 520][i]} height={18} rx={9} fill={INK} opacity={0.18} />
          ))}
        </g>
        {p > 0 ? (
          <g transform={`translate(540 760) rotate(-7) scale(${s}) translate(-540 -760)`} opacity={clamp01(p * 2)}>
            <rect x={225} y={675} width={630} height={170} rx={14} fill="none" stroke={RED} strokeWidth={12} />
            <text x={540} y={792} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={84} letterSpacing={4} fill={RED}>UNDER REVIEW</text>
          </g>
        ) : null}
        <g opacity={k(fR + sec(0.5), 0.3)}>
          <Label x={540} y={1075} text="NO CONCLUSIONS YET" size={50} fill={PAPER} bg="#00000080" anchor="middle" />
        </g>
      </g>
    );
  } else if (id === 's11') {
    const fT = at('l5', 'thirty');
    const fM = at('l5', 'miles');
    const fH = at('l5', 'Houston');
    const mw = 2000;
    const [h0x, h0y] = akProject(HOUSTON[0], HOUSTON[1], {x: 0, y: 0, w: mw});
    const mx = 600 - h0x, my = 600 - h0y;
    const [hx, hy] = akProject(HOUSTON[0], HOUSTON[1], {x: mx, y: my, w: mw});
    // px per km from a 0.5 degree step of latitude (55.6 km) through the same projection
    const [, nY] = akProject(HOUSTON[0], HOUSTON[1] + 0.5, {x: mx, y: my, w: mw});
    const pxPerKm = Math.abs(hy - nY) / 55.6;
    const gEnd = (6 * 1.609 * pxPerKm) / 600;
    const [ax, ay] = akProject(ANCHORAGE[0], ANCHORAGE[1], {x: mx, y: my, w: mw});
    // grid shrinks into the Houston point between "miles" and "Houston"
    const z = k(fM + sec(0.35), Math.max(0.3, (fH - fM) / 30 - 0.4), EASE.inOut);
    const gs = lerp(1, gEnd, z);
    const gx = lerp(540, hx, z), gy = lerp(640, hy, z);
    const mapO = clamp01(z * 1.6);
    const pin = sp(fH - 2, 0.45);
    const cell = 100;
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#142030" />
        <g opacity={mapO} transform={`translate(${hx} ${hy}) scale(${lerp(2.2, 1, z)}) translate(${-hx} ${-hy})`}>
          <g transform={`translate(${mx} ${my}) scale(${mw / 1000})`}>
            <path d={AK_GEO_PATH} fill="#2d4a5e" stroke="#8fb3c4" strokeWidth={2.4} />
          </g>
          <circle cx={ax} cy={ay} r={9} fill={PAPER} opacity={clamp01((z - 0.7) * 4)} />
          <text opacity={clamp01((z - 0.7) * 4)} x={ax + 18} y={ay + 52} fontFamily={SANS} fontWeight={700} fontSize={48} fill={PAPER}>ANCHORAGE</text>
        </g>
        <g transform={`translate(${gx} ${gy}) scale(${gs})`} opacity={1}>
          {Array.from({length: 30}).map((_, i) => {
            const col = i % 6, row = Math.floor(i / 6);
            const p = k(fT - 4 + i, 0.18, EASE.decel);
            return (
              <rect key={i} x={-3 * cell + col * cell + 4} y={-2.5 * cell + row * cell + 4} width={cell - 8} height={cell - 8}
                fill={GOLD} opacity={0.15 + 0.85 * p} />
            );
          })}
          <rect x={-3 * cell} y={-2.5 * cell} width={6 * cell} height={5 * cell} fill="none" stroke={PAPER} strokeWidth={4} />
        </g>
        <g opacity={k(fM, 0.25) * (1 - clamp01(z * 5))}>
          <Label x={540} y={1010} text="30 SQUARE MILES" size={72} fill={GOLD} anchor="middle" />
          <text x={540} y={1080} textAnchor="middle" fontFamily={MONO} fontSize={36} fill={PAPER} opacity={0.8}>EACH SQUARE ONE MILE ON A SIDE</text>
        </g>
        <g opacity={clamp01((z - 0.6) * 3)}>
          <text x={540} y={1090} textAnchor="middle" fontFamily={MONO} fontSize={36} fill={PAPER} opacity={0.75}>SCALE ONLY, NOT THE PARCEL'S SHAPE</text>
        </g>
        {frame >= fH - 2 ? (
          <g transform={`translate(${hx} ${hy - (1 - pin) * 80})`} opacity={clamp01(pin * 4)}>
            <circle r={22} fill="none" stroke={RED} strokeWidth={7} />
            <text x={-26} y={-30} textAnchor="end" fontFamily={SANS} fontWeight={800} fontSize={56} fill={PAPER}>HOUSTON</text>
          </g>
        ) : null}
      </g>
    );
  }

  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      {body}
    </svg>
  );
};
export default V2Film;
