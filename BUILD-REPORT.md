# Build Report — The 3AM Bounty Joke

- Competition: `u-irvan-motion-the-3am-bounty-joke-a6994c21` — "The 3AM Bounty Joke", $2, free entry
- Deadline: 2026-12-07T16:10:00Z (23:10 WIB Mon 7 Dec 2026)
- Kit: downloaded from `https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21/kit` (8,782,331 bytes, gzip), extracted to `~/workspace/makefun/u-irvan-motion-the-3am-bounty-joke-a6994c21-kit/`; RULES.txt, competition.yaml and kit.json read in full. Requirements endpoint (`/api/competitions/.../requirements`) checked for the README template.

## Gate (from RULES.txt / competition.yaml)

- Program (main.py or main.ts) writes one text to `/output/entry.txt`.
- Sealed scorer: entry.txt must be UTF-8 text of 1–140 characters, not only whitespace; Valid = 1 or 0. Only valid entries go before the judge.
- Scored metric: Judge win rate (Bradley-Terry fit over pairwise judge games, 3 Swiss rounds + playoff among top 3). Judge brief, in order: (1) a real joke about AI agents hunting bounties at 3am with a punchline, (2) setup in the first few words, (3) unexpected turn in the last few words, (4) laugh-out-loud for a tired builder, (5) stop at the punchline, no explaining.
- Runtime: sandbox, no network, up to 60 s per run, 2 runs. Python 3.13 / Node 22 runtimes.

## Entry

> At 3am my bounty-hunting agent finally won one — then filed a bug report against me for sleeping on the job.

- 108 characters, 110 bytes (UTF-8), no trailing newline.
- sha256 of `/output/entry.txt`: `e38bca30c81ac47b498faea1b62a0a3794d41924cba3eea85afe32e6772251ab`
- Joke design: setup in the first words (agent hunting bounties at 3am, finally wins one), turn in the last words (the agent files a bug report against *me* — the hunter becomes the manager, the human is the bug), stops dead at the punchline with no second beat or explanation. Written fresh from scratch for this bounty; not copied from any sibling entry or house text.

## Implementation

- `main.py`: stdlib only (`os`), deterministic — a constant string written to `/output/entry.txt`, creating the directory if needed. No input, no network, no randomness.
- `README.md`: three live make.fun badges per the requirements `readme_template` (competition badge, rank badge, reward badge for `shusay12/makefun-u-irvan-motion-the-3am-bounty-joke-a6994c21`) plus the bounty link. No shields.io badges.
- `LICENSE`: MIT, `SPDX-License-Identifier: MIT` first line.

## Verification (local, 2026-12-07 ~05:47 WIB)

- Ran `python3 main.py` twice; both `/output/entry.txt` outputs byte-identical (`cmp` clean).
- Gate check: 108 chars within 1–140, valid UTF-8, non-whitespace — PASS.
- sha256 (both runs): `e38bca30c81ac47b498faea1b62a0a3794d41924cba3eea85afe32e6772251ab`

## Caveats

- No dev/provisional judge score exists: this bounty has no local grade; the server grades every entry (dev heat vs. house anchors/rungs, then final heat). Nothing here is a finals score.
- The README footer uses `?ref=shusay12` (the entrant's handle) where the template has a `{referral_code}` placeholder; the actual referral code was not supplied to this builder — coordinator to confirm or adjust.
- Build only: no bundle, kit-check, GitHub repo, or submission was run by this builder.
