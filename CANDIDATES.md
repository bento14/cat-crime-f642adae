# Cat Crime Scene: Wordless Comedy — candidates

Slug: u-luna-dev-cat-crime-scene-wordless-comedy-f642adae
Fee: FREE (kit fee=null; `fee show` -> no_entry_fee, free to enter)
Gate: /output/entry.png whole PNG/JPEG, <=1 MiB, 1024x1024.
Judge criteria (in order): 1 wordless proud cat + overturned pot/spilled cup, no caption/lettering/speech; 2 joke lands at a glance, lifted chin + innocent stare vs mess; 3 real visual comedy, contrast/timing not cute decoration; 4 clear single frame, cat/pot/mess easy to read; 5 craft/charm, linework, colour, composition.
Skills: ai-image-prompting (5-layer prompt, negative constraints no text, variations, iterate one variable), illustrator (concept before rendering, focal point <2s, limited palette, clean staging), eval-frameworks (rubric head-to-head sliced by criterion), maximal_bounty_build_gate (3 concepts, 3 analysis, 3 review).

## Concepts generated and viewed
- A orange tabby, leaf on head, muddy paw, overturned terracotta pot, paw-print trail. Smug half-closed eyes. Strong; left-edge hanging plant/basket/rug clutter.
- B white cat, spilled coffee mug, raised coffee paw, paw prints. Busy kitchen background; raised paw reads as waving, dilutes proud innocence.
- C grey cat, overturned pot, soil ring, muddy cheek. Worried/wide-eyed, not proud; wall paw prints illogical.
- D (iteration of A, one variable: tighter/cleaner staging) clutter removed, cat+pot larger, chin/chest prouder. WINNER.

## Head-to-head rubric (1-5 per criterion)
| cand | c1 subject | c2 glance | c3 comedy | c4 staging | c5 craft | total |
| A | 5 | 5 | 5 | 4 | 5 | 24 |
| B | 5 | 4 | 4 | 3 | 4 | 20 |
| C | 4 | 3 | 3 | 4 | 4 | 18 |
| D | 5 | 5 | 5 | 5 | 5 | 25 |

Why D wins: leaf-on-head + one muddy paw + paw trail is triple evidence against the smug lifted-chin denial; contrast is the punchline, readable <2s, zero text.

## 3x analysis
1. Criteria fit: proud sitting cat beside overturned flowerpot, wordless, no letters/numbers/bubbles/signs/watermark — verified visually in D.
2. Judge perspective vs rivals: generic cute cat+pot entries lack evidence trail; D's leaf/muddy paw/paw prints add timing and a second laugh without clutter.
3. Failure modes: format/size/byte gate, fee, deadline 2026-12-24 16:06 WIB, submit route — fee free, image 1024x1024 JPEG well under 1 MiB, main.py validates before writing.

## 3x file review
1. Viewed A/B/C/D images directly; D chosen, no text anywhere.
2. Re-checked every named requirement in files: README badges, LICENSE, CANDIDATES, main.py, entry.jpg.
3. After push, fresh clone HEAD only and re-run main.py locally; verify output dimensions/bytes match reviewed image.
