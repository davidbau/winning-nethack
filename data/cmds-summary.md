# Commands and options used more by ascenders (cmds agent)

Method: ttyrec text scan for the prompt or message each command prints (keys are not recorded), 1,892 pieces: ascended 637 (124 accounts), near 555 (213), ordinary games 700 (244; died or quit, maxlvl < 20, no Gehennom). End-of-game disclosure cut off. Rates per 1,000 observed turns. Ascender pieces are mostly late-game, so band-by-band rates are noisy and the by-account medians are the safer read.
Unobservable: Shift-run and rush, count-less movement, getpos hotkeys (m/o/d/x/<>/_), '#glance', '^'. #vanquished and mid-game #conduct are too rare to rank.

| signal | ascender median/acct (use) | near | other |
|---|---|---|---|
| travel `_` prompt | 13.3 (84%) | 3.0 (65%) | 1.7 (61%) |
| farlook `;` prompt | 4.3 (84%) | 1.4 (80%) | 0.8 (78%) |
| farlook on priest | 0.61 (71%) | 0 (29%) | 0 (19%) |
| farlook on floor object | 2.4 (82%) | 0.75 (74%) | 0.34 (72%) |
| #overview (mid-game) | 0.24 (66%) | 0.12 (59%) | 0 (42%) |
| #name/#call | 0.29 (88%) | 0.12 (56%) | 0.05 (54%) |
| swap weapon `x` | 0.78 (75%) | 0.47 (65%) | 0.14 (58%) |
| two-weapon begun | 0.62 (60%) | 0 (20%) | 0 (7%) |
| fire/throw volleys | 0.05 (51%) | 0 (32%) | 0 (27%) |
| spell menu | 0 (48%) | 0 (25%) | 0 (19%) |

Dumplog end states (383 ascenders, 571 near): two-weapon active at death 38% vs 17%; Knight 19/22 vs 11/32, Valkyrie 27/50 vs 21/112, Samurai 18/26 vs 17/43, Rogue 18/23 vs 17/31, Barbarian 10/27 vs 12/56. Alternate weapon set 19% vs 25% (ascender alternates: bow 8, silver saber, Stormbringer; near: pick-axe 36). Quiver set: Rangers 10/14 vs 6/10; others ~1%.

rc files (136, 27 ascender / 48 near / 64 other accounts): no difference in autopickup (44% / 48% / 42%), autoopen, autodig, pickup_types, showexp, hilite_pet, number_pad. autopickup_exception 26% / 38% / 6% of files. Options are not what separates them.

Caveats: ascender piece sample is small and late-game heavy; heavy accounts dominate pooled rates (intervals are wide); farlook prompt also fires for any getpos use of the same prompt text; swap counted only singular "(alternate weapon; not wielded)." messages; ten spot checks per detector were read for farlook, travel, two-weapon, swap, volleys, overview, attributes and `/` and all were real commands, except the end-of-game replay that was found and removed.
