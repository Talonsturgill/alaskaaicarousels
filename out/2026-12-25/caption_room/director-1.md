{
  "opening_move": "QUOTE FIRST",
  "structure": "Q AND A",
  "closing_move": "PREDICTION (whether anyone trains a model on this record before the network's planned September 2027 end)",
  "caption": "\"Increased and decreased by 0.12 rad during spring thawing and autumn refreezing,\" says a December 20th abstract on Fairbanks permafrost.\n\nWhat did it hear? About 15 months of ambient seismic noise, its geometric phase rising in the thaw and falling in the refreeze.\n\nIs it the ground or the noise? The authors attribute about 0.06 radians to seasonal shifts in where the noise comes from. They point to ground changes as the larger cause.\n\nWhere is the AI? Not in this abstract. An overlapping team's February 10th preprint, not peer reviewed, used machine learning on Alaska seismic noise to classify forest cover.\n\nThe slides show muskeg through the seasons, the 0.12 and 0.06 angles drawn true, the AI line and a field card of the record.\n\nThe network is set to run until September 2027. Will anyone train a model on this record before then?\n\n#Permafrost #Seismology #FairbanksAlaska",
  "deck_summary": "The slides show muskeg through the seasons, the 0.12 and 0.06 angles drawn true, the AI line and a field card of the record.",
  "instagram_caption": "0.12 radians. A December 20th abstract says the geometric phase of ambient seismic noise near Fairbanks rose and fell by that much through spring thaw and autumn refreeze. The abstract names no machine learning. The network is set to run until September 2027.\n#Permafrost #Seismology #FairbanksAlaska",
  "hook_chars": 137,
  "total_chars": 886,
  "first_8_words": "\"Increased and decreased by 0.12 rad during spring",
  "hook_type": "verbatim abstract line, number fifth word, attribution after",
  "claim_ids_used": ["C01", "C02", "C03", "C04", "C05", "C06", "C07"],
  "claim_map": {
    "hook": "C03 (verbatim field), C01 (December 20th, the paper's subject)",
    "What did it hear": "C02 (about 15 months, ambient seismic noise), C03 (phase up in thaw, down in refreeze)",
    "Is it the ground or the noise": "C04 (the authors attribute about 0.06 radians, ground the larger cause, never called half and never subtracted)",
    "Where is the AI": "C06 AI-element note (the abstract names no machine learning), C07 (February 10th preprint, not peer reviewed, forest cover, the 86 percent left out)",
    "deck summary": "C03, C04, describing slides 01 to 06",
    "close": "C05 (is set to run until September 2027)"
  },
  "rationale": "The deck's whole argument is that a thin, honest record has to be read carefully, so opening on the abstract's own sentence and then answering the three questions a skeptical reader would ask (what did it hear, ground or noise, where is the AI) keeps every line tied to one source and puts the AI correction where people will see it. The prediction close turns the deck's 'record still running' ending into a bet readers can argue about, without inventing a local stake the claims don't support.",
  "flags_for_showrunner": [
    "The verbatim field for C03 starts lowercase ('increased'). I capitalized the first letter because a post that opens on a lowercase letter looks like a typo. If caption_check matches verbatim strings case-sensitively, change it back to 'increased'. Nothing else in the quote is altered.",
    "The common brief asks for 'the 3 canonical hashtags from brand.yaml', but config/brand.yaml lists none (it only sets hashtags_exactly 3). I picked #Permafrost #Seismology #FairbanksAlaska for this story. Swap them if a canonical set lives somewhere else.",
    "Total is about 886 of 900 chars by hand count, so very little room. If the gate counts higher, cut 'seasonal ' in the ground-or-noise answer first.",
    "'Seasons' and 'muskeg' in the deck summary describe the artwork, which the deck stamps as representative ground. Neither is a claim.",
    "The assigned move fits this story. No switch proposed."
  ]
}
