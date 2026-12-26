# Scenes: ttyrec moments rendered as HTML

Built by `tools/scene_build.py` from `tools/scene_specs.json` (`brief/scenes/specs.json`), styled by `brief/scenes.css`,
rendered by `tools/scene_render.py` (pyte replay on a virtual 200x60 screen, then relaid out to 80x24 by `relayout`).
Hero name redacted to "Hero". Piece ids and turns are kept here, not in the HTML. Static scenes are 2-4 panels; animated scenes
have a play/pause/step control (vanilla JS, one script per scene), show the first frame without JS and the key frame in print.

| id | file | chapter | caption | piece, turns | charset | caveat |
|---|---|---|---|---|---|---|
| holy-water-altar | brief/scenes/holy-water-altar.html | 08-holy-water | Nine potions of water on an altar, then a prayer with good Luck: the stack comes out blessed. | Eol01-1786861268.ttyrec T 11705-11708, records 29686-29714 | dec | Recorded on a terminal wider than 80 columns: the long message line wraps onto row 2 as an 80-column terminal would. |
| altar-conversion | brief/scenes/altar-conversion.html | 06-altars | A level 8 hero offers a fresh corpse on a cross-aligned altar and wins the conflict: the altar changes hands. | Nestorix-1785227214.ttyrec T 4762-4762, records 14820-14825 | ibm | Only two frames: the "altar is yours" line is not on a clean frame. Hero is a Valkyrie? role not checked; alignment shown by the gods named. |
| credit-cloning | brief/scenes/credit-cloning.html | 03-shops | A bag with gold in it counts as credit in a shop, and a pet can carry the bag out and back. | beginnerplayer-1787381954.ttyrec T 3121-3158, records 8886-9031 | dec | Shopkeeper greeting and account name redacted to "Hero". Shows one round of a loop the player repeated many times. |
| pet-theft | brief/scenes/pet-theft.html | 03-shops | The hero stands at the door; the kitten carries a scroll out of the shop and drops it. | LJY0408-1780209713-2026-05-31.06_41_48.ttyrec.bz2 T 523-538, records 517-532 | ascii | ASCII walls (that player did not use DECgraphics); the hero is not visible at the door in these three frames: check before use. |
| takauji | brief/scenes/takauji.html | 15-quest | A Samurai at XL 15 with AC -18 meets Ashikaga Takauji on the Quest goal level. | KnightLite-1783995100-2026-07-15.05_22_42.ttyrec T 32908-32912, records 1223-1255 | ibm (CP437) | Samurai XL 15, AC -18, flying. Shows Takauji picking up the Tsurugi, a wand zap, and his death. Recorded with IBM graphics, converted to the same style. |
| excalibur | brief/scenes/excalibur.html | 04-fountains | A lawful hero of level 5 or more dips a long sword in a fountain. | rschaff-1783832013-2026-07-12.14_31_56.ttyrec.bz2 T 8252-8253, records 12175-12184 | dec | The sword was very rusty and a diluted-potion dip happened just before; only the final dip is shown. |
| polypile | brief/scenes/polypile.html | 14-polypiling-and-pipelines | Items dropped in a pile, then a wand of polymorph zapped down at them. | MrSnide-1783779138-2026-07-12.08_10_04.ttyrec T 24378-24382, records 9681-9706 | dec | First frames are inventory prompts before the drop; consider trimming. |
| travel | brief/scenes/travel.html | 01-nethackrc | Travel: press underscore, move the cursor, press the dot or comma, and the hero walks there. | Drastanta-1795484323.ttyrec T 5700-5700, records 16478-16479 | dec | Two frames only. |
| marker-write | brief/scenes/marker-write.html | 10-marker | Writing a scroll with a magic marker on a blank scroll. | Eol01-1794597557.ttyrec T 40244-40244, records 5878-5902 | dec | Typing of the scroll name only; the result is on the next screen (not shown). |
| vault-guard | brief/scenes/vault-guard.html | 05-vaults | A vault dug into with Elbereth underfoot: the guard arrives and asks who you are. | walls-1778670836-2026-05-13.11_13_52.ttyrec.bz2 T 3098-3103, records 4178-4195 | dec | Contains Elbereth typed in the dust before digging; the guard question stops before the typed answer (which is not shown). |
| elbereth | brief/scenes/elbereth.html | 02-opening | Engraving Elbereth in the dust: the prompt, the typed word, then the monsters nearby. | Drastanta-1795484323.ttyrec T 1869-1870, records 5504-5521 | dec | Frames show the prompt being typed; the later frames (monsters nearby) are limited to what the cache holds. |

## Not built
- Medusa reflection (Arakanox piece, T 46,890): the frame is in an ASCII piece and no clean settled frame matched; retry with a looser key.
- Castle wand wish, farlook on a priest: not located in the time available (candidate: the temple entry message "Pilgrim, you enter a sacred place" in Anarchos-1795361982, ASCII).

## Rendering notes and limits
- Most pieces were recorded on terminals larger than 80x24 (sample of 56 pieces: only 6 were exactly 24 rows by 80 columns; 33 were 31+ rows by 101+ columns). `relayout` keeps message line and map rows 0-21, puts the two status lines at rows 22-23, drops columns past 79 (status score fields are clipped) and wraps a message wider than 80 onto row 2. It rejects frames with a menu or message past column 79 or text below row 21. In the sample, 83% of frames passed the clean-frame check and 79% relaid out; 43 of 56 pieces (77%) relaid out for at least half their frames. Menus right-aligned on wide terminals are not shifted left (rejected instead), so menu scenes need pieces recorded at 80 columns.
- `scene_size.py` infers rows (largest cursor row, scroll region) and columns (widest frame text; a lower bound).
- Three character sets occur: DEC line drawing (pyte maps it), IBM CP437 (decoded and mapped to the same box characters; shaded corridor blocks become `#`), and plain ASCII walls (left as is).
- Stale menu text appeared at the left of some frames when pieces were replayed at 80 columns; replaying on the virtual wide screen fixes it.
