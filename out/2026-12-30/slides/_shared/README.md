No.149 shared slide sources. Owner of this folder: the WATER runner (slides 01, 04, 05, 08, 09).
The DESK runner (02, 03, 06, 07) reads tokens.css and never edits files here; ask in HANDOFF.

- tokens.css: palette vars, .disp / .body / .mon / .kicker / .lab / .tagmono, #art (z 1),
  #grain (z 2), .t type (z 5), fixtures .fx (z 6).
- In each slide put inside <style>:  /* @@SHARED tokens.css BEGIN */ /* @@SHARED tokens.css END */
  then run `python3 out/2026-12-30/slides/_shared/sync.py slide-NN.html` (fills the markers).
- Fixture markup (copy exactly, bespoke_check strips the counter line):
  <div class="fx" data-decorative><div class="abs mon counter">02 / 09</div><div class="abs mon foot" id="coord">61°13'N 149°54'W</div><div class="abs mon foot" id="site">alaskaaihq.com</div></div>
  Light frames (05, 09) add class "light" to .fx.
- Kicker: <div class="kicker" data-copy="kicker">...</div> (cap-top y 112).
- Water world module: assets/js/akchain.js (committed, loaded by src, so bespoke_check reads it as house furniture). Desk slides do not load it. Grain: AK.grainOn(#grain,{size:280,strength:46,seed}) (overlay, opacity set per slide).
