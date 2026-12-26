# Velocity copy, common context (2026-12-25 run, all three editions)

You are one copy agent for ONE velocity edition. You write every platform's caption for that edition
only, from its claims, and you end when `velocity.py copy-check` passes. You never publish, never
run `velocity_publish.py`, never start a judge round, never touch the film, the room, narration.json
or claims.json, and never read another edition's folder.

Worktree (every command runs from here): `/home/user/velocity-worktree`
Run checkout (read only): `/home/user/alaskaaicarousels`

## Read first (only these parts)
- `/home/user/velocity-worktree/prompts/velocity_routine.md`: `## THE BAR` through the end of
  `### THE AI TELLS` (about lines 145 to 211), rule 6 and the VOICE MODE bullet under
  `## The rules that make this lane safe to run alone` (about lines 255 to 296), the first
  paragraph of `## Phase 3` (number first, Instagram at most 55 words, no brand claims), and the
  `**Copy.**` paragraph at the end of Phase 3 (about lines 514 to 527).
- Platform rules (lengths, hashtags, YouTube title and description, Pinterest title and
  description, Telegram shape, Bluesky and Threads limits):
  `/home/user/velocity-worktree/prompts/routine_instructions.md`, `### X (Twitter)` (about line
  767) to `### X series`, and `### Threads, Bluesky, Pinterest, Telegram and Discord` (about line
  872) to `### Stories`. For LinkedIn's first comment read lines 682 to 694 and 714 to 730 there.
  Number first and short Instagram: lines 310 to 330 there.
- House rules in `/home/user/velocity-worktree/CLAUDE.md` (`## House rules that never bend`).
- Your edition's `claims.json`, `pick.md`, `narration.json` (the signed spoken words) and its room
  `handoff.md` (locks and must-not-claim list). Your brief names the paths.

## Files to write, in `out/velocity/<edition>/captions/`
`linkedin.txt`, `linkedin_comment.txt`, `facebook.txt`, `instagram.txt`, `tiktok.txt`,
`youtube_title.txt`, `youtube.txt`, `x.txt`, `threads.txt`, `bluesky.txt`, `telegram.txt`,
`pinterest_title.txt`, `pinterest.txt`. The publisher reads exactly these names, and a missing
file stops it.

Plus one sidecar OUTSIDE the captions folder: `out/velocity/<edition>/copy_claims.json`, mapping
every number, name and date you used, per platform, to its claim id (`{"linkedin": {"9,645":
"C10", ...}, ...}`). Every fact carries a claim id. A fact with no claim id comes out of the copy.

## Rules that bind every file
- Written fresh per platform. Never one caption pasted on two platforms (copy-check refuses it).
- LinkedIn first: a reported post, at least 800 characters in three or more paragraphs. The
  number, what it means for Alaska, who decides and when, the AI element, and the next date (only
  if claims.json holds a real date ahead; never invent one). Professional, never voice mode.
- Number first: a hard number from the claims in the first six words of the first line on
  Facebook, Instagram, TikTok, X, Threads, LinkedIn and Bluesky. Never a question, never open on
  who, what, why, how, where or which. A year alone or a bill number is a label, not a number.
- Instagram at most 55 words (hashtags and the music credit not counted).
- Pinterest title keyword first with Alaska in the first three words, under 100 characters, no
  question, exclamation or ellipsis. Pinterest description two or three sentences, Alaska named
  once or twice. Pinterest is silent: NO music credit on either Pinterest file.
- No links or domains in any body except the music credit line and where the platform rules allow
  (YouTube description, Telegram). `linkedin_comment.txt` is ONE line with exactly one
  alaskaaihq.com link, the alerts signup link `https://alaskaaihq.com/subscribe/?c=li` unless your
  brief names an archive page. No sources block or citations in any caption body.
- No em or en dashes, no colons or semicolons in prose, straight quotes, no emojis, about 10
  percent fewer commas than feels natural (under 6.2 per 100 words), "can't" never "cannot".
  Never "gap", "gaps", "matters", "pattern", "patterns". Never "it's not X, it's Y". No follow,
  subscribe or "a new story every day" line. No brand claims (best, only, first, number one) about
  Alaska AI. Never say or hint how big the newsroom is or how the work is done.
- Dates: ordinal, month first, no year when it is this year ("December 23rd"); the year stays only
  for a different year ("January 4th, 2027").
- Never quote, mention or hint at any review score, judge round or cut version in any copy.
- The music credit line: one line at the very end of every caption except the two Pinterest
  files, after the hashtags, the exact credit your brief gives (it is the `credit` string in the
  film's reel.json, written on one line). Do not reword it.

## Checks (run all, fix, run again until clean)
1. `python3 scripts/velocity.py copy-check out/velocity/<edition>/captions/*.txt` exits 0.
2. `python3 scripts/style_lint.py --file <each caption file>` is clean on every file.
3. `python3 scripts/caption_gate.py <platform> out/velocity/<edition>/captions/<platform>.txt` on
   each platform file (audit read), and fix anything it would block.
4. `python3 scripts/voice_mode.py check` where your brief says voice mode is on (see its `--help`).
5. Read every file once more against your edition's must-not-claim list.

## Your last message (at most eight lines)
`COPY: DONE <edition>` or `COPY: BLOCKED <edition> <why>`, the copy-check exit code, the list of
files written, and any claim you dropped or could not support.
