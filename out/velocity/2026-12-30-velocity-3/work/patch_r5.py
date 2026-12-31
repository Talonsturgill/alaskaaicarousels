"""Look 3 picture fixes on V3Yard.tsx (from the r4 backup)."""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(D, 'work', 'V3Yard_r4.tsx.bak')).read()
def rep(a, b, n=1):
    global src
    c = src.count(a)
    assert c == n, (c, a[:70])
    src = src.replace(a, b)
DARK_AMBER = "'#7A4508'"  # 6.6:1 on the page, 7.2:1 on the frost bar
# thermometer: the zero tick sits high, so the column reads below zero at frame 0 and drops further on "zero"
rep("const mercY = lerp(840, 700, merc);", "const mercY = lerp(800, 720, merc);")
rep("<rect x={950} y={758} width={80} height={6} fill={AMBER} />", "<rect x={950} y={652} width={80} height={6} fill={AMBER} />")
# s6-c: the commenter looks up on "below", far from the panel and chime on "every"
rep("""    const te = wordS(film, 'l6', 'every');
    turn = sm((T - (te - 0.3)) / 0.35) * (1 - sm((T - (end - 0.55)) / 0.45));""",
    """    const tb = wordS(film, 'l6', 'below');
    turn = sm((T - (tb - 0.3)) / 0.35) * (1 - sm((T - (end - 0.55)) / 0.45));""")
# s1-c: the hand lifts the letter off the hood at the end of line 1 (the whoosh carries it into EPA's tray)
rep("""  const hx = lerp(180, 860, hk);
  return (
    <g>
      <BG fill={STEEL} />""", """  const hx = lerp(180, 860, hk);
  const tl = wordS(film, 'l1', 'concern') + 0.4;
  const lift = sm((T - (tl - 0.15)) / 0.3);
  return (
    <g>
      <BG fill={STEEL} />""")
rep("""      <Paper x={140} y={360} w={800} h={720} rot={-2}>
        <text x={185} y={450} fontFamily={SANS} fontWeight={800} fontSize={56} fill={SLATE}>COMMENT TO EPA</text>""",
    """      <g transform={`translate(${30 * lift},${-40 * lift}) rotate(${3 * lift} 540 720)`}>
      <Paper x={140} y={360} w={800} h={720} rot={-2}>
        <text x={185} y={450} fontFamily={SANS} fontWeight={800} fontSize={56} fill={SLATE}>COMMENT TO EPA</text>""")
rep("""        <Rows x={185} y={860} w={680} n={5} gap={34} color={'#8E9DA8'} seed={19} />
      </Paper>
      {/* gloved hand and marker following the highlight */}
      <g transform={`translate(${hx},${830})`}>""", """        <Rows x={185} y={860} w={680} n={5} gap={34} color={'#8E9DA8'} seed={19} />
      </Paper>
      </g>
      {/* gloved hand and marker following the highlight, then lifting the letter */}
      <g transform={`translate(${hx + 30 * lift},${830 - 40 * lift})`}>""")
# s2-a: the citation is printed on the page, never mid-fade
rep("""              <g opacity={c01((T - te) / 0.25)}>
                <text x={200} y={600} fontFamily={MONO} fontWeight={800} fontSize={50} fill={SLATE}>91 FR 87508</text>
              </g>""", """              <text x={200} y={600} fontFamily={MONO} fontWeight={800} fontSize={50} fill={SLATE}>91 FR 87508</text>""")
# s1-b frost: soft rime dots, not chevron strokes
rep("""        return <path key={i} d={`M ${px} ${py} l ${20 - hash(i + 4) * 40} ${-30 + hash(i + 6) * 60} l ${15} ${10}`} stroke={FROST} strokeWidth={2} opacity={0.5} fill="none" />;""",
    """        return <ellipse key={i} cx={px} cy={py} rx={10 + hash(i + 4) * 26} ry={6 + hash(i + 6) * 12} fill={FROST} opacity={0.12 + 0.1 * hash(i + 8)} />;""")
# Review: checks only on the two drafted boxes; the signer's sleeve is at the page from the s3-d cut (E1)
rep("function Review({T, film, T0}: {T: number; film: any; T0: number}) {",
    "function Review({T, film, T0, sid}: {T: number; film: any; T0: number; sid: string}) {")
rep("  const sleeveIn = outCubic((T - (td - 1.0)) / 0.5);", "  const sleeveIn = sid === 's3-d' ? 1 : 0;\n  const bob = sk > 0 ? 0 : Math.sin(T * 5) * 6;")
rep("""          const ck = outCubic((T - (tv + i * 0.12)) / 0.25);""",
    """          const ck = isD ? outCubic((T - (tv + (i === 1 ? 0 : 0.12))) / 0.25) : 0;""")
rep("""              <rect x={150} y={y} width={780} height={bh} rx={10} fill="none" stroke={isD ? AMBER : '#8E9DA8'} strokeWidth={isD ? 5 : 3} />
              <Rows x={176} y={y + 16} w={isD ? 560 : 600} n={2} gap={24}""",
    """              {isD && ck > 0 && <rect x={150} y={y} width={780} height={bh} rx={10} fill={'#2E7D5B'} opacity={0.16 * c01(ck)} />}
              <rect x={150} y={y} width={780} height={bh} rx={10} fill="none" stroke={isD ? AMBER : '#8E9DA8'} strokeWidth={isD ? 5 : 3} />
              <Rows x={176} y={y + 16} w={isD ? 560 : 600} n={2} gap={24}""")
rep("""        <g transform={`translate(${px - 700 + (1 - sleeveIn) * 700},${py - SY + (1 - sleeveIn) * 200})`} opacity={c01(sleeveIn * 3)}>""",
    """        <g transform={`translate(${px - 700},${py - SY + bob})`}>""")
# ReviewBar: the accuracy words name the drafts; in s3-c the bar sits below the tool, clear of the page title, and lands before the shutter
rep("function ReviewBar({T, film}: {T: number; film: any}) {", "function ReviewBar({T, film, sid}: {T: number; film: any; sid: string}) {")
rep("  const ts = wordS(film, 'l4', 'says');", "  const ts = wordS(film, 'l4', 'epa') + 0.14;")
rep("    {t: ta, a: 'FACTUALLY ACCURATE,', b: 'EPA SAYS', fill: FROST, ink: NIGHT},",
    "    {t: ta, a: 'FACTUALLY ACCURATE,', b: 'EPA SAYS OF THE DRAFTS', fill: FROST, ink: NIGHT},")
rep("""  if (cur < 0) return null;
  const s = steps[cur];""", """  if (cur < 0) return null;
  if (sid === 's3-c' && cur < 2) return null;
  const s = steps[cur];
  const oy = sid === 's3-c' ? 668 : 0;""")
rep("""    <g>
      <rect x={110} y={322} width={800} height={h} rx={14} fill={s.fill} opacity={cur === 0 ? k : 1} />""",
    """    <g transform={`translate(0,${oy})`}>
      <rect x={110} y={322} width={800} height={h} rx={14} fill={s.fill} opacity={cur === 0 ? k : 1} />
      {cur === 1 && <rect x={110} y={322} width={800} height={h} rx={14} fill="none" stroke={AMBER} strokeWidth={6} />}""")
rep("fill={s.b === 'ANY DECISION' ? '#B06A12' : STEEL}", "fill={s.b === 'ANY DECISION' ? " + DARK_AMBER + " : STEEL}")
# s6-a: the stamp head is over the page from the cut (E1), presses on "set", then lifts away and fades
rep("""  const hx = lerp(900, 0, inK) + up * 900;
  const hs = lerp(1.2, 1, down) + up * 0.15;""", """  const hx = 0;
  const hs = lerp(1.2, 1, down) + up * 0.25 + (1 - down) * Math.sin(T * 5) * 0.01;
  const ho = 1 - up;""")
rep("""      <g transform={`translate(${hx},0) translate(520,775) scale(${hs}) translate(-520,-775)`}>""",
    """      <g opacity={ho} transform={`translate(${hx},${-120 * up}) translate(520,775) scale(${hs}) translate(-520,-775)`}>""")
for a in ["""          <rect x={250} y={630} width={540} height={290} rx={14} fill="none" stroke={AMBER} strokeWidth={9} />
          <text x={520} y={690} fontFamily={SANS} fontWeight={800} fontSize={48} fill={AMBER} textAnchor="middle">UPPER LIMIT</text>
          <text x={520} y={840} fontFamily={MONO} fontWeight={800} fontSize={150} fill={AMBER} textAnchor="middle">200</text>
          <text x={520} y={900} fontFamily={MONO} fontWeight={800} fontSize={50} fill={AMBER} textAnchor="middle">mg/hp-hr NOx</text>"""]:
    rep(a, a.replace("{AMBER}", "{" + DARK_AMBER + "}"))
# s3-c camera: close on the tool, the page title in clear air under the tag
rep("    case 's3-c': return {s: lerp(1.15, 1.17, k), cx: 540, cy: 980, dy: -45};",
    "    case 's3-c': return {s: lerp(1.15, 1.17, k), cx: 540, cy: 980, dy: -55};")
rep("""      body = <Review T={T} film={film} T0={T0} />; over = <ReviewBar T={T} film={film} />; break;""",
    """      body = <Review T={T} film={film} T0={T0} sid={sid} />; over = <ReviewBar T={T} film={film} sid={sid} />; break;""")
open(os.path.join(D, 'custom', 'V3Yard.tsx'), 'w').write(src)
print('patched')
