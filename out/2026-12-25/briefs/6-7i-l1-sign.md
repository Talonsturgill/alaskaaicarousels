# Brief: fact-checker, sign ONE replacement spoken line, deck Reel, edition 2026-12-25
Repo /home/user/alaskaaicarousels. Facts: `out/2026-12-25/claims.json` C01 to C04 and C06. A FACT flag found that the current line 1 ("Fairbanks-area permafrost seismic phase rose zero point one two radians in the thaw and then fell back in the refreeze.") names the wrong quantity: the source measures geometric phase.
Candidates, best first:
A. "At a Fairbanks-area permafrost site, geometric phase rose zero point one two radians in the thaw and then fell back in the refreeze."
B. "In Fairbanks-area permafrost, geometric phase rose zero point one two radians in the thaw and then fell back in the refreeze."
C. "Near Fairbanks, the geometric phase of permafrost seismic noise rose zero point one two radians in the thaw and then fell back in the refreeze."
Rule on each word for word. Sign the first one that is fully supported, or write a replacement of 24 words or fewer that keeps "Fairbanks" and "permafrost" within the first seven words, numbers spelled out, no "about"-free precision the source lacks, no relation to 0.06. Line 2 then says "Now a paper with two UAF scientists reports that swing from about fifteen months of seismic noise.", so check the pair together. Also confirm the on-screen label GEOMETRIC PHASE / OF SEISMIC NOISE is fair, and that figure lines "THE AUTHORS" is a fair tag for two unnamed figures beside 0.06 RAD.
Write `out/2026-12-25/briefs/results/deck_reel_l1_sign_2.json`: {"id":"L1","text":"the exact signed line","signed":true|false,"claims":[...],"reason":"...","rejected":{"A":"why",...},"labels":{"GEOMETRIC PHASE OF SEISMIC NOISE":true|false,"THE AUTHORS":true|false}}
Reply with the signed line only.
