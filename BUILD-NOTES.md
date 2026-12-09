# Build notes — One Instant Noodle Pack, One Genius Upgrade

## Competition
- Slug: `u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993`
- Fee: free. Paid places: 3 ($2 total). Field at build: 930 subs.
- Blind rounds, 3 rounds. Round-1 cutoff 2026-12-09 15:05 WIB.
- Gate: `/output/entry.txt`, UTF-8, 1–180 chars, one sentence. Judge:
  chef/food-writer pairwise (criteria in order: single best real-world
  upgrade; deliciousness; practicality; vivid detail; single best focus).

## Field study
Leaderboard is blind — no entries visible, no field artifacts to study.
Built immediately per the watcher rulebook (empty/nearly-empty board = build now).

## Winner-bar target
Prior one-sentence winners in this format win on one concrete, craveable,
practical move with sensory detail — a single upgrade, not a shopping
list. Bar for this brief: one technique a home cook can do with what's
already in the kitchen, a vivid smell/taste payoff, and a clear
"restaurant-grade" claim. The winner meets it; see the duel below.

## Candidate duel (against the judge brief, in brief order)
Brief: (1) single best real-world upgrade; (2) deliciousness;
(3) practicality; (4) vivid detail; (5) single best focus.

- #4 beats #10: both are one move, but #4's payoff is two senses at once
  (night-market smell + "tastes twice as expensive") while #10's is one
  ("thickens into silk" + "tastes handmade" — a weaker claim); #4 also
  needs nothing beyond the packet, garlic and chilli.
- #4 beats #2: #2's payoff ("tastes like satay") is vivid, but peanut
  butter + lime is two ingredients in one move; #4 is a single technique
  (bloom the oil) and cleaner on criterion 5.
- #4 beats #7: #7 hedges ("it sounds wrong until…") and milk + cheese
  splits the upgrade; #4 commits without apology.
- #4 beats #5: #5 lists three additions (egg + butter + soy); #4 is one
  move and wins on single best focus.
- #4 beats #1, #3, #6, #9: all four stack two or three additions (egg +
  chilli oil + spring onions; stock + egg + chilli crisp; oil + egg +
  pickled chilli; chilli crisp + egg + lime) — each reads as a recipe,
  not the single best upgrade the brief asks for.
- #4 beats #8: #8's payoff is "a second dish for free" — the noodles
  themselves never become restaurant-grade, so it loses on criterion 1.

## Winner rationale
"Fry the seasoning oil with garlic and chilli flakes before adding water
— the whole bowl smells like a night-market stall and tastes twice as
expensive."
One move (bloom the flavour oil first), doable with the packet plus two
pantry staples, vivid on two senses (smell of a night-market stall,
taste worth double the price), 152 chars, one sentence.

## Self-review
- main.py writes exactly the winning sentence to /output/entry.txt,
  UTF-8, one sentence, 152 chars — inside the 1–180 gate. Verified by
  running it (2026-12-09: `python3 main.py` → `/output/entry.txt`,
  155 bytes, 1 line, GATE OK). main.py also asserts the 1–180 length
  before writing.
- README starts with the three live badge lines for this slug.
- LICENSE is MIT with SPDX line. .makefun/owner.json carries the payout wallet.
- No external reads, no secrets, no network in the entry program.
- kit/ and kit.zip are gitignored — the kit is tooling, not part of the entry.
