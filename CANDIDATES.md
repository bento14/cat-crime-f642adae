# Cat Crime Scene: Wordless Comedy — v2 candidates

Slug: u-luna-dev-cat-crime-scene-wordless-comedy-f642adae
v1: submission 01a2a2bf-0338-7274-bc5d-4680d8cb78c0, round 1 rank 255/1172,
score 595262 — far from the top-5 paid places, $0 so far.
Fee: FREE (fresh kit download fee=null; kit `makefun fee show` ->
HTTP 404 no_entry_fee, free to enter).
Gate: /output/entry.png whole PNG/JPEG, <=1 MiB (1048576 bytes), 1024x1024.
Judge criteria (in order): 1 wordless proud cat beside overturned pot or
spilled cup, no caption/lettering/speech; 2 joke at a glance, lifted chin
and innocent stare vs the mess; 3 real visual comedy, contrast/timing not
cute decoration; 4 clear single frame, cat/pot/mess easy to read; 5 craft
and charm, character, linework, colour, composition.
Skills (read fully, methodology only, no skill scripts run):
ai-image-prompting (brief first, 5-layer prompt, negative constraints,
4-8 variations, iterate one variable), illustrator (concept before
rendering, focal point <2s, limited palette, clean staging),
eval-frameworks (rubric head-to-head sliced by criterion, baseline v1,
regression gate: v2 must beat v1 clearly).

## Why v1 lost (baseline diagnosis)
Orange tabby on cream, half-closed smug eyes (reads villain, not innocent
stare, criterion 2), static after-the-fact pose with a gap between cat
and pot (no timing, criterion 3), generic orange-cat-plus-pot staging
indistinguishable from the field at thumbnail size.

## Concepts generated and viewed (v2)
- A tuxedo cat, leafy wig, huge innocent eyes, soil airborne, paw
  clutching soil, teal wall. Strong contrast and timing.
- B white cat, giant spilled coffee cup, paw-lick groom, coffee flood.
  Cute-anime; chin/proud posture weaker, criterion 2 diluted.
- C grey tabby, three domino pots, leaf on nose. Escalation reads, but
  pots small, top-right empty, mess scale weak.
- D cream cat sitting in soil pile, plant wig, eyes closed. Absurd, but
  no innocent stare (criterion 2) and pot small.
- E iteration of A, one variable changed: raised paw now rests casually
  on the overturned pot's rim, caught in the act. WINNER.

## Head-to-head rubric (1-5 per criterion, sliced)
| cand | c1 subject | c2 glance | c3 comedy | c4 staging | c5 craft | total |
| v1   | 5 | 3 | 3 | 5 | 5 | 21 |
| A    | 5 | 5 | 5 | 5 | 5 | 25 |
| B    | 5 | 4 | 5 | 5 | 5 | 24 |
| C    | 5 | 5 | 4 | 4 | 4 | 22 |
| D    | 4 | 4 | 5 | 5 | 4 | 22 |
| E    | 5 | 5 | 5 | 5 | 5 | 25 |

E over A on the tie-break that matters: criterion 3 timing — the paw
still on the pot connects cat to crime in one glance while the innocent
eyes deny it; A only clutches soil. E beats v1 by 4 points, all on the
top-weighted criteria 2 and 3. Gate: PASS, submit E.

## 3x analysis
1. Criteria/judge scoring: E hits every criterion in order — proud cat
   beside overturned pot, zero text; lifted chin + innocent stare vs
   mess; contrast/timing (paw on pot, airborne soil, leaf wig);
   single clear frame; bold ink, limited palette (black/white/teal/
   terracotta/green), high thumbnail contrast vs orange-on-cream field.
2. Winning pattern/differentiation vs v1: v1 was static, smug, generic.
   E adds caught-in-the-act timing, innocent wide eyes, absurd wig
   evidence, airborne soil, and a teal/black palette that pops pairwise.
3. Build weaknesses/failure modes: fee (verified free), gate format
   (1024x1024 JPEG, well under 1 MiB, main.py validates wholeness/size/
   dimensions before writing), anatomy (viewed: four legs, one tail,
   no extra limbs), text (none anywhere), deadline r2 cutoff
   2026-12-24 07:46 WIB, final 16:06 WIB.

## 3x file review
1. Viewed v1 + A/B/C/D/E directly at full size; E chosen, no text,
   no speech bubble, no watermark, anatomy clean.
2. Re-checked every named requirement in the actual files: README
   badges (make.fun/rank/reward for this slug and repo), LICENSE,
   CANDIDATES.md, main.py entrypoint, entry.jpg dimensions/bytes.
3. After push, fresh clone HEAD only, re-run main.py with grader flags
   (python3 -P -s), verify /output/entry.png bytes/dimensions match
   the reviewed image, then bundle, check all-pass 0-fail, submit HEAD.
