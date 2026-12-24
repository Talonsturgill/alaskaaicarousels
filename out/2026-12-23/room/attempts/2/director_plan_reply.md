The scene plan for the No.141 deck Reel is written and validates clean. Save the object below as `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json`. A scratch copy that already validates is at `/tmp/claude-0/-home-user-alaskaaicarousels/725791d5-0a6e-5ab3-a61e-84043e1461c1/scratchpad/scene_plan.json`.

```json
{
  "film_id": "noaa-seafloor-error-2026-12-23",
  "edition": "2026-12-23",
  "fps": 30,
  "proposition": "NOAA's new Gulf of Alaska seabed AI is about 12 percent off overall, about 94 percent precise on sand and mud and about 78 percent on bedrock, so its maps should print that error where people will use them.",
  "payoff_frame": "The gold 30 meter cell sitting on the boundary where the sand edge holds and the bedrock edge breaks, with SAND AND MUD 94 and BEDROCK 78 tagged on either side (slide 03's split, drawn to scale).",
  "hook_question": "Where on the Gulf floor does that 12 percent error actually sit?",
  "hook_answered_at_s": 27.918,
  "voice": {"sha256": "72e21304382cc3d78ca52d27e3a3f41d935a5cf97ede48b40db5980ad3a9c09f", "timing": "out/2026-12-23/room/voice_timing.json", "lead_s": 0.15, "gap_s": 0.3},
  "stake": {"words": "12 percent error", "on_screen_s": 0.616, "shot_id": "s1-a"},
  "protagonist": {"cast_id": "deckhand", "named_in_line": "l2", "objective": "Set gear on the right bottom inside one 30 meter cell.", "obstacle": "A map that gives sand and rock one error number between them."},
  "cast": [
    {"cast_id": "deckhand", "role": "You, the viewer who fishes the Gulf floor, working a wheelhouse plotter", "named_in_line": "l2", "named_words": "you get"}
  ],
  "key_idea_metaphors": {
    "candidates": [
      "One 30 meter cell split down the sand and rock boundary, each edge printing its own number (the deck's slide 03 split, the payoff frame).",
      "A rust error haze laid evenly over the floor that lifts off the sand and pools in the bedrock ridge.",
      "Two stacks of 100 called tiles checked by a ping, 6 flipping on the sand stack and 22 on the rock stack."
    ],
    "pick": "All three are used in sequence, each on its own line, because each does a different job. The haze carries the overall 12 percent (l1, l4, l5) and shows the average hiding the error. The flipping tiles make precision physical (l4, l5) without printing any figure the voice doesn't say. The split cell is the payoff because it's the one image a fisher or a manager would actually read off a map, and it's the deck's own art, so the Reel and the carousel land on the same frame."
  },
  "notes": "Kit bindings for the render phase. Scene gulf is a custom component V141GulfRelief: the real npacific and ak-kodiak DEM in plan view, lit by the az 315 key inside the ping pool, coast and the GULF OF ALASKA label placed with akProject from assets/geo/ak-gazetteer.json and declared for geo_check. No substrate fill is ever laid on the real map, only ice neatlines, the rust error haze and the gold cell mark. Scenes plotter, grid and bank are procedural seabed drawn to scale (custom V141Plotter, V141CellGrid, V141Bank) with kit.tag ILLUSTRATION, TO SCALE, hidden on the real-map shots s1-a to s1-c and the descent's first half in s2-c. Scene wheelhouse is a custom V141Wheelhouse: console, a dark window over water, the plotter screen, and the kit's deckhand rig standing at it (marine work, inside the card). Gold #FFC72C only on the 30 m cell and its point and ring. The 6 and 22 flipping tiles are counted visually and never printed. No scale bar figures (no number on screen the voice doesn't say). Adjacent pairs: s1-a/s1-b the number then the maker; s1-c/s2-a the whole Gulf then the one person who uses it; s2-b/s2-c the plotter's map then how fine it really is; s3-a/s3-b agreement tile by tile then the same steady wash over sand and rock alike; s3-b/s4-a steady then peeled (contrast, the turn); s4-c/s5-a 94 against 78 across one boundary (contrast); s5-b/s5-c the haze leaving the sand then where it lands (cause); s5-c/s6-a error on the rock then the person standing over that rock; s6-a/s6-b the plotter's cell then the same cell on the floor (scale); s6-b/s6-c one edge then both. Music: video_kit.py music --voice writes the track, beat grid and downbeats and snaps the cuts; edits_on_downbeats stays false until snap proves it.",
  "beats": [
    {
      "beat_id": "b1",
      "summary": "NOAA Fisheries said on December 22nd that its new AI maps of the Gulf of Alaska floor carry about 12 percent error.",
      "link_to_next": "BUT",
      "lines": [
        {
          "line_id": "l1",
          "text": "About 12 percent error marks NOAA Fisheries' new AI map of the Gulf of Alaska floor.",
          "start_s": 0.15, "end_s": 5.74,
          "accent_word": "12", "accent_word_s": 0.616,
          "claim_ids": ["C01", "C02"],
          "shots": [
            {
              "shot_id": "s1-a", "start_s": 0.0, "duration_s": 2.246,
              "purpose": "Hook. Puts the error figure on the whole Gulf floor at once, so the stake has a size and a place before a word of context.",
              "framing": "wide", "scene": "gulf",
              "what_the_viewer_sees": "Frame 0 is already the whole Gulf of Alaska floor in plan view, shelf and trench lit in one raking pool, a gold point inside a small gold ring on the Kodiak shelf, and an ice sonar ping ring already expanding out of it. On '12' a rust error haze spreads across the entire shelf and the tag ABOUT 12% ERROR locks beside it.",
              "what_it_adds_beyond_the_words": "How much seabed the figure covers, shelf to trench, and the single spot the film will come back to.",
              "action": {"who": "rust error haze", "verb": "spreads across the shelf and locks", "peak_s": 0.616, "peak_word": "12"},
              "characters": [],
              "props_and_labels": [
                {"id": "gold-cell", "carries_words": "the Gulf of Alaska floor"},
                {"id": "sonar-ping", "carries_words": "map of the Gulf of Alaska floor"},
                {"id": "lbl-error", "carries_words": "12 percent error", "text_on_screen": "ABOUT 12% ERROR"}
              ],
              "camera": {"angle": "overhead", "move": "slow push in", "motivated_by": "Toward the gold point the ping comes from, the place the error will be read.", "easing": "cubic-bezier(0.2, 0, 0, 1)"},
              "carry_into_next_cut": "Held anchor: the gold point keeps its screen position into the push down to the shelf.",
              "transition": "match cut",
              "sound": [{"type": "sfx", "what": "low sonar ping", "at_s": 0.616, "why": "The map is made of sound and the error figure is the stake, so the ping lands with the number."}],
              "caption_chunk": "About 12 percent error marks"
            },
            {
              "shot_id": "s1-b", "start_s": 2.246, "duration_s": 2.096,
              "purpose": "Names who made the map and shows the AI building it as a lattice of cells along a survey track.",
              "framing": "medium", "scene": "gulf",
              "what_the_viewer_sees": "Closer on the Kodiak shelf. The map's title block inks NOAA FISHERIES in the corner, then on 'AI' an ice lattice of tiny cells races out along a survey track line across the shelf.",
              "what_it_adds_beyond_the_words": "The model's output is a lattice of small cells laid along a survey track, cell by cell.",
              "action": {"who": "ice cell lattice", "verb": "races out along the survey track", "peak_s": 3.411, "peak_word": "AI"},
              "characters": [],
              "props_and_labels": [
                {"id": "lbl-noaa", "carries_words": "NOAA Fisheries", "text_on_screen": "NOAA FISHERIES", "at_s": 2.479},
                {"id": "cell-lattice", "carries_words": "new AI map"},
                {"id": "gold-cell", "carries_words": "map of the Gulf"}
              ],
              "camera": {"angle": "medium", "move": "truck along the track", "motivated_by": "Following the lattice as the AI lays it down."},
              "carry_into_next_cut": "Continued motion: the lattice is still spreading as the camera tilts up off it.",
              "transition": "cut on action",
              "sound": [],
              "caption_chunk": "NOAA Fisheries' new AI map of the"
            },
            {
              "shot_id": "s1-c", "start_s": 4.342, "duration_s": 1.698,
              "purpose": "Shows the map's reach and that it describes the floor itself, its relief, not a flat chart.",
              "framing": "wide", "scene": "gulf",
              "what_the_viewer_sees": "The camera tilts from plan view to a low oblique. GULF OF ALASKA inks over the water on 'Alaska', and on 'floor' the lattice drapes down over the shelf break and trench wall in relief.",
              "what_it_adds_beyond_the_words": "Relief: the lattice drapes over shelf breaks and the trench wall, so the map follows terrain.",
              "action": {"who": "cell lattice", "verb": "drapes over the shelf break", "peak_s": 5.507, "peak_word": "floor"},
              "characters": [],
              "props_and_labels": [
                {"id": "lbl-gulf", "carries_words": "Gulf of Alaska", "text_on_screen": "GULF OF ALASKA", "at_s": 4.808},
                {"id": "cell-lattice", "carries_words": "floor"}
              ],
              "camera": {"angle": "wide", "move": "tilt down to oblique", "motivated_by": "Revealing the floor's relief the voice names."},
              "carry_into_next_cut": "Sound bridge: the wheelhouse engine hum pre-laps under the map, and the lattice's ice lines match the plotter's ice grid.",
              "transition": "hard cut",
              "sound": [{"type": "ambience", "what": "wheelhouse engine hum", "at_s": 5.84, "why": "J cut. The boat is heard before it is seen, so the place change isn't a reset."}],
              "caption_chunk": "Gulf of Alaska floor"
            }
          ]
        }
      ]
    },
    {
      "beat_id": "b2",
      "summary": "In return for that error you get habitat maps drawn from sonar in cells finer than 30 meters.",
      "link_to_next": "THEREFORE",
      "lines": [
        {
          "line_id": "l2",
          "text": "In return you get habitat maps drawn from sonar in cells finer than 30 meters.",
          "start_s": 6.04, "end_s": 11.53,
          "accent_word": "30", "accent_word_s": 10.532,
          "claim_ids": ["C09", "C06"],
          "shots": [
            {
              "shot_id": "s2-a", "start_s": 6.04, "duration_s": 2.495,
              "purpose": "Puts the 'you' on screen, the person at sea who gets the map, so the trade has someone on the receiving end.",
              "framing": "medium", "scene": "wheelhouse",
              "what_the_viewer_sees": "A deckhand at a night wheelhouse console, already reaching for the dark plotter. On 'get' the deckhand taps it and the screen blooms with a habitat map.",
              "what_it_adds_beyond_the_words": "Who receives it: a deckhand at sea, on a plotter in a wheelhouse at night.",
              "action": {"who": "deckhand", "verb": "taps the plotter awake", "peak_s": 7.038, "peak_word": "get"},
              "characters": [
                {"cast_id": "deckhand", "acts_on_words": "you get", "verb": "reaches and taps the plotter awake", "peak_s": 7.038, "objective": "See what the bottom is made of before setting gear.", "obstacle": "A dark shelf under the hull the eye can't reach.", "entrance": "E1", "eyeline": "the plotter screen", "pose_card_meaning": "working, focused", "pose_swaps": [{"at_s": 7.038, "on_word": "get", "pose": "tap"}]}
              ],
              "props_and_labels": [{"id": "plotter", "carries_words": "habitat maps"}],
              "camera": {"angle": "medium", "move": "push in", "motivated_by": "Toward the screen the deckhand wakes, where the map arrives."},
              "carry_into_next_cut": "Eyeline: the deckhand looks down at the screen and the next shot is that screen from the deckhand's eyes.",
              "transition": "cut on action",
              "sound": [],
              "caption_chunk": "In return you get habitat maps drawn"
            },
            {
              "shot_id": "s2-b", "start_s": 8.535, "duration_s": 0.999,
              "purpose": "Shows how the map is drawn, a sonar fan reading the bottom from the hull.",
              "framing": "insert", "scene": "plotter",
              "what_the_viewer_sees": "The plotter screen from the deckhand's eyes. A sonar fan sweeps down from the hull icon on 'sonar' and the seabed fills in sand, mud and rock behind it.",
              "what_it_adds_beyond_the_words": "The fan sweeps beneath the hull icon and the bottom fills in behind it, in three earth colours.",
              "action": {"who": "sonar fan", "verb": "sweeps under the hull and fills the bottom", "peak_s": 8.785, "peak_word": "sonar"},
              "characters": [],
              "props_and_labels": [{"id": "sonar-fan", "carries_words": "sonar"}, {"id": "plotter", "carries_words": "maps drawn from sonar"}],
              "camera": {"angle": "pov", "move": "hold with breath", "motivated_by": "The deckhand's look at the screen."},
              "carry_into_next_cut": "Match: the plotter's seabed becomes the real descent, the camera dives into the screen.",
              "transition": "match cut",
              "sound": [{"type": "sfx", "what": "sonar sweep chirp", "at_s": 8.785, "why": "The voice names sonar as the source, so the instrument is heard as the fan moves."}],
              "caption_chunk": "from sonar in"
            },
            {
              "shot_id": "s2-c", "start_s": 9.534, "duration_s": 2.296,
              "purpose": "Makes 'finer than 30 meters' a felt size by diving from the shelf to one cell.",
              "framing": "overhead", "scene": "grid",
              "what_the_viewer_sees": "The camera dives straight down through nested ice neatline boxes, each about ten times closer, until a grid of seabed cells fills the frame and a gold square snaps around one cell on '30', tagged FINER THAN 30 M.",
              "what_it_adds_beyond_the_words": "How small one cell is against the whole shelf, through several nested zoom steps.",
              "action": {"who": "gold cell outline", "verb": "snaps around one cell", "peak_s": 10.532, "peak_word": "30"},
              "characters": [],
              "props_and_labels": [
                {"id": "gold-cell", "carries_words": "30 meters"},
                {"id": "neatlines", "carries_words": "cells finer"},
                {"id": "lbl-30m", "carries_words": "finer than 30 meters", "text_on_screen": "FINER THAN 30 M"}
              ],
              "camera": {"angle": "overhead", "move": "crane down through the nested boxes", "motivated_by": "The descent reveals the cell the voice measures.", "peak_s": 10.532},
              "carry_into_next_cut": "Held anchor: the gold cell keeps its place as the grid around it changes.",
              "transition": "match cut",
              "sound": [],
              "caption_chunk": "cells finer than 30 meters"
            }
          ]
        }
      ]
    },
    {
      "beat_id": "b3",
      "summary": "Detail that fine is only worth planning around if it holds still, and different survey years agree 95 percent of the time at similar locations.",
      "link_to_next": "BUT",
      "lines": [
        {
          "line_id": "l3",
          "text": "Different survey years agree 95 percent of the time at similar locations.",
          "start_s": 11.83, "end_s": 16.67,
          "accent_word": "95", "accent_word_s": 13.443,
          "claim_ids": ["C10"],
          "shots": [
            {
              "shot_id": "s3-a", "start_s": 11.83, "duration_s": 2.535,
              "purpose": "Proof the map holds still. Two years' readings of the same 100 cells lock together, so 95 percent reads as tiles that match.",
              "framing": "overhead", "scene": "grid",
              "what_the_viewer_sees": "The camera eases back to a ten by ten grid with the gold cell in it. A second survey year's grid, in a paler ice, lowers onto the first, and on '95' the tiles lock: 95 glow matched, 5 keep a thin rust outline. The tag 95% AGREE inks beside the grid.",
              "what_it_adds_beyond_the_words": "Agreement checked tile by tile, with 5 of 100 tiles left unmatched and visible.",
              "action": {"who": "second year's grid", "verb": "lowers and locks onto the first", "peak_s": 13.443, "peak_word": "95"},
              "characters": [],
              "props_and_labels": [
                {"id": "grid-year-a", "carries_words": "Different survey years"},
                {"id": "grid-year-b", "carries_words": "Different survey years"},
                {"id": "gold-cell", "carries_words": "similar locations"},
                {"id": "lbl-95", "carries_words": "agree 95 percent", "text_on_screen": "95% AGREE"}
              ],
              "camera": {"angle": "overhead", "move": "pull out", "motivated_by": "Revealing the 100 cells the second year is laid over."},
              "carry_into_next_cut": "Continued motion: the pull out keeps going into the wide.",
              "transition": "cut on action",
              "sound": [{"type": "sfx", "what": "soft lock click", "at_s": 13.443, "why": "The two years agree, and the click is the moment they fit."}],
              "caption_chunk": "Different survey years agree 95 percent"
            },
            {
              "shot_id": "s3-b", "start_s": 14.365, "duration_s": 2.605,
              "purpose": "Sets up the turn. The steady number washes evenly over sand and rock alike, so the viewer sees one figure covering two kinds of bottom.",
              "framing": "wide", "scene": "bank",
              "what_the_viewer_sees": "Low oblique over the bank, half pale rippled sand, half dark bedrock ridge, the gold cell on the line between them. An even ice wash rolls across both halves and settles flat on 'locations'.",
              "what_it_adds_beyond_the_words": "The bank under the grid is half sand, half bedrock, and the steady wash treats both halves the same.",
              "action": {"who": "ice agreement wash", "verb": "rolls evenly over sand and rock", "peak_s": 15.979, "peak_word": "locations"},
              "characters": [],
              "props_and_labels": [
                {"id": "agreement-wash", "carries_words": "at similar locations"},
                {"id": "gold-cell", "carries_words": "similar locations"}
              ],
              "camera": {"angle": "wide", "move": "crane down to oblique", "motivated_by": "Revealing what the grid sits on, the sand and the rock."},
              "carry_into_next_cut": "Hard cut, topic turn on 'But'.",
              "transition": "hard cut, topic turn",
              "sound": [],
              "caption_chunk": "of the time at similar locations"
            }
          ]
        }
      ]
    },
    {
      "beat_id": "b4",
      "summary": "That steady overall number hides where the error lives, because the model's sand and mud calls are about 94 percent precise.",
      "link_to_next": "BUT",
      "lines": [
        {
          "line_id": "l4",
          "text": "But that number hides the error because sand and mud calls are about 94 percent precise.",
          "start_s": 16.97, "end_s": 22.53,
          "accent_word": "hides", "accent_word_s": 17.897,
          "claim_ids": ["C03", "C02"],
          "shots": [
            {
              "shot_id": "s4-a", "start_s": 16.97, "duration_s": 2.548,
              "purpose": "The turn. The steady wash peels off and the error from the opening is underneath, lying unevenly.",
              "framing": "medium", "scene": "bank",
              "what_the_viewer_sees": "Closer on the bank. On 'hides' the even ice wash peels back like a lifted sheet, and the rust error haze from the first shot lies underneath, thin in places and thick in others.",
              "what_it_adds_beyond_the_words": "Under the steady wash the rust haze lies uneven, thin in places and thick in others.",
              "action": {"who": "ice agreement wash", "verb": "peels back off the bank", "peak_s": 17.897, "peak_word": "hides"},
              "characters": [],
              "props_and_labels": [
                {"id": "agreement-wash", "carries_words": "that number"},
                {"id": "error-haze", "carries_words": "hides the error"}
              ],
              "camera": {"angle": "medium", "move": "push in", "motivated_by": "Toward what the peel reveals.", "peak_s": 17.897},
              "carry_into_next_cut": "Continued motion: the peel's edge sweeps toward the sand half and the cut follows it down.",
              "transition": "cut on action",
              "sound": [{"type": "sfx", "what": "low peel whoosh", "at_s": 17.897, "why": "The turn. The steady number lifts to show the error it covered."}],
              "caption_chunk": "But that number hides the error because"
            },
            {
              "shot_id": "s4-b", "start_s": 19.518, "duration_s": 0.927,
              "purpose": "Shows what a 'call' is, the model stamping a bottom type onto each tile.",
              "framing": "insert", "scene": "grid",
              "what_the_viewer_sees": "Tight on the sand half: 100 tiles, and on 'calls' the model stamps SAND AND MUD onto them in one ice ripple.",
              "what_it_adds_beyond_the_words": "A call is a stamp on each tile, the model's guess written onto 100 tiles at once.",
              "action": {"who": "model's stamp", "verb": "stamps 100 tiles", "peak_s": 20.213, "peak_word": "calls"},
              "characters": [],
              "props_and_labels": [{"id": "lbl-sandmud-call", "carries_words": "sand and mud calls", "text_on_screen": "SAND AND MUD"}],
              "camera": {"angle": "insert", "move": "hold with breath", "motivated_by": "Let the stamp ripple read."},
              "carry_into_next_cut": "Continued motion: the ripple ends and a check ping starts across the same tiles.",
              "transition": "cut on action",
              "sound": [],
              "caption_chunk": "sand and mud calls"
            },
            {
              "shot_id": "s4-c", "start_s": 20.445, "duration_s": 2.385,
              "purpose": "Makes 94 percent precision physical: of 100 sand calls, only a few turn out wrong.",
              "framing": "close", "scene": "grid",
              "what_the_viewer_sees": "A check ping crosses the 100 stamped tiles. On '94' six of them flip to show dark rock underneath and the other 94 hold, and the tag 94% inks under SAND AND MUD.",
              "what_it_adds_beyond_the_words": "How few: six wrong tiles out of a hundred, rock hiding where sand was called.",
              "action": {"who": "check ping", "verb": "flips six wrong tiles", "peak_s": 21.14, "peak_word": "94"},
              "characters": [],
              "props_and_labels": [
                {"id": "tiles-sand", "carries_words": "sand and mud calls"},
                {"id": "lbl-94", "carries_words": "94 percent precise", "text_on_screen": "94%"}
              ],
              "camera": {"angle": "close", "move": "slow push", "motivated_by": "Toward the flipped tiles the number counts."},
              "carry_into_next_cut": "Whip across the boundary to the rock half, the same 100 tile layout on the other side.",
              "transition": "whip",
              "sound": [],
              "caption_chunk": "are about 94 percent precise"
            }
          ]
        }
      ]
    },
    {
      "beat_id": "b5",
      "summary": "Its bedrock calls are only about 78 percent precise, so the error sits on the rock.",
      "link_to_next": "THEREFORE",
      "lines": [
        {
          "line_id": "l5",
          "text": "Bedrock calls are only about 78 percent precise so the error sits on the rock.",
          "start_s": 22.83, "end_s": 28.16,
          "accent_word": "78", "accent_word_s": 24.768,
          "claim_ids": ["C04"],
          "shots": [
            {
              "shot_id": "s5-a", "start_s": 22.83, "duration_s": 2.907,
              "purpose": "The contrast. The same check on 100 bedrock calls flips far more tiles, so 78 against 94 is seen, not just heard.",
              "framing": "close", "scene": "grid",
              "what_the_viewer_sees": "Reverse across the boundary: 100 tiles stamped BEDROCK, the check ping crosses them, and on '78' twenty two flip to show pale sand underneath. BEDROCK 78% inks beside them.",
              "what_it_adds_beyond_the_words": "Side by side with the sand tiles, the rock tiles lose many more, wrong calls spread across the stack.",
              "action": {"who": "check ping", "verb": "flips twenty two wrong tiles", "peak_s": 24.768, "peak_word": "78"},
              "characters": [],
              "props_and_labels": [
                {"id": "tiles-rock", "carries_words": "Bedrock calls"},
                {"id": "lbl-bedrock", "carries_words": "about 78 percent precise", "text_on_screen": "BEDROCK 78%"}
              ],
              "camera": {"angle": "reverse", "move": "hold with breath", "motivated_by": "Matching s4-c's framing from the other side so the two stacks compare."},
              "carry_into_next_cut": "Continued motion: rust haze rises off the flipped tiles and the cut follows it.",
              "transition": "cut on action",
              "sound": [{"type": "sfx", "what": "tile flip clatter", "at_s": 24.768, "why": "The weak bedrock calls turn over, and the sound is the count."}],
              "caption_chunk": "Bedrock calls are only about 78 percent"
            },
            {
              "shot_id": "s5-b", "start_s": 25.737, "duration_s": 1.363,
              "purpose": "Shows the error leaving the sand side, the first half of where it sits.",
              "framing": "close", "scene": "bank",
              "what_the_viewer_sees": "Back on the bank, close on the sand half. On 'error' the rust haze lifts off the rippled sand and drifts toward the ridge.",
              "what_it_adds_beyond_the_words": "The sand ripples come clear as the haze lifts and moves toward the ridge.",
              "action": {"who": "rust error haze", "verb": "lifts off the sand", "peak_s": 26.706, "peak_word": "error"},
              "characters": [],
              "props_and_labels": [{"id": "error-haze", "carries_words": "the error"}],
              "camera": {"angle": "close", "move": "pan toward the ridge", "motivated_by": "Following the haze as it moves."},
              "carry_into_next_cut": "Continued motion: the haze is mid drift when the camera widens.",
              "transition": "cut on action",
              "sound": [],
              "caption_chunk": "precise so the error"
            },
            {
              "shot_id": "s5-c", "start_s": 27.1, "duration_s": 1.4,
              "purpose": "Answers the hook question. The error settles on the bedrock ridge.",
              "framing": "wide", "scene": "bank",
              "what_the_viewer_sees": "Wide on the whole bank. On 'rock' the rust haze pools into the dark bedrock ridge, and the sand half lies clean beside it, the gold cell on the line between.",
              "what_it_adds_beyond_the_words": "Which ground on the bank holds it: the ridge, with clean sand beside it and the gold cell on the line.",
              "action": {"who": "rust error haze", "verb": "pools into the bedrock ridge", "peak_s": 27.918, "peak_word": "rock"},
              "characters": [],
              "props_and_labels": [
                {"id": "error-haze", "carries_words": "sits on the rock"},
                {"id": "bedrock-ridge", "carries_words": "the rock"},
                {"id": "gold-cell", "carries_words": "the rock"}
              ],
              "camera": {"angle": "wide", "move": "pull out (reveal)", "motivated_by": "Revealing the whole bank so the haze's resting place reads.", "peak_s": 27.918},
              "carry_into_next_cut": "Sound bridge: the wheelhouse hum pre-laps through the 0.7 s pause, and the gold cell carries into the plotter.",
              "transition": "hard cut",
              "sound": [{"type": "ambience", "what": "wheelhouse engine hum", "at_s": 28.3, "why": "J cut into the payoff line, the boat heard before it's seen."}],
              "caption_chunk": "sits on the rock"
            }
          ]
        }
      ]
    },
    {
      "beat_id": "b6",
      "summary": "The 30 meter cell you fish, permit or protect should carry 94 on its sand edge and 78 on its rock edge, printed on the map where you use it.",
      "link_to_next": "END",
      "lines": [
        {
          "line_id": "l6",
          "text": "So the 30 meter cell you fish or protect should print 94 on its sand edge and 78 on its rock.",
          "start_s": 28.86, "end_s": 35.22,
          "accent_word": "print", "accent_word_s": 32.04,
          "claim_ids": ["C03", "C04", "C09"],
          "shots": [
            {
              "shot_id": "s6-a", "start_s": 28.5, "duration_s": 3.295,
              "purpose": "Brings the error back to the person who uses the cell, fishing it or protecting it.",
              "framing": "close", "scene": "wheelhouse",
              "what_the_viewer_sees": "Over the deckhand's shoulder at the plotter. On '30' the gold cell lights on the screen; on 'fish' the deckhand leans in and taps it; on 'protect' a dashed ice boundary rings the same cell.",
              "what_it_adds_beyond_the_words": "Both uses land on one cell on a working plotter, a finger for the catch and a dashed ring for the closure.",
              "action": {"who": "deckhand", "verb": "leans in and taps the gold cell", "peak_s": 30.817, "peak_word": "fish"},
              "characters": [
                {"cast_id": "deckhand", "acts_on_words": "you fish", "verb": "leans in and taps the gold cell", "peak_s": 30.817, "objective": "Pick which edge of the cell to set gear on.", "obstacle": "The plotter gives the cell one error number for sand and rock alike.", "entrance": "E1", "eyeline": "the gold cell on the plotter", "pose_card_meaning": "weighing a call", "pose_swaps": [{"at_s": 30.817, "on_word": "fish", "pose": "lean and tap"}]}
              ],
              "props_and_labels": [
                {"id": "gold-cell", "carries_words": "the 30 meter cell", "at_s": 29.349},
                {"id": "protect-ring", "carries_words": "protect", "at_s": 31.306},
                {"id": "plotter", "carries_words": "cell you fish"}
              ],
              "camera": {"angle": "close", "move": "push in", "motivated_by": "Toward the cell the deckhand touches.", "peak_s": 30.817},
              "carry_into_next_cut": "Match cut: the gold cell under the fingertip holds its screen position and becomes the gold cell on the seabed.",
              "transition": "match cut",
              "sound": [],
              "caption_chunk": "So the 30 meter cell you fish or protect"
            },
            {
              "shot_id": "s6-b", "start_s": 31.795, "duration_s": 0.979,
              "purpose": "Shows what 'print' means on the map: the cell's sand edge carries its own number.",
              "framing": "insert", "scene": "bank",
              "what_the_viewer_sees": "The gold cell at true scale on the seabed, sand ripples on one side. On 'print' its sand edge inks in ice and SAND AND MUD 94 prints beside it.",
              "what_it_adds_beyond_the_words": "The number belongs to one edge of the cell, written along the ripples where the sand is.",
              "action": {"who": "ice ink", "verb": "lines the cell's sand edge", "peak_s": 32.04, "peak_word": "print"},
              "characters": [],
              "props_and_labels": [
                {"id": "gold-cell", "carries_words": "the 30 meter cell"},
                {"id": "lbl-sand-edge", "carries_words": "print 94 on its sand edge", "text_on_screen": "SAND AND MUD 94", "at_s": 32.285}
              ],
              "camera": {"angle": "insert", "move": "hold with breath", "motivated_by": "Let the print land and read."},
              "carry_into_next_cut": "Continued motion: the camera starts to pull back over the boundary from the sand edge.",
              "transition": "cut on action",
              "sound": [],
              "caption_chunk": "should print 94"
            },
            {
              "shot_id": "s6-c", "start_s": 32.774, "duration_s": 2.926,
              "purpose": "Payoff hold. The whole cell with both numbers, the reading the map should carry.",
              "framing": "wide", "scene": "bank",
              "what_the_viewer_sees": "The camera pulls back across the boundary until the whole gold cell reads, sand ripples on one side and fractured bedrock on the other. On '78' BEDROCK 78 prints on the rock edge; on 'rock' the small gold ring from frame 0 closes around the cell and holds to the last frame.",
              "what_it_adds_beyond_the_words": "Both edges of one cell at once, the payoff frame drawn to scale, ringed like the opening mark.",
              "action": {"who": "ice ink", "verb": "prints BEDROCK 78 on the rock edge", "peak_s": 33.997, "peak_word": "78"},
              "characters": [],
              "props_and_labels": [
                {"id": "gold-cell", "carries_words": "the 30 meter cell"},
                {"id": "lbl-sand-edge", "carries_words": "94 on its sand edge", "text_on_screen": "SAND AND MUD 94"},
                {"id": "lbl-rock-edge", "carries_words": "78 on its rock", "text_on_screen": "BEDROCK 78"},
                {"id": "gold-ring", "carries_words": "its rock", "at_s": 34.975}
              ],
              "camera": {"angle": "wide", "move": "pull out (reveal)", "motivated_by": "Revealing the rock edge so both numbers read in one frame.", "peak_s": 33.997},
              "hold": "payoff hold from 33.997 to the last frame",
              "carry_into_next_cut": "Loop: the gold ring closing on the cell is the gold point and ring of frame 0, so the replay drops back to the Gulf and the ping.",
              "transition": "hard cut, end",
              "sound": [{"type": "sfx", "what": "ink press tick", "at_s": 33.997, "why": "78 lands on the rock edge, the payoff number."}],
              "caption_chunk": "on its sand edge and 78 on its rock"
            }
          ]
        }
      ]
    }
  ],
  "music": {
    "track_id": "pending, written by video_kit.py music",
    "in_at_frame": 0,
    "ending": "The track's real ending lands on the last frame.",
    "real_ending": true,
    "edits_on_downbeats": false
  },
  "ending": {
    "last_line_id": "l6",
    "loops_to_frame_0": "The gold ring closes on the gold cell on the last frame, the same gold point and ring that sits on the Kodiak shelf at frame 0, so the replay drops straight back into the Gulf and the ping."
  },
  "length_s": 35.7
}
```

**Validate:** `python3 scripts/scene_plan.py validate <scratch> --voice out/2026-12-23/room/voice_timing.json` printed `scene_plan: PASS, 0 hard fails, 1 scored notes` (exit 0). The note is A8, because music edits aren't on downbeats yet. The first run had one hard fail (P4 on the s5-a label's carries_words), and I fixed it.

**What changed since last round:** this is the first plan, so there is no earlier round. The beats, narration and voice are locked and I didn't touch them.

**My self-score, for `self_score.json` (my check, not the judge's score):**
```json
{"hard_fails": "all clear on the plan; A1 A3 M1 T1 T4 T5 D4 are n/a until render",
 "items": {"hook_test": true, "hook_concrete_noun": true, "hook_answered": true, "first_change_1_5s": true, "nothing_off_hook": true,
  "links_but_therefore": true, "stake_line": true, "one_fact_per_sentence": false, "three_metaphors": true,
  "adds_beyond_words": true, "no_static_line_over_3s": true, "one_signal_per_word": true, "pairs_mean": true, "sound_off_ease": true,
  "verb_objective_obstacle": true, "entrances_fit": true, "recurring_job": true, "moving_holds_one_focal": true,
  "lengths_vary_payoff_hold": true, "half_cuts_carry": true, "ambient_quarter": true, "j_l_cuts": true,
  "effects_count_reason": true, "downbeats_real_ending": false, "pace_pause": true, "loops_to_frame_0": true, "length_l3": false},
 "total": 92,
 "no_fields": {"one_fact_per_sentence": "beats[5].lines[0].text, line 6 has three number runs (30, 94, 78) in the locked voice",
  "downbeats_real_ending": "music.edits_on_downbeats is false until video_kit.py music --voice snaps the cuts",
  "length_l3": "length_s 35.7, and the locked voice alone runs 35.22 s"}}
```

Two of the three lost points come from the locked voice, so the plan can't fix them: line 6's three numbers and the runtime over 35 s. The third clears once the main session runs `video_kit.py music --voice` and validates again.

There's one more risk the preflight measures. Line 2 opens "In return", which has none of the BUT turn words in its first five words. The beats call that link BUT, so I marked `links_but_therefore` yes, but `film_preflight` may still take the 5 points.

**Before render:**
- **Custom components.** The office set can't stage this film, so the render phase has to build V141GulfRelief, V141Plotter, V141CellGrid, V141Bank and V141Wheelhouse. The plan's `notes` field gives the binding details.
- **Gulf label.** GULF OF ALASKA comes from the gazetteer through akProject and needs a geo_check declaration.
- **Kodiak.** The Kodiak shelf is drawn but not labelled, because nobody says "Kodiak" and P4 wants every label to carry spoken words.

Rule ids that shaped it:
- **H1, H3, H8:** frame 0 is the lit Gulf with a ping already moving, and 12% lands at 0.616 s. NOAA FISHERIES is on screen at 2.479 s.
- **P2:** every shot peaks on a word.
- **R2:** the 10 s windows were checked.
- **R4:** no three angles in a row are the same.
- **R7:** cut on action is 8 of 16 cuts.
- **C1, C2:** the deckhand is cast as the "you" named in l2.
- **L1, L2:** the gold cell and ring at frame 0 and on the last frame make the loop.
- **Preflight FACT:** no number appears on screen that the voice doesn't say.
