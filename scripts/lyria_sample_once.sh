#!/usr/bin/env bash
# One Lyria sample for the owner to hear before Lyria is switched on for Facebook (owner,
# December 6th, 2026: "figure it out", one track only, about 4 cents). Runs once: when the branch
# claude/lyria-sample already exists on origin it does nothing. It never touches main, never
# switches Lyria on (config/facebook_music.json stays "lyria": false) and never blocks a run.
#   bash scripts/lyria_sample_once.sh
set -u
BRANCH=claude/lyria-sample
NAME=alaska-lyria-pop-dance.mp3
if git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
  echo "lyria_sample_once: already made, nothing to do"; exit 0
fi
if [ -z "${GEMINI_API_KEY:-}${GOOGLE_API_KEY:-}" ]; then
  echo "lyria_sample_once: SKIPPED, no GEMINI_API_KEY in this environment"; exit 0
fi
dir=$(mktemp -d)
if ! python3 scripts/fb_music.py sample --lane pop_dance \
     --extra "With a light hip hop groove in the drums." --out "$dir/$NAME" > "$dir/record.json"; then
  echo "lyria_sample_once: FAILED, Lyria refused the sample; it is tried again next run"; exit 0
fi
blob=$(git hash-object -w "$dir/$NAME") || exit 0
rec=$(git hash-object -w "$dir/record.json") || exit 0
tree=$(printf '100644 blob %s\t%s\n100644 blob %s\t%s\n' "$blob" "$NAME" "$rec" "$NAME.json" | git mktree) || exit 0
commit=$(git -c user.name="${GIT_AUTHOR_NAME:-Talon}" \
             -c user.email="${GIT_AUTHOR_EMAIL:-217072424+Talonsturgill@users.noreply.github.com}" \
         commit-tree "$tree" -m "One Lyria sample for the owner to hear (Lyria stays off)") || exit 0
if git push origin "$commit:refs/heads/$BRANCH"; then
  echo "lyria_sample_once: pushed $NAME to $BRANCH"
else
  echo "lyria_sample_once: FAILED to push; it is tried again next run"
fi
exit 0
