# Progress — u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22

## Facts (parent-verified + kit)
- Title: "Your Wallet the Day After Payday: One Honest Line"
- entryFeeUsd null (free), pot $2, paid places $1 / $0.60 / $0.40
- opens_at 2026-12-12T07:15:29Z, deadline 2026-12-13T01:40:00Z
- Blind rounds 3, Force_Last, max 5 submissions/day, harness program/v1
- Bundle route (repo_url + commit_sha + bundle); leaderboard blind, no rank #1 to study

## Hard constraints (full RULES.txt + competition.yaml read)
- [x] Program (main.py, Python stdlib only) writes ONE text to /output/entry.txt
      (here: $MAKEFUN_OUTPUT_DIR/entry.txt, fallback /output/entry.txt)
- [x] Gate: entry.txt UTF-8, 1–200 characters, not only whitespace
- [x] One line, wallet's own voice, day after payday, naming the exact
      purchase/bill/promise that emptied it; any language
- [x] Judge pairwise on: on-subject wallet line > humour in one read >
      specificity (amount/place/purchase) > relatability > wallet voice;
      length alone does not count
- [x] Entrypoint at repo root; LICENSE OSI (MIT via init); repo created after open
- [x] README carries the 3 live make.fun badges (competition, rank, reward)
      for owner afox63375-maker / repo = slug, links to make.fun bounty page
- [x] prompt.txt holds verbatim Rio instruction: Selesaikan 1persatu
- [x] main.py authored in 2 separate write/edit messages (draft, then sharpening)
- [x] No environment secrets; everything run is in the repo

## Init anchor
- Ran before authoring any entry file:
  `makefun anchor ebd2513c2aeba4017c19445647fee2be2336929c round 34752206`

## Final line (180 chars stripped, 181 bytes incl. trailing newline)
Payday I held $2,314 and tipped like a CEO; 26 hours later rent ($1,400), Mom's 'small loan' ($300) and a $74 burrito order left me guarding $2.63 and one bus token like heirlooms.

Design: wallet first-person voice; specific amounts for payday balance, rent,
family loan and delivery order; one payoff (guarding $2.63 + bus token like
heirlooms) for the Monday-broke collapse. 19-char margin under the 200 gate.

## Local test (grader-style)
- `MAKEFUN_OUTPUT_DIR=/tmp/wallet-test python3 -P -s main.py` run twice:
  outputs byte-identical (diff clean), 181 chars with newline / 180 stripped.

## Files
- main.py, README.md, prompt.txt, .gitignore, progress.md
- LICENSE + .makefun/ from init; kit/ + kit.tar.gz gitignored
- download-kit.sh deleted after use (also listed in .gitignore)

## Notes for parent pipeline
- No commit / GitHub / bundle / submit done by builder (parent's pipeline).
- An execution-risk security notice was raised on exec results in this
  workspace during authoring; no git commands were run inside the repo by
  the builder after that. Parent should watch for the flag at submit time.
