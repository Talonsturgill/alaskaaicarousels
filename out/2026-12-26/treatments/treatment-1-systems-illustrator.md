# Treatment 1, systems-illustrator: "The Machine Under the Valve"

## 1. Thesis
Interior wants the software that opens and shuts offshore valves held to the same safety audit as the valve, and its own count (27% of rigs audited in three years, 50% never) shows why that audit can't be assumed.

## 2. Arc (7 slides, a thin record disclosed: every slide carries its own claim family)

| # | Beat | Copy core (claim-ids) | Open loop it plants |
|---|---|---|---|
| 01 Cover | Hook, share of a whole | `27%` / "of drilling rigs audited in three years, Interior says" (10 words, C20) | Audited for what? Nobody audits the part that thinks. |
| 02 Delivers | What the rule would do | "Interior's December 22nd proposal would make offshore operators assess the cybersecurity of the equipment that runs the platform" (C09, C10, C12) | Which equipment is that? |
| 03 Anatomy | OT pulled into SEMS | "OT hardware and software would join the integrity rules. Operators would drill responses to cyberattacks" (C13, C14) | What would it cost? |
| 04 Data, keepable | Interior's own estimates as a drawing title block | 64 operators assumed (C15) / $8,263,110 estimated total (C16) / $826,311 annualized (C17) / about $10,845 per company per year (C18) / 4,271 paperwork hours a year (C19) / "Interior's estimates, set on separate bases" | Is the audit that would carry this working now? |
| 05 Breather | The other half of the ruler | `50%` "of rigs had never been audited, Interior says." Small line "The rule describes a 15% audit coverage requirement" (C20, C21) | So where does Alaska sit? |
| 06 Honesty | Where Alaska is and isn't | IS: "one audit clause for exploratory drilling on the Arctic OCS" (C22), "a recorded consultation with ANCSA corporations" (C23). IS NOT: "no named sea, no Alaska project, no count of Alaska operators" (C15, C22) | Then why should an Alaskan comment? |
| 07 Close, one ask | Debate question | "Should the code that shuts a valve be audited like the valve?" Below it, small: "Comments due February 22nd, 2027. Docket MMA-2026-0174" (C11, C10). No source note. | none, it resolves |

## 3. Visual concept
**Hero structure, NEW: THE EXPLODED CONTROL STACK.** This is one real offshore control chain, drawn as an exploded axonometric on a single vertical assembly axis rising out of the topsides steel. From bottom to top: (a) a **surface safety valve**, a flanged gate valve body with bonnet, stem, a piston actuator cylinder and a position indicator, after the API 6A and 14D SSV form; (b) a **coplanar-flange pressure transmitter**, a two-compartment cylindrical head with threaded covers, a conduit entry, a coplanar flange and a 3-valve manifold, after the Rosemount 3051 class; (c) a **modular safety controller chassis** on DIN rail in an open enclosure, with a power module, a CPU with keyswitch, I/O cards carrying removable terminal blocks and ferruled wiring in slotted duct; (d) a **managed industrial Ethernet switch**, DIN-mount, with RJ45 and SFP fiber ports and a fiber patch lead; (e) an **operator console**, a sit-stand desk carrying two HMI screens. Every part is generic with no brand marks, and nothing says the rule names it.

- **Atmosphere, NEW: FLOODLIT STEEL IN SEA FOG.** One cold key floodlight sits high at upper left. Exp2 fog runs in the sky hue #16222C, and the background girders drop into it.
- **Depth:** akthree PBR (galvanized, wet steel and powder-coat presets) with an exploded offset, center-dash assembly lines (#67) between parts, ONE sharp focal plane, a blurred repoussoir I-beam flange bleeding off the frame on 02 and 03, and AKT.contactShadow on everything that meets the grating.
- **Line voice:** Drafting (58 profile-heaviest, 67, 72 leader discipline, 73 dimension call, 75 knockouts, 83 title block), butt caps throughout.
- **Palette, NEW: GALVANIZED NIGHT, SIGNAL CYAN.**
  - Base #060B11, elevation #0C1620, fog #16222C.
  - Galvanized #8C969E, wet steel #3A444C.
  - Signal cyan #3FD1E0 marks the OT layers only: network lit, status LEDs.
  - Stop red #D9483B, small, on the ESD state only.
  - Snow #F4F8FF for type.
  - Flag gold #FFC72C on the inspection tag and the ruler's 27 ticks, nowhere else.
- **Type:** Unbounded (wght 600, display, tracking -2%, the wide engineered voice) with Manrope (wght 500 body, 600 tabular labels in caps tracked +8%). This is cool and engineered, with no serif. No mono anywhere except the fixed counter and the alaskaaihq.com watermark, which breaks the JetBrains Mono run.

## 4. Continuity system
Three devices, none from 143 or 144:
- **Camera move** on one akthree scene.
- **Motif evolution: the INSPECTION TAG**, a gold card on a wire that always prints "PROPOSED".
- **The AUDIT RULER**, a vertical 100-tick dimension rule (#73) parallel to the assembly axis. It also serves as progress.
- **Explode distance** narrates: the deck starts fully exploded and ends assembled.

| Slide | Camera | Explode | Tag state | Ruler state |
|---|---|---|---|---|
| 01 | low 3/4, fov 50, horizon 26% from bottom | full | blank, wired to SSV stem | 27 gold ticks lit |
| 02 | elevated 3/4, whole stack | full | box 1 checked "ASSESS" (C12) | 27 gold, rest dim |
| 03 | dolly to controller layer, fov 38 | full, focus on (c) | 3 boxes checked: assess, integrity, exercise (C12 to C14), hung on the CPU keyswitch | shrinks to a corner gauge |
| 04 | switches to orthographic elevation | full, drawn as an ortho sheet | flattened into the title block as the revision cell "PROPOSED" | printed as the sheet's scale rule |
| 05 | far wide, stack small in fog | full | tiny, catches the light | 50 ticks drawn hollow-dashed, 15-tick dashed bracket (C21) |
| 06 | top-down plan over code map | stack absent, ghost outline only | dashed phantom tag, unchecked | absent (Alaska isn't a share) |
| 07 | eye-level, front | assembled, parts seated | blank "your comment" line, Polaris on its eyelet | sealed, all ticks steel, gold cap |

## 5. Data-in-art mappings
- **C20**: the ruler is 100 ticks, 27 are gold-filled (01, 02), and 50 are hollow-dashed "never" (05). The rest stay plain steel, unlabeled, and no third share is printed.
- **C21**: a 15-tick dashed bracket on 05, labeled with the softened wording only.
- **C15 to C19**: each sits in its own title-block cell at equal cell size, so area encodes nothing, and the cells are never divided against each other (C16 note). The "separate bases" line prints in the block.
- **C11**: the close's date takes the tag's revision cell.
- **C22**: the 06 map labels only "Arctic OCS".
- Explode distance, tag position and device count are `[design]`, and no number prints for them.

## 6. Why Alaskans will swipe to the end
The audience runs operations and policy: utility executives, Slope contractors, ANCSA corporation staff. They know a gate valve on sight, and a correctly drawn SSV and controller rack earns their respect on frame one, where a padlock would lose them. The cover is a share they can check against the audit regime they live under. Slide 06 answers the question every Alaskan reader will have ("does this hit us?") with exactly what the record says, which is rare and gets shared. The close asks an engineering question with a real date still ahead.

## 7. Feasibility and per-frame craft plan
Text lives in DOM over the fog field, routed clear of the stack. Every leader is declared in `__akLeaders` and ends on a part's own coordinates. Gold is drawn after the grade or held with `AKPOST.holdInk`. Every akthree frame needs a designed AK3D depth-weighted wireframe fallback. Geometry uses AKT lathe and extrude-with-bevel. Unbounded runs wide, so every headline goes through `AK.fitText` with maxLines 3. The silhouette test happens at 160 px before any shading.

- **01.**
  - *Mode:* lit 3D PBR, argued because the stakes are physical steel that software would govern, so the steel has to look heavy.
  - *Largest object:* the SSV, with gate body, actuator cylinder, bonnet, indicator and flanges. Its silhouette is a flanged T with a cylinder.
  - *Thirds:* top 0 to 450 holds "27%" in cols 1 to 6 and the stack's console layer at cols 8 to 12. Mid 450 to 900 holds the controller and transmitter with the ruler at col 6. Bottom 900 to 1350 holds the SSV on deck grating, which runs off both edges.
  - *Calm zone:* fog field under cols 1 to 6, rows 1 to 4.
  - *Contact shadows:* SSV flange feet on the grating.
- **02.**
  - *Mode:* lit 3D, argued because this is the establishing view of the whole chain.
  - *Largest object:* the full stack, with the operator console as its top read.
  - *Thirds:* top is the headline at cols 1 to 6 with the console at right. Mid is the controller and switch. Bottom is the transmitter, the SSV and the topsides deck with an I-beam repoussoir.
  - *Calm zone:* fog at left.
  - *Contact shadows:* SSV and console feet on the grating.
- **03.**
  - *Mode:* lit 3D macro, argued because "OT hardware" has to show terminals and wiring, the detail that makes it real.
  - *Largest object:* the controller chassis, with keyswitch CPU, I/O terminal blocks, ferrules and duct.
  - *Thirds:* top is the switch, defocused. Mid is the chassis, sharp, with the tag. Bottom is the transmitter head and conduit, defocused, running off frame.
  - *Calm zone:* the enclosure's matte back panel at cols 1 to 5.
  - *Contact shadows:* the chassis on its DIN rail inside the enclosure back.
- **04.**
  - *Mode:* flat orthographic drafting, argued because engineers file costs on drawings. Its depth move is the line-weight hierarchy plus #65 section hatch on cut faces.
  - *Largest object:* the stack elevation.
  - *Thirds:* top is the headline. Mid is the elevation with dimension calls. Bottom is the title block at cols 6 to 12, rows 6 to 8, with the elevation's base plate hatched to the edge.
  - *Calm zone:* the sheet ground behind the block, with knockouts (#75).
  - *Contact shadows:* none, because an ortho drawing carries none by convention.
- **05.**
  - *Mode:* lit 3D, wide and atmospheric, argued because a breather needs scale and air.
  - *Largest object:* the platform silhouette (jacket legs, topsides decks, flare boom) in fog, small, with the stack inside it.
  - *Thirds:* top is "50%". Mid is the platform. Bottom is lit sea swell, graded, running off frame.
  - *Calm zone:* fog sky.
  - *Contact shadows:* the legs' waterline foam ring.
  - Set `data-breather` on this slide.
- **06.**
  - *Mode:* flat code map, argued because geography is an assertion and has to be exact and checkable. Its depth move is a hillshade coast and stipple water.
  - *Largest object:* the Alaska northern coast from `ak-gazetteer.json` (geo_check), labeled only "Arctic OCS", with no wells.
  - *Thirds:* top is the IS column. Mid is the map with the dashed ghost stack offshore. Bottom is the IS NOT column on a graded sea field.
  - *Calm zone:* open water.
  - *Contact shadows:* none, because it's a plan view.
- **07.**
  - *Mode:* lit 3D, argued because the assembled machine is the rule's subject made whole.
  - *Largest object:* the assembled stack on its skid.
  - *Thirds:* top is the question. Mid is the stack. Bottom is skid, grating and tag.
  - *Calm zone:* fog at cols 1 to 6.
  - *Contact shadows:* skid feet.

Risk: the stack is tall and thin, so a top-loaded frame is the danger. Each frame is anchored by the SSV or deck in its bottom third.

## 8. Self-critique
1. Five layers of PBR equipment is the most modeling-heavy pitch in the room. If the SSV or the chassis comes out as boxes on the first build, the deck repeats No.143's anchor failure. This needs a modeling budget, or the stack should be trimmed to three parts (SSV, transmitter, controller).
2. Slide 06 leaves the hero for a map, and the ghost stack is a clever idea a scroller may not read. The honesty beat could feel bolted on unless the ghost is unmistakable at 432 px.
