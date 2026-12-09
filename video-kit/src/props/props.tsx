// =============================================================================
// Acting props. Every prop here DOES something on a word: a notice whose rows ink in as the voice
// counts them, a marker that sweeps a line while it is read, a stamp that lands, rows that part to
// show an empty slot, a counter whose digits roll, a gauge needle that overshoots, a map that draws
// itself, gears that spin up. None of them slides in on a timer: each act runs between two frames
// that scene events resolve from spoken words (see core.ts At).
//
// A prop type is {draw, anchor}. draw renders it in its own local space (the World places it),
// anchor gives a named point in that local space for eyelines, pointing and framing.
// =============================================================================

import React from 'react';
import {INK, tones} from '../../lib/lighting';
import {AK_GEO_BOX, AK_GEO_PATH, akProject, akHeight} from '../../lib/akgeo';
import {EASE, clamp01, settle, h01, seedOf} from '../core';
import type {PropSpec} from '../core';

export const SERIF = 'Fraunces, Georgia, serif';
export const MONO = "'JetBrains Mono', monospace";

/** a prop event with its frames resolved */
export interface PAct { act: string; at: number; until: number; args: Record<string, any> }
export interface PropCtx { f: number; acts: PAct[]; angle: string; uid: string }
export interface PropType {
  draw: React.FC<{p: PropSpec; c: PropCtx}>;
  anchor: (p: PropSpec, name: string, c: PropCtx) => [number, number] | null;
  /** the visual size, for framing */
  size: (p: PropSpec) => [number, number];
}

/** eased progress of the latest act of a kind at frame f: 0 before it, 1 after it */
export function actProgress(acts: PAct[], act: string, f: number, ease = EASE.standard, match?: (a: PAct) => boolean): number {
  const list = acts.filter((a) => a.act === act && (!match || match(a)));
  if (!list.length) return 0;
  const started = list.filter((a) => a.at <= f).sort((a, b) => b.at - a.at)[0];
  if (!started) return 0;
  return ease(clamp01((f - started.at) / Math.max(1, started.until - started.at)));
}
export const actsOf = (acts: PAct[], act: string) => acts.filter((a) => a.act === act).sort((a, b) => a.at - b.at);

// ------------------------------------------------------------------ the notice (a public record)

const NOTICE_W = 440;
const HEAD_H = 118;
const ROW_H = 30;
const SLOT_H = 58;

function wrapRows(rows: string[], wrapRow: number | undefined, max = 52): {text: string[]; n: number}[] {
  return rows.map((r, i) => {
    if (i + 1 === wrapRow || r.length <= max) {
      if (r.length <= max) return {text: [r], n: i + 1};
      const cut = r.lastIndexOf(' ', max);
      return {text: [r.slice(0, cut), r.slice(cut + 1)], n: i + 1};
    }
    const cut = r.lastIndexOf(' ', max - 2);
    return {text: [r.slice(0, cut).replace(/[,;]$/, '') + ' ...'], n: i + 1};
  });
}

function noticeLayout(p: PropSpec, c: PropCtx) {
  const a = p.args || {};
  const rows = wrapRows((a.rows as string[]) || [], a.wrap_row as number | undefined);
  const openAct = actsOf(c.acts, 'open')[0];
  const open = openAct ? settle(clamp01((c.f - openAct.at + 6) / 16), 4.2, 6) : 0;
  const openRow = openAct ? Number(openAct.args.row) : -1;
  const ys: number[] = [];
  let y = HEAD_H;
  for (const r of rows) {
    ys.push(y);
    y += ROW_H * r.text.length;
    if (r.n === openRow) y += SLOT_H * open;
  }
  return {rows, ys, height: y + 26, open, openRow};
}

const Notice: React.FC<{p: PropSpec; c: PropCtx}> = ({p, c}) => {
  const a = p.args || {};
  const {f, acts, uid} = c;
  const L = noticeLayout(p, c);
  const W = NOTICE_W, Hh = L.height;
  const paper = '#F1EBDD';
  if (c.angle === 'reverse') {
    // the back of the sheet: blank stock, the print showing through faint and mirrored
    return (
      <g>
        <rect x={6} y={8} width={W} height={Hh} fill={INK} opacity={0.2} />
        <rect x={0} y={0} width={W} height={Hh} fill="#E2DACA" stroke={INK} strokeWidth={3} />
        {L.ys.map((y, i) => <rect key={i} x={W - 40 - 300 * (0.5 + 0.5 * h01(i, 4))} y={y + 10} width={300 * (0.5 + 0.5 * h01(i, 4))} height={6} fill={INK} opacity={0.05} />)}
      </g>
    );
  }
  // cascade: rows ink in across the act's span, one per share of it
  const cas = actsOf(acts, 'cascade')[0];
  const n = L.rows.length;
  const rowIn = (i: number) => {
    if (!cas) return 1;
    const t = cas.at + (cas.until - cas.at) * (i / Math.max(1, n - 1));
    return EASE.decel(clamp01((f - t + 1) / 5));
  };
  const marks = actsOf(acts, 'mark');
  const hi = actsOf(acts, 'highlight');
  const dim = actsOf(acts, 'dim')[0];
  const dimW = dim ? EASE.standard(clamp01((f - dim.at) / 9)) : 0;
  const rip = actsOf(acts, 'ripple')[0];
  const stamps = actsOf(acts, 'stamp');
  return (
    <g>
      <rect x={7} y={9} width={W} height={Hh} fill={INK} opacity={0.22} />
      <rect x={0} y={0} width={W} height={Hh} fill={paper} stroke={INK} strokeWidth={3} />
      {/* paper tooth */}
      {Array.from({length: 26}, (_, i) => <rect key={`t${i}`} x={h01(i, 1) * (W - 30)} y={h01(i, 2) * (Hh - 6)} width={18 + h01(i, 3) * 40} height={1.2} fill={INK} opacity={0.05} />)}
      {/* header */}
      <rect x={0} y={0} width={W} height={10} fill="#22405f" />
      <text x={22} y={38} fontFamily={MONO} fontWeight={700} fontSize={12.5} fill="#22405f" letterSpacing={1.2}>{String(a.ref || '')}</text>
      <text x={22} y={70} fontFamily={SERIF} fontWeight={700} fontSize={24} fill={INK}>{String(a.title || '')}</text>
      <text x={22} y={94} fontFamily={SERIF} fontSize={14} fill={INK} opacity={0.7}>{String(a.subtitle || '')}</text>
      <line x1={22} y1={HEAD_H - 12} x2={W - 22} y2={HEAD_H - 12} stroke={INK} strokeWidth={1.5} opacity={0.4} />
      {/* rows */}
      {L.rows.map((r, i) => {
        const y = L.ys[i];
        const k = rowIn(i);
        if (k <= 0) return null;
        const mk = marks.find((m) => Number(m.args.row) === r.n && f >= m.at - 3);
        const mkW = mk ? settle(clamp01((f - mk.at + 3) / 12), 4.6, 6) : 0;
        const isDimmed = dim && Number(dim.args.except) !== r.n;
        let ripW = 0;
        if (rip && Number(rip.args.except) !== r.n) {
          const t = rip.at + (rip.until - rip.at) * (i / Math.max(1, n - 1));
          ripW = Math.max(0, 1 - Math.abs(f - t) / 7);
        }
        const h = hi.find((x) => Number(x.args.row) === r.n);
        const hw = h ? EASE.inOut(clamp01((f - h.at) / Math.max(1, h.until - h.at))) : 0;
        const op = k * (isDimmed ? 1 - 0.55 * dimW : 1);
        return (
          <g key={i} transform={`translate(${(1 - k) * 10},0)`} opacity={op}>
            {ripW > 0 && <rect x={14} y={y - 4} width={W - 28} height={ROW_H * r.text.length - 2} rx={4} fill="#9fc3d8" opacity={0.55 * ripW} />}
            {hw > 0 && r.text.map((_, j) => (
              <rect key={j} x={44} y={y + j * ROW_H - 3} width={(W - 66) * clamp01(hw * r.text.length - j)} height={24} rx={3} fill="#F2A93B" opacity={0.6} />
            ))}
            {mkW > 0 && <rect x={14} y={y - 5} width={W - 28} height={ROW_H * r.text.length} rx={5} fill="none" stroke="#c9761b" strokeWidth={3.5} opacity={Math.min(1, mkW)} />}
            <text x={22} y={y + 15} fontFamily={MONO} fontWeight={700} fontSize={13} fill={mk ? '#b4621a' : '#22405f'}>{String(r.n).padStart(2, '0')}</text>
            {r.text.map((t, j) => (
              <text key={j} x={50} y={y + 15 + j * ROW_H} fontFamily={SERIF} fontWeight={mk ? 700 : 500} fontSize={15} fill={INK}>{t}</text>
            ))}
            {/* the tab that pops out of a marked row: the eye's landing spot */}
            {mkW > 0 && (
              <g transform={`translate(${W - 4},${y - 6}) scale(${mkW},1)`}>
                <path d="M0,0 L58,0 Q66,0 66,8 L66,22 Q66,30 58,30 L0,30 Z" fill="#F2A93B" stroke={INK} strokeWidth={3} />
                <text x={10} y={21} fontFamily={MONO} fontWeight={700} fontSize={14} fill={INK}>{String(mk!.args.tab || 'A I')}</text>
              </g>
            )}
            {/* the empty slot under a row the voice says has nothing under it */}
            {r.n === L.openRow && L.open > 0.02 && (
              <g opacity={clamp01(L.open * 1.4)}>
                <rect x={50} y={y + ROW_H * r.text.length + 2} width={W - 92} height={SLOT_H * L.open - 10} rx={6} fill="none"
                      stroke="#b4621a" strokeWidth={2.5} strokeDasharray="9 7" />
                <text x={66} y={y + ROW_H * r.text.length + 2 + (SLOT_H * L.open - 10) / 2 + 6} fontFamily={MONO} fontWeight={700} fontSize={14}
                      fill="#b4621a" opacity={clamp01((f - actsOf(acts, 'open')[0].at - 6) / 8)}>{String(actsOf(acts, 'open')[0].args.text || 'NOTHING LISTED')}</text>
              </g>
            )}
          </g>
        );
      })}
      {/* stamps: lifted in, land with a squash, ink the sheet, lift away */}
      {stamps.map((s, i) => {
        const d = f - s.at;
        if (d < -8) return null;
        const sx = Number(s.args.x ?? W - 150), sy = Number(s.args.y ?? 40), rot = Number(s.args.rot ?? -8);
        const text = String(s.args.text || 'RECEIVED');
        const blockY = d < 0 ? -140 * EASE.accel(-d / 8) : d < 4 ? 0 : -160 * EASE.accel(clamp01((d - 4) / 8));
        const sq = d >= 0 && d < 4 ? 1 - 0.12 * Math.sin((d / 4) * Math.PI) : 1;
        const inked = d >= 0;
        return (
          <g key={i} transform={`translate(${sx},${sy}) rotate(${rot})`}>
            {inked && (
              <g opacity={0.82}>
                <rect x={-6} y={-6} width={140} height={46} rx={6} fill="none" stroke="#B5352A" strokeWidth={4} />
                <text x={64} y={14} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={13} fill="#B5352A">{text}</text>
                <text x={64} y={31} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={10} fill="#B5352A">{String(s.args.sub || '')}</text>
                {Array.from({length: 7}, (_, k) => <circle key={k} cx={h01(k, i + 7) * 130} cy={h01(k, i + 9) * 34} r={1.2 + h01(k, 3) * 1.4} fill={paper} />)}
              </g>
            )}
            {d < 12 && (
              <g transform={`translate(64,${blockY + 18}) scale(${1 / sq},${sq})`}>
                <rect x={-74} y={-58} width={148} height={40} rx={6} fill="#6b3a2a" stroke={INK} strokeWidth={3.5} />
                <rect x={-22} y={-110} width={44} height={54} rx={10} fill="#3c2a22" stroke={INK} strokeWidth={3.5} />
                <ellipse cx={0} cy={-114} rx={30} ry={14} fill="#5a3b2e" stroke={INK} strokeWidth={3.5} />
              </g>
            )}
          </g>
        );
      })}
      {/* drawing pins */}
      {[[18, 14], [W - 18, 14]].map(([x, y], i) => (
        <g key={`pin${i}`}><circle cx={x} cy={y} r={7} fill="#c0392b" stroke={INK} strokeWidth={2.5} /><circle cx={x - 2} cy={y - 2} r={2} fill="#fff" opacity={0.6} /></g>
      ))}
    </g>
  );
};

const noticeAnchor = (p: PropSpec, name: string, c: PropCtx): [number, number] | null => {
  const L = noticeLayout(p, c);
  if (name === 'center') return [NOTICE_W / 2, L.height / 2];
  if (name === 'top') return [NOTICE_W / 2, 60];
  const m = /^row(\d+)(?:\.(end|mid))?$/.exec(name);
  if (m) {
    const i = Number(m[1]) - 1;
    const y = (L.ys[i] ?? HEAD_H) + 10;
    return [m[2] === 'end' ? NOTICE_W - 40 : m[2] === 'mid' ? NOTICE_W / 2 : 70, y];
  }
  if (name === 'slot') {
    const i = Math.max(0, L.openRow - 1);
    return [NOTICE_W / 2, (L.ys[i] ?? HEAD_H) + ROW_H * (L.rows[i]?.text.length || 1) + SLOT_H / 2];
  }
  return null;
};

// ------------------------------------------------------------------ a counter with rolling digits

const Counter: React.FC<{p: PropSpec; c: PropCtx}> = ({p, c}) => {
  const a = p.args || {};
  const to = Number(a.to ?? 10), digits = Number(a.digits ?? String(to).length);
  const cnt = actsOf(c.acts, 'count')[0];
  // the value steps as the act's span is crossed, in step with any cascade that shares the span
  const span = cnt ? (c.f - cnt.at) / Math.max(1, cnt.until - cnt.at) : 1;
  const from = Number(a.from ?? 1);
  const raw = cnt ? clamp01(span) * (to - from) + from : to;
  const val = cnt && c.f < cnt.at ? from : raw;
  const whole = Math.floor(val + 1e-6);
  const frac = val - whole;
  const land = cnt ? settle(clamp01((c.f - cnt.until) / 10), 5, 6) : 1;
  const pop = cnt && c.f >= cnt.until ? 1 + 0.12 * (1 - land) : 1;
  const w = 64 * digits + 40;
  const s = String(Math.min(to, whole)).padStart(digits, '0');
  const next = String(Math.min(to, whole + 1)).padStart(digits, '0');
  return (
    <g transform={`scale(${pop})`}>
      <rect x={-w / 2 + 6} y={8} width={w} height={130} rx={14} fill={INK} opacity={0.25} />
      <rect x={-w / 2} y={0} width={w} height={130} rx={14} fill="#1d2a3a" stroke={INK} strokeWidth={4} />
      <clipPath id={`${c.uid}_cl`}><rect x={-w / 2 + 14} y={12} width={w - 28} height={86} rx={8} /></clipPath>
      <rect x={-w / 2 + 14} y={12} width={w - 28} height={86} rx={8} fill="#0f1620" />
      <g clipPath={`url(#${c.uid}_cl)`}>
        {s.split('').map((d, i) => {
          const rolling = cnt && c.f < cnt.until && s[i] !== next[i];
          const k = rolling ? EASE.inOut(clamp01(frac * 1.6)) : 0;
          const x = -w / 2 + 34 + i * 64 + 16;
          return (
            <g key={i}>
              <text x={x} y={82 - k * 80} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={76} fill="#F2A93B">{d}</text>
              {rolling && <text x={x} y={162 - k * 80} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={76} fill="#F2A93B">{next[i]}</text>}
            </g>
          );
        })}
        <rect x={-w / 2} y={50} width={w} height={2} fill="#000" opacity={0.4} />
      </g>
      <text x={0} y={120} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={15} fill="#e9dcc2" letterSpacing={2}>{String(a.label || '')}</text>
    </g>
  );
};

// ------------------------------------------------------------------ a label chip that pops on its word

const Chip: React.FC<{p: PropSpec; c: PropCtx}> = ({p, c}) => {
  const a = p.args || {};
  const show = actsOf(c.acts, 'show')[0];
  const k = show ? settle(clamp01((c.f - show.at + 2) / 12), 4.6, 6) : 1;
  if (k <= 0.001) return null;
  const text = String(a.text || '');
  const w = 18 + text.length * 12;
  return (
    <g transform={`scale(${k})`} opacity={clamp01(k * 2)}>
      <rect x={-w / 2} y={-22} width={w} height={44} rx={10} fill={String(a.fill || '#F2A93B')} stroke={INK} strokeWidth={3.5} />
      <text x={0} y={7} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={20} fill={INK}>{text}</text>
    </g>
  );
};

// ------------------------------------------------------------------ a gauge whose needle overshoots

const Gauge: React.FC<{p: PropSpec; c: PropCtx}> = ({p, c}) => {
  const a = p.args || {};
  const min = Number(a.min ?? 0), max = Number(a.max ?? 100), value = Number(a.value ?? 50);
  const sw = actsOf(c.acts, 'swing')[0];
  const k = sw ? settle(clamp01((c.f - sw.at + 8) / 22), 3.4, 7) : 1;
  const v = min + (value - min) * k;
  const ang = -120 + 240 * clamp01((v - min) / (max - min));
  const R = 110;
  const t = tones('#d9d2c2');
  return (
    <g>
      <circle cx={6} cy={8} r={R + 14} fill={INK} opacity={0.22} />
      <circle cx={0} cy={0} r={R + 14} fill={t.core} stroke={INK} strokeWidth={5} />
      <circle cx={0} cy={0} r={R} fill="#f6f1e6" stroke={INK} strokeWidth={3} />
      {Array.from({length: 13}, (_, i) => {
        const q = (-120 + i * 20) * Math.PI / 180;
        return <line key={i} x1={Math.sin(q) * (R - 8)} y1={-Math.cos(q) * (R - 8)} x2={Math.sin(q) * (R - (i % 3 ? 20 : 30))} y2={-Math.cos(q) * (R - (i % 3 ? 20 : 30))} stroke={INK} strokeWidth={i % 3 ? 2 : 4} />;
      })}
      <path d={`M${Math.sin(60 * Math.PI / 180) * (R - 14)},${-Math.cos(60 * Math.PI / 180) * (R - 14)} A${R - 14},${R - 14} 0 0 1 ${Math.sin(120 * Math.PI / 180) * (R - 14)},${-Math.cos(120 * Math.PI / 180) * (R - 14)}`} stroke="#c0392b" strokeWidth={8} fill="none" />
      <g transform={`rotate(${ang})`}>
        <path d={`M-5,14 L0,${-R + 16} L5,14 Z`} fill="#B5352A" stroke={INK} strokeWidth={2} />
      </g>
      <circle cx={0} cy={0} r={11} fill={INK} />
      <text x={0} y={R * 0.55} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={16} fill={INK}>{String(a.label || '')}</text>
    </g>
  );
};

// ------------------------------------------------------------------ a map that draws itself on

const MapDraw: React.FC<{p: PropSpec; c: PropCtx}> = ({p, c}) => {
  const a = p.args || {};
  const w = Number(a.w ?? 420);
  const dr = actsOf(c.acts, 'draw')[0];
  const k = dr ? EASE.inOut(clamp01((c.f - dr.at) / Math.max(1, dr.until - dr.at))) : 1;
  const s = w / AK_GEO_BOX.w;
  const fill = clamp01((k - 0.85) / 0.15);
  return (
    <g>
      <path d={AK_GEO_PATH} transform={`scale(${s})`} pathLength={1} fill="#e7dfc9" fillOpacity={fill}
            stroke={INK} strokeWidth={3} strokeDasharray="1 1" strokeDashoffset={1 - k} vectorEffect="non-scaling-stroke" />
      {/* a pin's lon and lat are its gazetteer place's (scripts/geo_check.py kit_problems fills them in
          prep), and its label is drawn here at the projected point, never placed by hand */}
      {actsOf(c.acts, 'pin').map((pn, i) => {
        const [x, y] = akProject(Number(pn.args.lon), Number(pn.args.lat), {w});
        const d = c.f - pn.at;
        if (d < -6) return null;
        const drop = d < 0 ? -60 * EASE.accel(-d / 6) : 0;
        const rip = d >= 0 ? clamp01(d / 20) : 0;
        return (
          <g key={i} transform={`translate(${x},${y})`}>
            {rip > 0 && rip < 1 && <circle r={8 + rip * 40} fill="none" stroke="#c0392b" strokeWidth={3} opacity={1 - rip} />}
            <g transform={`translate(0,${drop})`}>
              <path d="M0,0 C-10,-14 -14,-22 -14,-30 A14,14 0 1 1 14,-30 C14,-22 10,-14 0,0 Z" fill="#c0392b" stroke={INK} strokeWidth={3} />
              <circle cx={0} cy={-30} r={5} fill="#fff" />
            </g>
            {pn.args.label ? (
              <text x={20} y={-26 + drop} fontFamily={MONO} fontWeight={700} fontSize={22} fill={INK}
                    stroke="#f7f1e1" strokeWidth={5} paintOrder="stroke">{String(pn.args.label)}</text>
            ) : null}
          </g>
        );
      })}
    </g>
  );
};

// ------------------------------------------------------------------ a machine: gears, a belt, a piston

const gearPath = (r: number, teeth: number) => {
  let d = '';
  for (let i = 0; i < teeth * 2; i++) {
    const a0 = (i / (teeth * 2)) * Math.PI * 2, a1 = ((i + 1) / (teeth * 2)) * Math.PI * 2;
    const R = i % 2 ? r : r + r * 0.18;
    d += `${i ? 'L' : 'M'}${Math.cos(a0) * R},${Math.sin(a0) * R} L${Math.cos(a1) * R},${Math.sin(a1) * R} `;
  }
  return d + 'Z';
};
const Machine: React.FC<{p: PropSpec; c: PropCtx}> = ({p, c}) => {
  // angle is the integral of a speed that spins up on `run` and coasts down at its `until`
  const runs = actsOf(c.acts, 'run');
  let ang = 0;
  for (const r of runs) {
    const up = (x: number) => (x <= 0 ? 0 : x < 12 ? (x * x) / 24 : x - 6);
    const onF = up(c.f - r.at) - up(c.f - r.until);
    ang += onF * 6;
  }
  const piston = Math.sin(ang * Math.PI / 180 * 2) * 22;
  const col = String(p.args?.color || '#6E7F8C');
  return (
    <g>
      <rect x={-170} y={-120} width={340} height={240} rx={18} fill={tones(col).core} stroke={INK} strokeWidth={5} />
      <g transform="translate(-70,-10)"><path d={gearPath(62, 12)} transform={`rotate(${ang})`} fill="#c9a24a" stroke={INK} strokeWidth={4} /><circle r={16} fill={INK} /></g>
      <g transform="translate(46,-46)"><path d={gearPath(40, 8)} transform={`rotate(${-ang * 1.55 + 11})`} fill="#d9b45c" stroke={INK} strokeWidth={4} /><circle r={10} fill={INK} /></g>
      <g transform={`translate(110,${40 + piston})`}><rect x={-18} y={-40} width={36} height={60} rx={4} fill="#aab6bf" stroke={INK} strokeWidth={4} /></g>
      <rect x={92} y={70} width={36} height={40} fill={tones(col).shade} stroke={INK} strokeWidth={4} />
    </g>
  );
};

// ------------------------------------------------------------------ a wall clock whose second hand ticks

const Clock: React.FC<{p: PropSpec; c: PropCtx}> = ({p, c}) => {
  const t = c.f / 30 + Number(p.args?.start_s ?? 0);
  const sec = Math.floor(t);
  const tick = settle(clamp01((t - sec) * 6), 5, 7);
  const sAng = (sec + tick) * 6;
  const mAng = (Number(p.args?.minute ?? 47) + t / 60) * 6;
  const hAng = (Number(p.args?.hour ?? 4) + mAng / 360) * 30;
  const R = Number(p.args?.r ?? 52);
  return (
    <g>
      <circle cx={4} cy={6} r={R + 6} fill={INK} opacity={0.2} />
      <circle r={R + 6} fill="#3a4250" stroke={INK} strokeWidth={4} />
      <circle r={R} fill="#f4efe4" stroke={INK} strokeWidth={2} />
      {Array.from({length: 12}, (_, i) => <line key={i} x1={0} y1={-R + 5} x2={0} y2={-R + (i % 3 ? 11 : 16)} stroke={INK} strokeWidth={i % 3 ? 2 : 4} transform={`rotate(${i * 30})`} />)}
      <line x1={0} y1={6} x2={0} y2={-R * 0.5} stroke={INK} strokeWidth={6} strokeLinecap="round" transform={`rotate(${hAng})`} />
      <line x1={0} y1={8} x2={0} y2={-R * 0.78} stroke={INK} strokeWidth={4} strokeLinecap="round" transform={`rotate(${mAng})`} />
      <line x1={0} y1={12} x2={0} y2={-R * 0.86} stroke="#c0392b" strokeWidth={2} transform={`rotate(${sAng})`} />
      <circle r={4} fill="#c0392b" />
    </g>
  );
};

// ------------------------------------------------------------------ a mug whose steam rises

const Mug: React.FC<{p: PropSpec; c: PropCtx}> = ({p, c}) => {
  const t = c.f / 30;
  const col = String(p.args?.color || '#b23a3a');
  const tt = tones(col);
  return (
    <g>
      {[0, 1, 2].map((i) => {
        const ph = (t * 0.45 + i / 3) % 1;
        const x = -10 + i * 12 + Math.sin((t + i) * 2.2) * 6;
        return <path key={i} d={`M${x},-10 c-10,-18 10,-30 0,-48 c-8,-14 6,-26 2,-40`} stroke="#fff" strokeWidth={5} fill="none" strokeLinecap="round"
                     opacity={0.32 * Math.sin(ph * Math.PI)} transform={`translate(0,${-ph * 34})`} />;
      })}
      <path d="M34,8 q26,0 24,22 q-2,20 -24,18" stroke={INK} strokeWidth={7} fill="none" />
      <path d="M34,8 q26,0 24,22 q-2,20 -24,18" stroke={tt.base} strokeWidth={3} fill="none" />
      <path d="M-34,-8 L34,-8 L30,62 Q28,72 18,72 L-18,72 Q-28,72 -30,62 Z" fill={tt.base} stroke={INK} strokeWidth={4.5} />
      <path d="M-24,0 L-22,60" stroke={tt.key} strokeWidth={6} opacity={0.6} />
      <ellipse cx={0} cy={-8} rx={34} ry={8} fill="#3a2318" stroke={INK} strokeWidth={4} />
    </g>
  );
};

const anchorCenter = (size: [number, number]) => (_p: PropSpec, name: string): [number, number] | null =>
  name === 'center' || name === 'top' ? [0, name === 'top' ? -size[1] / 2 : 0] : null;

export const PROPS: Record<string, PropType> = {
  notice: {draw: Notice, anchor: noticeAnchor, size: () => [NOTICE_W, 600]},
  counter: {draw: Counter, anchor: (p, n) => (n === 'center' ? [0, 65] : null), size: (p) => [64 * String(p.args?.to ?? 10).length + 40, 130]},
  chip: {draw: Chip, anchor: anchorCenter([200, 44]), size: (p) => [18 + String(p.args?.text || '').length * 12, 44]},
  gauge: {draw: Gauge, anchor: anchorCenter([250, 250]), size: () => [250, 250]},
  map: {draw: MapDraw, anchor: (p, n) => (n === 'center' ? [Number(p.args?.w ?? 420) / 2, akHeight(Number(p.args?.w ?? 420)) / 2] : null), size: (p) => [Number(p.args?.w ?? 420), akHeight(Number(p.args?.w ?? 420))]},
  machine: {draw: Machine, anchor: anchorCenter([340, 240]), size: () => [340, 240]},
  clock: {draw: Clock, anchor: anchorCenter([120, 120]), size: () => [120, 120]},
  mug: {draw: Mug, anchor: anchorCenter([70, 80]), size: () => [70, 80]},
};

/** every act each prop type answers to; the self-test checks a binding names only these */
export const PROP_ACTS: Record<string, string[]> = {
  notice: ['cascade', 'highlight', 'mark', 'stamp', 'dim', 'ripple', 'open'],
  counter: ['count'],
  chip: ['show'],
  gauge: ['swing'],
  map: ['draw', 'pin'],
  machine: ['run'],
  clock: [],
  mug: [],
};

export const propSeed = (id: string) => seedOf(id);
