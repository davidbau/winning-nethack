# NetHack Briefing

```{=html}
<p style="text-align: center; font-size: 1.25em; margin: 0.2em 0 1.4em;">What you need to win NetHack, and nothing you already know</p>
```

```{=html}
<p style="text-align: center; font-style: italic; margin: 1.5em 0;">Updated for NetHack 5.0.1</p>
```

This is a short book for someone who already knows how to play, built from the 5.0 source and from the records of thousands of real NAO games. The numbers come first and the advice follows, but start with the nethackrc.

# Before You Play

## The nethackrc {#nethackrc}

The options file can build a lot of improvements into the display that strong players rely on: autopickup rules, colors, and extra information on the screen. Together they do more for a mid-level player than most tactics in this book.

Download [**nethackrc**](nethackrc) and save it as `.nethackrc` in your home directory. It includes settings that mark what is blessed or cursed at a glance, warn you in color before you are in trouble, draw the walls as connected lines, show the turn count, and keep the things that ruin games out of your pack.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1082 508" role="img" aria-label="A game screen with the nethackrc applied" style="display:block;position:relative;left:50%;transform:translateX(-50%);margin:1.2em 0;width:min(56em,94vw);max-width:none;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><defs><marker id="ra" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#f07818"/></marker></defs><rect x="215" y="78" width="652" height="371" rx="6" fill="#000"/><text x="243.1" y="138.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">┌──────────────────┐</text><text x="243.1" y="157.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">│..................│</text><text x="243.1" y="176.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">│..................│</text><text x="243.1" y="195.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">│..................</text><text x="243.1" y="214.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">│..................│</text><text x="243.1" y="233.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">└──────────────────┘</text><text x="225.0" y="100.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">$ - 41 gold pieces.  h - a scroll labeled FOOBIE.</text><text x="387.5" y="157.0" font-size="15" fill="#f2e04a" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">$</text><text x="297.2" y="176.0" font-size="15" fill="#ffffff" text-decoration="underline" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">d</text><text x="342.4" y="195.0" font-size="15" fill="#ffffff" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">@</text><rect x="369.5" y="199.5" width="9.0" height="19" fill="#4fd6d6"/><text x="369.5" y="214.0" font-size="15" fill="#000" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">[</text><text x="414.6" y="195.0" font-size="15" fill="#c89a4f" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">+</text><text x="450.8" y="119.0" font-size="15" fill="#c8c8c8" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Weapons</text><text x="450.8" y="138.0" font-size="15" fill="#4fd65f" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">a - a blessed +1 katana (weapon in hand)</text><text x="450.8" y="157.0" font-size="15" fill="#c8c8c8" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Armor</text><text x="450.8" y="176.0" font-size="15" fill="#4fd65f" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">b - an uncursed +0 small shield (being worn)</text><text x="450.8" y="195.0" font-size="15" fill="#ff5555" text-decoration="underline" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">c - a cursed -1 dented pot (being worn)</text><text x="450.8" y="214.0" font-size="15" fill="#c8c8c8" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Potions</text><text x="450.8" y="233.0" font-size="15" fill="#4fd6d6" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">d - a blessed potion of holy water</text><text x="450.8" y="252.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">e - 2 uncursed potions of healing</text><text x="450.8" y="271.0" font-size="15" fill="#ff5555" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">f - a cursed potion of sleeping</text><text x="450.8" y="290.0" font-size="15" fill="#c8c8c8" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Scrolls</text><text x="450.8" y="309.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">h - a scroll labeled FOOBIE</text><text x="450.8" y="328.0" font-size="15" fill="#c8c8c8" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Tools</text><text x="450.8" y="347.0" font-size="15" fill="#f2e04a" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">g - an elven dagger named Sting</text><text x="225.0" y="404.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Hero the Hatamoto</text><text x="423.7" y="404.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">St:18/32 Dx:14 Co:18 In:8 Wi:9 Ch:7 Neutral</text><text x="225.0" y="423.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Dlvl:5 $:132 </text><text x="342.4" y="423.0" font-size="15" fill="#f29a3c" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">HP:11(28)</text><text x="423.7" y="423.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace"> Pw:2(2) AC:4 Xp:5/84 T:2310 </text><text x="685.5" y="423.0" font-size="15" fill="#f29a3c" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Hungry</text><text x="739.7" y="423.0" font-size="15" fill="#c8c8c8" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace"> </text><text x="748.7" y="423.0" font-size="15" fill="#f2e04a" font-weight="700" xml:space="preserve" font-family="'DejaVu Sans Mono',Menlo,Consolas,monospace">Burdened</text><text x="215" y="27" font-size="14.5" fill="#1a1a1a" font-weight="700">Autopickup took the gold and the scroll, and left the armor</text><text x="215" y="46" font-size="14.5" fill="#1a1a1a">It takes $ " = / ? ! ( % but not chests, rocks, helmets, cloaks, gloves or boots</text><line x1="690" y1="52" x2="690" y2="89" stroke="#f07818" stroke-width="1.5" marker-end="url(#ra)"/><line x1="871" y1="190" x2="816" y2="190" stroke="#f07818" stroke-width="1.5" marker-end="url(#ra)"/><text x="881.1" y="185.0" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="700">A cursed item you wear:</text><text x="881.1" y="204.0" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="400">red and underlined</text><line x1="871" y1="276" x2="762" y2="232" stroke="#f07818" stroke-width="1.5" marker-end="url(#ra)"/><text x="881.1" y="251.5" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="700">menucolors</text><text x="881.1" y="270.5" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="400">blessed cyan, cursed red,</text><text x="881.1" y="289.5" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="400">worn and wielded green,</text><text x="881.1" y="308.5" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="400">artifacts yellow</text><line x1="871" y1="386" x2="825" y2="418" stroke="#f07818" stroke-width="1.5" marker-end="url(#ra)"/><text x="881.1" y="361.7" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="700">statushilites</text><text x="881.1" y="380.7" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="400">HP, hunger and load</text><text x="881.1" y="399.7" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="400">change color as they</text><text x="881.1" y="418.7" font-size="14.5" fill="#1a1a1a" text-anchor="start" font-weight="400">get worse</text><line x1="203" y1="125" x2="240" y2="156" stroke="#f07818" stroke-width="1.5" marker-end="url(#ra)"/><text x="199.0" y="110.9" font-size="14.5" fill="#1a1a1a" text-anchor="end" font-weight="700">DECgraphics</text><text x="199.0" y="129.9" font-size="14.5" fill="#1a1a1a" text-anchor="end" font-weight="400">walls drawn as</text><text x="199.0" y="148.9" font-size="14.5" fill="#1a1a1a" text-anchor="end" font-weight="400">connected lines</text><line x1="203" y1="194" x2="293" y2="171" stroke="#f07818" stroke-width="1.5" marker-end="url(#ra)"/><text x="199.0" y="188.8" font-size="14.5" fill="#1a1a1a" text-anchor="end" font-weight="700">Your pet</text><text x="199.0" y="207.8" font-size="14.5" fill="#1a1a1a" text-anchor="end" font-weight="400">underlined</text><line x1="203" y1="258" x2="366" y2="213" stroke="#f07818" stroke-width="1.5" marker-end="url(#ra)"/><text x="199.0" y="253.4" font-size="14.5" fill="#1a1a1a" text-anchor="end" font-weight="700">A pile of objects</text><text x="199.0" y="272.4" font-size="14.5" fill="#1a1a1a" text-anchor="end" font-weight="400">inverse video</text><line x1="654" y1="461" x2="654" y2="427" stroke="#f07818" stroke-width="1.5" marker-end="url(#ra)"/><text x="654" y="479" font-size="14.5" fill="#1a1a1a" text-anchor="middle" font-weight="700">time and showexp</text><text x="654" y="498" font-size="14.5" fill="#1a1a1a" text-anchor="middle">T is the turn count; every turn number in this book is this one</text></svg>
```

<!-- audit
2026-12-25: every option below checked against the 5.0 option table and source.
- scare monster pickup (pickup.c): a blessed scroll becomes uncursed; an uncursed scroll with spe 0 gets marked spe 1 and survives; anything else turns to dust as you pick it up.
- the boulder's default symbol is the rock-class backtick (defsym.h); statues display as monsters.
- autopickup exceptions are tried newest-first: the LAST matching line in the file wins (options.c adds each new exception at the head of the list; pickup.c takes the first match). The file relies on this: "never pick up corpses" comes first and the safe-corpse lines after it override it.
- "<pattern" means always pick up, ">pattern" means never (options.c, add_autopickup_exception; the list display reads "Always pickup '<'; never pickup '>'").
- the disclose letters with a "+" prefix mean "show without asking" (options.c, DISCLOSE_YES_WITHOUT_PROMPT).
- with implicit_uncursed off, a known-uncursed item is always written "uncursed" (objnam.c); with it on, the word is dropped when the enchantment or charges are known.
- "reroll" lets you reroll your starting inventory after character creation and flags the game; the game records an "unrerolled" achievement/conduct for games without it (topten.c). 325 of the 335 ascensions in the NAO cohort (see the data section) kept it.
-->

Pickup is automatic, and the rules are tuned to be safe. You collect gold, scrolls, potions, rings, wands, amulets, tools and food while unencumbered, and the exception list does the rest. It never picks up chests, gray stones (one kind is a loadstone, which you cannot drop), rocks, scare monster scrolls (they turn to dust if you pick one up twice), or any helmet, cloak, gloves or boots by plain name, since those may be cursed. It always grabs the rare finds: wands you have named for wishing, teleportation, fire, lightning or death, magic markers, amulets of life saving, and armor with the random appearances that belong to magic items. The file is plain text, so change any line you disagree with.

# Part One: The Numbers

## What is the strongest character?

<!-- audit
2026-12-25: data source is the public NAO 5.0 xlogfile (alt.org/nethack/xlogfile.nh500, downloaded 2026-12-25, 146,517 rows, versions 5.0.0 and 5.0.1). Cohort and queries are in tools/analyze.py.
- "committed" = turns >= 1000. Shorter games are mostly quits and tests: 36,677 of 146,517 games reached 1,000 turns.
- accounts with more than 100 committed games (78 of them, 19,119 games) are dropped. They are one-role grinders and bots: the top account is 772 Tourists, the next 762 Rangers. With them in, Wizards are 57,594 of 146,517 games.
- "killed Medusa" is the achievement "defeated_medusa" in the achieveX field (topten.c, ACH_MEDU). Ascension is death == "ascended".
- intervals are 95% Wilson intervals.
- adjusted plots: tools/adjust.py fits, for each outcome, a logistic model with a role effect, a random intercept per account and the log of the game's number within the account (practice), by variational Bayes (statsmodels BinomialBayesMixedGLM). Each plotted rate is the average over the fitted spread of players, at the pool's average practice; intervals are 400 draws from the fitted posterior of the role effects and the player spread. Output: data/adjusted.json. Player sd on the log-odds scale: 1.63 (Medusa), 2.02 (ascension). Raw rates drawn as hollow circles.
- check: leave-one-role-out ratios against the same players' other roles agree with the fit (Valkyrie 1.9x and 1.5x, Barbarian 1.9x and 1.4x, Caveman 0.9x, Archeologist 0.6x and 0.5x).
-->

Valkyrie and Wizard are by far the most played roles: 8,052 of the 17,558 games on NAO that lasted at least 1,000 turns. Together they killed Medusa 244 times and ascended 97 times. Overall 696 games killed Medusa (4.0%) and 335 ascended (1.9%).

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 339" role="img" aria-label="Games played" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Games played</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">by role; 17,558 games that lasted 1,000+ turns</text><text x="112.0" y="67.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wizard</text><rect x="120" y="56" width="475.6" height="16" fill="#6b2c2c" rx="2"/><text x="601.6" y="67.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >4,853</text><text x="112.0" y="88.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Valkyrie</text><rect x="120" y="77" width="313.5" height="16" fill="#6b2c2c" rx="2"/><text x="439.5" y="88.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3,199</text><text x="112.0" y="109.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Archeologist</text><rect x="120" y="98" width="140.5" height="16" fill="#6b2c2c" rx="2"/><text x="266.5" y="109.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >1,434</text><text x="112.0" y="130.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Barbarian</text><rect x="120" y="119" width="114.2" height="16" fill="#6b2c2c" rx="2"/><text x="240.2" y="130.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >1,165</text><text x="112.0" y="151.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Rogue</text><rect x="120" y="140" width="102.0" height="16" fill="#6b2c2c" rx="2"/><text x="228.0" y="151.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >1,041</text><text x="112.0" y="172.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Tourist</text><rect x="120" y="161" width="97.5" height="16" fill="#6b2c2c" rx="2"/><text x="223.5" y="172.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >995</text><text x="112.0" y="193.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Priest</text><rect x="120" y="182" width="90.2" height="16" fill="#6b2c2c" rx="2"/><text x="216.2" y="193.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >920</text><text x="112.0" y="214.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Knight</text><rect x="120" y="203" width="88.2" height="16" fill="#6b2c2c" rx="2"/><text x="214.2" y="214.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >900</text><text x="112.0" y="235.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Samurai</text><rect x="120" y="224" width="77.6" height="16" fill="#6b2c2c" rx="2"/><text x="203.6" y="235.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >792</text><text x="112.0" y="256.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Monk</text><rect x="120" y="245" width="72.9" height="16" fill="#6b2c2c" rx="2"/><text x="198.9" y="256.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >744</text><text x="112.0" y="277.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Healer</text><rect x="120" y="266" width="60.6" height="16" fill="#6b2c2c" rx="2"/><text x="186.6" y="277.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >618</text><text x="112.0" y="298.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Ranger</text><rect x="120" y="287" width="56.8" height="16" fill="#6b2c2c" rx="2"/><text x="182.8" y="298.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >580</text><text x="112.0" y="319.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Caveman</text><rect x="120" y="308" width="31.1" height="16" fill="#6b2c2c" rx="2"/><text x="157.1" y="319.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >317</text></svg>
```

Raw rates would mislead here, because the role is chosen by the player. Valkyrie is the role beginners pick and Caveman is rarely a beginner's choice, so a role's raw rate partly measures who plays it. The two plots below take the player out. Each fits the role together with the player's own skill and how many games they have played, and shows what a typical player of this pool would achieve with that role. The hollow circle is the raw rate for comparison.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 444" role="img" aria-label="Chance of killing Medusa, by role" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Chance of killing Medusa, by role</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">a typical player of the pool; line is a 95% interval, hollow circle is the raw rate</text><line x1="130.0" y1="66" x2="130.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="130.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >0%</text><line x1="232.0" y1="66" x2="232.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="232.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >2%</text><line x1="334.0" y1="66" x2="334.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="334.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >4%</text><line x1="436.0" y1="66" x2="436.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="436.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >6%</text><line x1="538.0" y1="66" x2="538.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="538.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >8%</text><line x1="640.0" y1="66" x2="640.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="640.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >10%</text><text x="120.0" y="90.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Samurai</text><line x1="414.6" y1="86" x2="590.3" y2="86" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="489.9" cy="86" r="4.6" fill="#6b2c2c"/><circle cx="465.1" cy="86" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="90.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=792</text><text x="120.0" y="116.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Barbarian</text><line x1="395.1" y1="112" x2="538.6" y2="112" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="459.2" cy="112" r="4.6" fill="#6b2c2c"/><circle cx="436.5" cy="112" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="116.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,165</text><text x="120.0" y="142.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Valkyrie</text><line x1="352.3" y1="138" x2="440.6" y2="138" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="394.2" cy="138" r="4.6" fill="#6b2c2c"/><circle cx="329.4" cy="138" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="142.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=3,199</text><text x="120.0" y="168.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Monk</text><line x1="328.1" y1="164" x2="460.3" y2="164" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="385.6" cy="164" r="4.6" fill="#6b2c2c"/><circle cx="479.4" cy="164" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="168.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=744</text><text x="120.0" y="194.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Knight</text><line x1="320.4" y1="190" x2="464.4" y2="190" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="385.2" cy="190" r="4.6" fill="#6b2c2c"/><circle cx="385.0" cy="190" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="194.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=900</text><text x="120.0" y="220.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Caveman</text><line x1="266.6" y1="216" x2="468.0" y2="216" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="353.6" cy="216" r="4.6" fill="#6b2c2c"/><circle cx="451.8" cy="216" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="220.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=317</text><text x="120.0" y="246.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Rogue</text><line x1="284.5" y1="242" x2="404.5" y2="242" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="338.4" cy="242" r="4.6" fill="#6b2c2c"/><circle cx="330.9" cy="242" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="246.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,041</text><text x="120.0" y="272.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Tourist</text><line x1="288.9" y1="268" x2="394.4" y2="268" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="337.8" cy="268" r="4.6" fill="#6b2c2c"/><circle cx="380.9" cy="268" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="272.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=995</text><text x="120.0" y="298.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Priest</text><line x1="267.1" y1="294" x2="380.3" y2="294" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="314.4" cy="294" r="4.6" fill="#6b2c2c"/><circle cx="335.0" cy="294" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="298.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=920</text><text x="120.0" y="324.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Ranger</text><line x1="241.6" y1="320" x2="365.6" y2="320" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="294.4" cy="320" r="4.6" fill="#6b2c2c"/><circle cx="349.8" cy="320" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="324.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=580</text><text x="120.0" y="350.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Healer</text><line x1="233.9" y1="346" x2="352.1" y2="346" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="276.7" cy="346" r="4.6" fill="#6b2c2c"/><circle cx="319.7" cy="346" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="350.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=618</text><text x="120.0" y="376.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wizard</text><line x1="248.2" y1="372" x2="304.3" y2="372" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="273.8" cy="372" r="4.6" fill="#6b2c2c"/><circle cx="254.9" cy="372" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="376.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=4,853</text><text x="120.0" y="402.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Archeologist</text><line x1="224.6" y1="398" x2="299.5" y2="398" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="256.4" cy="398" r="4.6" fill="#6b2c2c"/><circle cx="268.7" cy="398" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="402.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,434</text><text x="130.0" y="436.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Adjusted for who plays each role and for practice.</text></svg>
```

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 444" role="img" aria-label="Chance of ascending, by role" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Chance of ascending, by role</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">a typical player of the pool; line is a 95% interval, hollow circle is the raw rate</text><line x1="130.0" y1="66" x2="130.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="130.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >0%</text><line x1="221.1" y1="66" x2="221.1" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="221.1" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >1%</text><line x1="312.1" y1="66" x2="312.1" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="312.1" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >2%</text><line x1="403.2" y1="66" x2="403.2" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="403.2" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >3%</text><line x1="494.3" y1="66" x2="494.3" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="494.3" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >4%</text><line x1="585.4" y1="66" x2="585.4" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="585.4" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >5%</text><text x="120.0" y="90.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Tourist</text><line x1="310.4" y1="86" x2="436.3" y2="86" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="374.1" cy="86" r="4.6" fill="#6b2c2c"/><circle cx="468.7" cy="86" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="90.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=995</text><text x="120.0" y="116.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Samurai</text><line x1="290.3" y1="112" x2="467.5" y2="112" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="372.6" cy="112" r="4.6" fill="#6b2c2c"/><circle cx="406.0" cy="112" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="116.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=792</text><text x="120.0" y="142.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Rogue</text><line x1="272.2" y1="138" x2="452.1" y2="138" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="344.7" cy="138" r="4.6" fill="#6b2c2c"/><circle cx="348.7" cy="138" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="142.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,041</text><text x="120.0" y="168.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Barbarian</text><line x1="278.0" y1="164" x2="429.7" y2="164" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="340.8" cy="164" r="4.6" fill="#6b2c2c"/><circle cx="364.5" cy="164" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="168.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,165</text><text x="120.0" y="194.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Caveman</text><line x1="259.2" y1="190" x2="475.2" y2="190" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="339.9" cy="190" r="4.6" fill="#6b2c2c"/><circle cx="589.7" cy="190" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="194.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=317</text><text x="120.0" y="220.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Valkyrie</text><line x1="256.5" y1="216" x2="361.4" y2="216" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="302.1" cy="216" r="4.6" fill="#6b2c2c"/><circle cx="252.4" cy="216" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="220.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=3,199</text><text x="120.0" y="246.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Priest</text><line x1="235.8" y1="242" x2="374.2" y2="242" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="293.7" cy="242" r="4.6" fill="#6b2c2c"/><circle cx="367.6" cy="242" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="246.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=920</text><text x="120.0" y="272.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Knight</text><line x1="223.6" y1="268" x2="367.4" y2="268" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="282.0" cy="268" r="4.6" fill="#6b2c2c"/><circle cx="322.3" cy="268" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="272.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=900</text><text x="120.0" y="298.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Monk</text><line x1="218.5" y1="294" x2="339.6" y2="294" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="264.5" cy="294" r="4.6" fill="#6b2c2c"/><circle cx="338.1" cy="294" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="298.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=744</text><text x="120.0" y="324.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wizard</text><line x1="229.7" y1="320" x2="301.2" y2="320" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="259.1" cy="320" r="4.6" fill="#6b2c2c"/><circle cx="231.3" cy="320" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="324.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=4,853</text><text x="120.0" y="350.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Healer</text><line x1="203.3" y1="346" x2="342.6" y2="346" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="256.9" cy="346" r="4.6" fill="#6b2c2c"/><circle cx="321.6" cy="346" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="350.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=618</text><text x="120.0" y="376.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Ranger</text><line x1="202.9" y1="372" x2="347.0" y2="372" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="256.8" cy="372" r="4.6" fill="#6b2c2c"/><circle cx="365.5" cy="372" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="376.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=580</text><text x="120.0" y="402.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Archeologist</text><line x1="183.5" y1="398" x2="262.6" y2="398" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="215.2" cy="398" r="4.6" fill="#6b2c2c"/><circle cx="244.3" cy="398" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="402.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,434</text><text x="130.0" y="436.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Adjusted for who plays each role and for practice.</text></svg>
```

According to our models, Samurai and Barbarian make slightly easier games than Valkyrie: 7.1% and 6.5% of their games kill Medusa, against 5.2%, and 2.7% and 2.3% ascend, against 1.9%. The intervals overlap, so this is a lean, not a ranking. All three are tanky fighters, and the edges are small. The Samurai is Fast from turn 1 and has a bow with a stack of ya. The Barbarian starts poison resistant, which takes the poison instadeath out of the early dungeon. The Valkyrie gets cold resistance and stealth by experience level 3 but no speed until level 7, and she is the role most beginners pick.

Contrary to popular belief, the Tourist is not the hardest ascension. By our calculations that honor belongs to the Archeologist, who ascends in under 1% of games, last of the 13 roles. The Tourist's hard part is the midgame, and 64% of Tourists die before turn 5,000. A Tourist who survives has gold for early protection from a Minetown priest, and later the Platinum Yendorian Express Card, which gives magic resistance and can recharge wands. Those serve it well in the endgame, and Tourists convert Medusa kills into ascensions better than any role but Caveman. The Archeologist starts weak and stays weak: 37% die on Dlvl 1 to 4, and its knowledge of scrolls and gems does not turn into strength later.

The most popular character, the Wizard, is also one of the hardest to play well. Only 14% of Wizards reach Sokoban and 3% get the Mines' End luckstone. The 54 who ascended all reached Minetown and a temple, 98% entered Sokoban, 91% took its prize and 93% brought home the luckstone. Almost all of them (61 of 66 in the dumplogs) ended with Magicbane, and they used more wishes than any other role to build the character, 8.1 on average against 4.4 to 5.9. A Wizard who does the whole early route is a different player from the other 99% of Wizards.

### Race

Human characters kill Medusa in 4.5% of games, against 2.9% to 4.0% for the other races. The clearest case is the Valkyrie: human Valkyries killed Medusa in 5.4% of 1,563 games and ascended 28 times, and dwarvish Valkyries in 2.5% of 1,636 games and ascended 15 times. If you are choosing for a first ascension, take the human Valkyrie.

Alignment and gender make no measurable difference: lawful 4.2%, neutral 3.8% and chaotic 3.8% killed Medusa, and female 4.2% against male 3.8%.

## How far games go

Most games end early, and they end the same way. Of the 17,558 games in the data that lasted a thousand turns, half were over by turn 2,800, and a quarter of them by 1,700. The median game ends on Dlvl 5.

<!-- audit
2026-12-25: turns, maxlvl, achievements from the NAO 5.0 xlogfile (cohort in tools/analyze.py).
- "reach depth N" counts maxlvl, the deepest level number reached in any branch (the Mines and Sokoban count by their depth, so a Mines' End visit counts as Dlvl 10-13).
- "Bigroom" appears in only some dungeons (dungeon.lua gives it a probability), so its percentage is not a share of all games that could have visited it.
- "killed Medusa", the Bell, Candelabrum, Book, invocation and Amulet are achievements recorded when first obtained (topten.c).
-->

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 363" role="img" aria-label="How deep games go" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >How deep games go</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">share of games that reach at least this depth, counting any branch</text><text x="92.0" y="70.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 2+</text><rect x="100" y="56" width="506.2" height="20" fill="#6b2c2c" rx="2"/><text x="612.2" y="70.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >99.2%</text><text x="92.0" y="97.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 4+</text><rect x="100" y="83" width="453.7" height="20" fill="#6b2c2c" rx="2"/><text x="559.7" y="97.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >89.0%</text><text x="92.0" y="124.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 6+</text><rect x="100" y="110" width="305.5" height="20" fill="#6b2c2c" rx="2"/><text x="411.5" y="124.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >59.9%</text><text x="92.0" y="151.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 8+</text><rect x="100" y="137" width="165.1" height="20" fill="#6b2c2c" rx="2"/><text x="271.1" y="151.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >32.4%</text><text x="92.0" y="178.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 10+</text><rect x="100" y="164" width="87.9" height="20" fill="#6b2c2c" rx="2"/><text x="193.9" y="178.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >17.2%</text><text x="92.0" y="205.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 12+</text><rect x="100" y="191" width="51.8" height="20" fill="#6b2c2c" rx="2"/><text x="157.8" y="205.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >10.2%</text><text x="92.0" y="232.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 15+</text><rect x="100" y="218" width="33.4" height="20" fill="#6b2c2c" rx="2"/><text x="139.4" y="232.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >6.5%</text><text x="92.0" y="259.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 20+</text><rect x="100" y="245" width="27.4" height="20" fill="#6b2c2c" rx="2"/><text x="133.4" y="259.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >5.4%</text><text x="92.0" y="286.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 25+</text><rect x="100" y="272" width="22.1" height="20" fill="#6b2c2c" rx="2"/><text x="128.1" y="286.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >4.3%</text><text x="92.0" y="313.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 30+</text><rect x="100" y="299" width="15.4" height="20" fill="#6b2c2c" rx="2"/><text x="121.4" y="313.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.0%</text><text x="92.0" y="340.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Dlvl 40+</text><rect x="100" y="326" width="13.9" height="20" fill="#6b2c2c" rx="2"/><text x="119.9" y="340.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.7%</text></svg>
```

*Share of games that reach each depth. The Mines and Sokoban count by their level numbers.*

Three games in five reach Dlvl 6, one in three reaches Dlvl 8, and one in six reaches Dlvl 10. After that the curve flattens: of the games that make it past 12, about four in ten go on to Dlvl 25 or deeper. The dungeon above Dlvl 10 is where nearly everything is decided.

### The funnel

The game records the milestones a character reaches, which lets us follow a typical run from the top.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 458" role="img" aria-label="How far games get" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >How far games get</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">share of 17,558 games that lasted 1,000+ turns</text><text x="192.0" y="70.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Enter the Mines</text><rect x="200" y="56" width="387.8" height="20" fill="#6b2c2c" rx="2"/><text x="593.8" y="70.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >75.7%</text><text x="192.0" y="97.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Reach Minetown</text><rect x="200" y="83" width="182.2" height="20" fill="#6b2c2c" rx="2"/><text x="388.2" y="97.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >35.5%</text><text x="192.0" y="124.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Mines' End luckstone</text><rect x="200" y="110" width="35.0" height="20" fill="#6b2c2c" rx="2"/><text x="241.0" y="124.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >6.8%</text><text x="192.0" y="151.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Enter Sokoban</text><rect x="200" y="137" width="96.0" height="20" fill="#6b2c2c" rx="2"/><text x="302.0" y="151.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >18.7%</text><text x="192.0" y="178.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Sokoban prize</text><rect x="200" y="164" width="32.4" height="20" fill="#6b2c2c" rx="2"/><text x="238.4" y="178.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >6.3%</text><text x="192.0" y="205.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Bigroom (where it exists)</text><rect x="200" y="191" width="21.5" height="20" fill="#6b2c2c" rx="2"/><text x="227.5" y="205.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >4.2%</text><text x="192.0" y="232.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Kill Medusa</text><rect x="200" y="218" width="20.3" height="20" fill="#6b2c2c" rx="2"/><text x="226.3" y="232.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >4.0%</text><text x="192.0" y="259.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Enter Gehennom</text><rect x="200" y="245" width="16.8" height="20" fill="#6b2c2c" rx="2"/><text x="222.8" y="259.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.3%</text><text x="192.0" y="286.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Bell of Opening</text><rect x="200" y="272" width="17.2" height="20" fill="#6b2c2c" rx="2"/><text x="223.2" y="286.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.4%</text><text x="192.0" y="313.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Candelabrum</text><rect x="200" y="299" width="13.3" height="20" fill="#6b2c2c" rx="2"/><text x="219.3" y="313.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.6%</text><text x="192.0" y="340.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Book of the Dead</text><rect x="200" y="326" width="12.5" height="20" fill="#6b2c2c" rx="2"/><text x="218.5" y="340.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.4%</text><text x="192.0" y="367.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Invocation</text><rect x="200" y="353" width="12.2" height="20" fill="#6b2c2c" rx="2"/><text x="218.2" y="367.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.4%</text><text x="192.0" y="394.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >The Amulet</text><rect x="200" y="380" width="11.9" height="20" fill="#6b2c2c" rx="2"/><text x="217.9" y="394.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.3%</text><text x="192.0" y="421.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Ascend</text><rect x="200" y="407" width="9.8" height="20" fill="#6b2c2c" rx="2"/><text x="215.8" y="421.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >1.9%</text><text x="200.0" y="452.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Achievements recorded by the game. Bigroom exists in only some dungeons.</text></svg>
```

*Share of games that reach each milestone. Bigroom exists in only some dungeons.*

Seventy-six percent of games enter the Gnomish Mines, and only 36% reach Minetown. Nineteen percent enter Sokoban and 6% take its prize. Four percent kill Medusa. Two percent ascend.

Two parts of this deserve a closer look.

**Between the milestones there is almost no further loss at the top.** Of the 696 games that killed Medusa, 565 entered Gehennom (81%). Of the 575 that entered Gehennom, 420 performed the invocation, and of those, 335 ascended. The early part of the funnel loses the most games by far, and nothing in the late part is as steep.

**The ascenders did the optional things.** All 335 ascenders entered the Mines. Of them, 297 (89%) took the Sokoban prize and 296 (88%) got the Mines' End luckstone. Among all games, those two milestones are 6% and 7%. Every one of the 696 Medusa-killers reached Minetown, and 99% of them entered a temple. A player who does the whole early route is a different player from one who skips it, and I can't say how much of the difference is the route and how much is the care it shows. But nobody on these records got to the end by skipping all of it.

### A successful game and an unsuccessful one

The game's own milestone list has no turn counts, so for timing I used the dumplogs of 954 games that got deep: 383 ascensions, and 571 that killed Medusa, entered Gehennom or reached Dlvl 20 and did not ascend. Each dumplog lists the turn of every major event.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 540" role="img" aria-label="A successful game and an unsuccessful one" style="display:block;margin:1.2em auto;max-width:800px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="400.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >A successful game and an unsuccessful one, milestone by milestone</text><text x="400.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">Bars: the middle half of games; dot: median. Brown: 383 ascensions. Grey: 571 deep games that did not ascend</text><line x1="150.0" y1="108" x2="150.0" y2="490" stroke="#c4a882" stroke-width=".6"/><text x="150.0" y="104.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >0k</text><line x1="197.1" y1="108" x2="197.1" y2="490" stroke="#c4a882" stroke-width=".6"/><text x="197.1" y="104.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >10k</text><line x1="244.3" y1="108" x2="244.3" y2="490" stroke="#c4a882" stroke-width=".6"/><text x="244.3" y="104.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >20k</text><line x1="291.4" y1="108" x2="291.4" y2="490" stroke="#c4a882" stroke-width=".6"/><text x="291.4" y="104.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >30k</text><line x1="338.6" y1="108" x2="338.6" y2="490" stroke="#c4a882" stroke-width=".6"/><text x="338.6" y="104.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >40k</text><line x1="385.7" y1="108" x2="385.7" y2="490" stroke="#c4a882" stroke-width=".6"/><text x="385.7" y="104.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >50k</text><line x1="432.9" y1="108" x2="432.9" y2="490" stroke="#c4a882" stroke-width=".6"/><text x="432.9" y="104.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >60k</text><line x1="480.0" y1="108" x2="480.0" y2="490" stroke="#c4a882" stroke-width=".6"/><text x="480.0" y="104.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >70k</text><text x="582.0" y="88.0" font-size="12.5" fill="#1a1a1a" text-anchor="middle" font-weight="700" >Faster</text><text x="660.0" y="88.0" font-size="12.5" fill="#1a1a1a" text-anchor="middle" font-weight="700" >Typical</text><text x="738.0" y="88.0" font-size="12.5" fill="#1a1a1a" text-anchor="middle" font-weight="700" >Slower</text><text x="665.0" y="64.0" font-size="12" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">Share of games that ascended</text><text x="665.0" y="106.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >by pace at this milestone</text><text x="140.0" y="136.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Enter the Mines</text><line x1="152.3" y1="128" x2="164.5" y2="128" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="153.4" y="123" width="5.5" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="155.5" cy="128" r="4" fill="#6b2c2c"/><rect x="153.5" y="137" width="5.9" height="10" fill="#8a8478" opacity=".4"/><circle cx="155.6" cy="142" r="4" fill="#8a8478"/><rect x="548" y="122" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.31"/><text x="583.0" y="139.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >42%</text><rect x="626" y="122" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.29"/><text x="661.0" y="139.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >40%</text><rect x="704" y="122" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.26"/><text x="739.0" y="139.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >38%</text><text x="140.0" y="174.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Reach Minetown</text><line x1="158.3" y1="166" x2="185.0" y2="166" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="161.6" y="161" width="12.5" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="166.5" cy="166" r="4" fill="#6b2c2c"/><rect x="160.5" y="175" width="13.1" height="10" fill="#8a8478" opacity=".4"/><circle cx="165.4" cy="180" r="4" fill="#8a8478"/><rect x="548" y="160" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.23"/><text x="583.0" y="177.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >35%</text><rect x="626" y="160" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.31"/><text x="661.0" y="177.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >42%</text><rect x="704" y="160" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.31"/><text x="739.0" y="177.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >42%</text><text x="140.0" y="212.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Enter Sokoban</text><line x1="170.8" y1="204" x2="242.5" y2="204" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="180.5" y="199" width="35.3" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="194.8" cy="204" r="4" fill="#6b2c2c"/><rect x="176.1" y="213" width="28.9" height="10" fill="#8a8478" opacity=".4"/><circle cx="186.8" cy="218" r="4" fill="#8a8478"/><rect x="548" y="198" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.19"/><text x="583.0" y="215.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >32%</text><rect x="626" y="198" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.28"/><text x="661.0" y="215.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >40%</text><rect x="704" y="198" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.47"/><text x="739.0" y="215.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >56%</text><text x="140.0" y="250.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Mines' End luckstone</text><line x1="182.1" y1="242" x2="277.2" y2="242" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="195.1" y="237" width="47.2" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="215.0" cy="242" r="4" fill="#6b2c2c"/><rect x="188.2" y="251" width="48.0" height="10" fill="#8a8478" opacity=".4"/><circle cx="207.8" cy="256" r="4" fill="#8a8478"/><rect x="548" y="236" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.24"/><text x="583.0" y="253.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >36%</text><rect x="626" y="236" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.34"/><text x="661.0" y="253.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >44%</text><rect x="704" y="236" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.38"/><text x="739.0" y="253.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >48%</text><text x="140.0" y="288.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Sokoban prize</text><line x1="191.4" y1="280" x2="269.9" y2="280" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="203.7" y="275" width="47.7" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="219.9" cy="280" r="4" fill="#6b2c2c"/><rect x="195.6" y="289" width="37.9" height="10" fill="#8a8478" opacity=".4"/><circle cx="213.7" cy="294" r="4" fill="#8a8478"/><rect x="548" y="274" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.20"/><text x="583.0" y="291.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >33%</text><rect x="626" y="274" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.32"/><text x="661.0" y="291.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >43%</text><rect x="704" y="274" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.47"/><text x="739.0" y="291.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >55%</text><text x="140.0" y="326.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Bigroom</text><line x1="185.4" y1="318" x2="274.4" y2="318" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="203.8" y="313" width="42.5" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="222.6" cy="318" r="4" fill="#6b2c2c"/><rect x="196.6" y="327" width="36.6" height="10" fill="#8a8478" opacity=".4"/><circle cx="215.6" cy="332" r="4" fill="#8a8478"/><rect x="548" y="312" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.28"/><text x="583.0" y="329.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >39%</text><rect x="626" y="312" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.34"/><text x="661.0" y="329.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >45%</text><rect x="704" y="312" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.50"/><text x="739.0" y="329.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >57%</text><text x="140.0" y="364.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Enter the Quest</text><line x1="219.7" y1="356" x2="344.5" y2="356" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="233.7" y="351" width="68.9" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="263.4" cy="356" r="4" fill="#6b2c2c"/><rect x="219.0" y="365" width="60.5" height="10" fill="#8a8478" opacity=".4"/><circle cx="245.4" cy="370" r="4" fill="#8a8478"/><rect x="548" y="350" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.19"/><text x="583.0" y="367.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >32%</text><rect x="626" y="350" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.35"/><text x="661.0" y="367.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >45%</text><rect x="704" y="350" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.46"/><text x="739.0" y="367.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >55%</text><text x="140.0" y="402.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Kill Medusa</text><line x1="252.4" y1="394" x2="387.8" y2="394" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="272.5" y="389" width="67.1" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="300.0" cy="394" r="4" fill="#6b2c2c"/><rect x="256.6" y="403" width="62.8" height="10" fill="#8a8478" opacity=".4"/><circle cx="288.0" cy="408" r="4" fill="#8a8478"/><rect x="548" y="388" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.16"/><text x="583.0" y="405.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >30%</text><rect x="626" y="388" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.33"/><text x="661.0" y="405.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >44%</text><rect x="704" y="388" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.44"/><text x="739.0" y="405.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >53%</text><text x="140.0" y="440.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Enter Gehennom</text><line x1="271.3" y1="432" x2="427.8" y2="432" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="294.6" y="427" width="77.0" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="325.8" cy="432" r="4" fill="#6b2c2c"/><rect x="274.5" y="441" width="74.0" height="10" fill="#8a8478" opacity=".4"/><circle cx="312.4" cy="446" r="4" fill="#8a8478"/><rect x="548" y="426" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.29"/><text x="583.0" y="443.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >40%</text><rect x="626" y="426" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.42"/><text x="661.0" y="443.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >51%</text><rect x="704" y="426" width="70" height="24" rx="3" fill="#6b2c2c" opacity="0.57"/><text x="739.0" y="443.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >63%</text><text x="140.0" y="478.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Game ends</text><line x1="332.8" y1="470" x2="560.2" y2="470" stroke="#6b2c2c" stroke-width="1.4" opacity=".55"/><rect x="363.4" y="465" width="111.6" height="10" fill="#6b2c2c" opacity=".4"/><circle cx="415.8" cy="470" r="4" fill="#6b2c2c"/><rect x="287.1" y="479" width="111.5" height="10" fill="#8a8478" opacity=".4"/><circle cx="338.9" cy="484" r="4" fill="#8a8478"/><text x="150.0" y="530.0" font-size="11.5" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Faster and slower are against the ascenders' quartiles. Games that died before a milestone are not in its grey bar.</text></svg>
```

A typical ascension takes about 56,000 turns, and the middle half run from 45,000 to 69,000. The median ascender enters the Mines at turn 1,200, reaches Minetown at 3,500, enters Sokoban at 9,500, finishes it at 14,800, kills Medusa at 31,800 and enters Gehennom at 37,300. Half the game is over before Medusa.

The unsuccessful games are faster at every milestone from Sokoban on, by 1,300 to 3,800 turns, and they end sooner: a median of 40,000 turns against 56,000. The two groups look the same through the Mines. They move through Sokoban, the Quest and Medusa a little quicker and then die, and the ones that ascend take their time.

The right side of the plot asks whether pace matters. For each milestone I sorted all the games by when they got there: faster than the quickest quarter of ascenders, in the middle half, or slower than the slowest quarter. Each box is the share of the games in that group that went on to ascend. At Medusa, for example, 30% of the games that killed her before turn 26,000 ascended, 44% of those between 26,000 and 40,000, and 53% of those after 40,000. Across all these games 40% ascended.

From Sokoban on, the slower a game reached a milestone, the more often it ascended. This is not a recommendation to stall. The games that reached Medusa quickly had skipped more on the way: 76% of them had taken the Sokoban prize first, against 92% of the slow ones, and 65% had entered the Quest, against 88%. The extra turns went into that preparation. The plot only includes games that got deep, so it cannot show how many fast games died earlier, which would make rushing look worse still. It also cannot show that slowing down a particular player would help: careful players may simply be both slower and better.

Fort Ludios has no achievement, so the only count comes from the same dumplogs: 183 of the 383 ascensions (48%) visited it, against 191 of the 571 deep games that did not ascend (33%).

### Where games end

Not counting quits, 16,326 of the games here ended in death, and 12,114 of those deaths came before turn 5,000. There are 5,773 deaths on Dlvl 1 to 4 and 8,172 on Dlvl 5 to 8, which together are 86% of every death in the data. Below Dlvl 12 there are only 754 deaths.

No single monster is to blame. The most common killer on Dlvl 1 to 4 is the giant bat, at 5.6% of deaths on those levels, and on Dlvl 5 to 8 it is the rothe at 4.0%. The dwarf is close behind in both. The rest of the top ten is gnome lords, soldier ants, hill orcs, mimics: the ordinary population of the early dungeon. The [chapter on early killers](#what-actually-kills-characters-early) looks at why these particular monsters win.

The pattern changes as you go down. On Dlvl 9 to 12 the leading killers are leocrottas, owlbears, soldier ants and mumakil. On Dlvl 13 to 24 they are rock trolls, cockatrices and lieutenants, and each is under 5%. Past Dlvl 25 the minotaur takes 11% of all deaths, and the Castle's collapsing drawbridge and lava each take several more.

### How the 696 Medusa-killers fell short

Of the 696 games that killed Medusa, 131 (19%) never entered Gehennom. They died between Dlvl 18 and 29, mostly on 25 to 29: the maze levels above the Castle and the Castle itself. The leading causes were minotaurs (21), the Castle's collapsing drawbridge (11), rock trolls and giant eels. Reaching Medusa and crossing the Castle are two different skills. The [chapter on the Castle](#medusa-the-castle-and-the-way-down) covers what is needed.

### The last gate

Of the 407 games that obtained the Amulet of Yendor, 335 ascended: 82%. The 72 that didn't mostly died on the last level of the endgame. Thirty-three were killed there by one of the Riders (Death, Famine or Pestilence), 11 by the priests and Angels of Moloch, and five left the dungeon without ascending. That is a small number of games, but nearly all of them died to the same things that the endgame chapter explains how to avoid.

## What an ascension looks like

A normal ascension takes about 57,000 game turns. The shortest on record took 21,491, and one in ten took more than 86,000. Played in real time, the median was 24 hours.

<!-- audit
2026-12-25: 335 ascensions in the NAO 5.0 xlogfile cohort (tools/analyze.py).
- turns, realtime (seconds of play recorded by the game), wish_cnt and the conduct list come straight from each xlogfile row.
- wish_cnt is the game's wish conduct counter (u.uconduct.wishes, topten.c): it counts every wish granted; the 208-wish outlier is one game.
- "sokoban" appears in the conduct list only when Sokoban was in play, and means the hero never broke a Sokoban rule (u.uconduct.sokocheat, topten.c); "polyselfless" and "polyless" are the polymorph-self and polypile conducts; "unrerolled" means the game did not use the reroll option.
-->

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" role="img" aria-label="How long an ascension takes" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >How long an ascension takes</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">game turns in 335 ascensions</text><line x1="54" y1="60.0" x2="684" y2="60.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="64.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >90</text><line x1="54" y1="106.0" x2="684" y2="106.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="110.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >68</text><line x1="54" y1="152.0" x2="684" y2="152.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="156.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >45</text><line x1="54" y1="198.0" x2="684" y2="198.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="202.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >23</text><line x1="54" y1="244.0" x2="684" y2="244.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="248.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >0</text><rect x="55.0" y="244.0" width="40.0" height="0.0" fill="#6b2c2c" rx="1.5"/><text x="75.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >10k</text><rect x="97.0" y="235.8" width="40.0" height="8.2" fill="#6b2c2c" rx="1.5"/><text x="117.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >20k</text><rect x="139.0" y="166.5" width="40.0" height="77.5" fill="#6b2c2c" rx="1.5"/><text x="159.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >30k</text><rect x="181.0" y="105.3" width="40.0" height="138.7" fill="#6b2c2c" rx="1.5"/><text x="201.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >40k</text><rect x="223.0" y="76.7" width="40.0" height="167.3" fill="#6b2c2c" rx="1.5"/><text x="243.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >50k</text><rect x="265.0" y="115.5" width="40.0" height="128.5" fill="#6b2c2c" rx="1.5"/><text x="285.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >60k</text><rect x="307.0" y="178.7" width="40.0" height="65.3" fill="#6b2c2c" rx="1.5"/><text x="327.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >70k</text><rect x="349.0" y="197.1" width="40.0" height="46.9" fill="#6b2c2c" rx="1.5"/><text x="369.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >80k</text><rect x="391.0" y="231.8" width="40.0" height="12.2" fill="#6b2c2c" rx="1.5"/><text x="411.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >90k</text><rect x="433.0" y="227.7" width="40.0" height="16.3" fill="#6b2c2c" rx="1.5"/><text x="453.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >100k</text><rect x="475.0" y="239.9" width="40.0" height="4.1" fill="#6b2c2c" rx="1.5"/><text x="495.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >110k</text><rect x="517.0" y="237.9" width="40.0" height="6.1" fill="#6b2c2c" rx="1.5"/><text x="537.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >120k</text><rect x="559.0" y="239.9" width="40.0" height="4.1" fill="#6b2c2c" rx="1.5"/><text x="579.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >130k</text><rect x="601.0" y="244.0" width="40.0" height="0.0" fill="#6b2c2c" rx="1.5"/><text x="621.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >140k</text><rect x="643.0" y="235.8" width="40.0" height="8.2" fill="#6b2c2c" rx="1.5"/><text x="663.0" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >150k</text><line x1="243.0" y1="54" x2="243.0" y2="244" stroke="#1a1a1a" stroke-dasharray="4 3" stroke-width="1"/><text x="248.0" y="66.0" font-size="12" fill="#1a1a1a" text-anchor="start" font-weight="400" >median 56,967</text><text x="369.0" y="276.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >turns (thousands)</text><text x="14.0" y="152.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" transform="rotate(-90 14 152.0)">games</text></svg>
```

*Game turns of 335 ascensions. The shortest are around 21,000.*

The distribution has a long right tail. Most ascensions are slow and careful: 40,000 to 80,000 turns, with most between 40,000 and 60,000. Compare that to the median game, which ends at 2,800 turns. When the data says "a thousand turns" it means a game that got through the first level or two. An ascension is twenty times longer.

That matters for how you spend time. Ascenders aren't racing the clock, because there isn't one apart from hunger, and a character that is speeding to the bottom tends to arrive early and die. The human ascenders in the NAO records studied for the [plan chapter](#a-plan-for-a-first-ascension) spend the first 20,000 to 25,000 turns on Dlvl 1 to 8.

### Wishes are normal

Only 26 of 335 ascensions made no wish. The median was five, and the most common count was five (60 games), then six (52), then four (51).

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" role="img" aria-label="Wishes made by ascenders" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Wishes made by ascenders</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">335 ascensions</text><line x1="54" y1="60.0" x2="684" y2="60.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="64.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >66</text><line x1="54" y1="106.0" x2="684" y2="106.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="110.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >50</text><line x1="54" y1="152.0" x2="684" y2="152.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="156.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >33</text><line x1="54" y1="198.0" x2="684" y2="198.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="202.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >16</text><line x1="54" y1="244.0" x2="684" y2="244.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="248.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >0</text><rect x="55.0" y="171.5" width="43.0" height="72.5" fill="#6b2c2c" rx="1.5"/><text x="76.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >0</text><rect x="100.0" y="238.4" width="43.0" height="5.6" fill="#6b2c2c" rx="1.5"/><text x="121.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >1</text><rect x="145.0" y="188.2" width="43.0" height="55.8" fill="#6b2c2c" rx="1.5"/><text x="166.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >2</text><rect x="190.0" y="140.8" width="43.0" height="103.2" fill="#6b2c2c" rx="1.5"/><text x="211.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >3</text><rect x="235.0" y="101.8" width="43.0" height="142.2" fill="#6b2c2c" rx="1.5"/><text x="256.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >4</text><rect x="280.0" y="76.7" width="43.0" height="167.3" fill="#6b2c2c" rx="1.5"/><text x="301.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >5</text><rect x="325.0" y="99.0" width="43.0" height="145.0" fill="#6b2c2c" rx="1.5"/><text x="346.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >6</text><rect x="370.0" y="146.4" width="43.0" height="97.6" fill="#6b2c2c" rx="1.5"/><text x="391.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >7</text><rect x="415.0" y="168.7" width="43.0" height="75.3" fill="#6b2c2c" rx="1.5"/><text x="436.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >8</text><rect x="460.0" y="210.5" width="43.0" height="33.5" fill="#6b2c2c" rx="1.5"/><text x="481.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >9</text><rect x="505.0" y="235.6" width="43.0" height="8.4" fill="#6b2c2c" rx="1.5"/><text x="526.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >10</text><rect x="550.0" y="235.6" width="43.0" height="8.4" fill="#6b2c2c" rx="1.5"/><text x="571.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >11</text><rect x="595.0" y="230.1" width="43.0" height="13.9" fill="#6b2c2c" rx="1.5"/><text x="616.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >12</text><rect x="640.0" y="241.2" width="43.0" height="2.8" fill="#6b2c2c" rx="1.5"/><text x="661.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >13</text><text x="369.0" y="276.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >wishes in the game</text><text x="14.0" y="152.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" transform="rotate(-90 14 152.0)">games</text><text x="54.0" y="294.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">26 ascenders never made a wish.</text></svg>
```

*Wishes made in each ascension. One game with 208 wishes is left off the right edge.*

Wishes are part of the normal route, not a fluke. The [chapter on wishes](#wishes) covers where they come from and what to ask for.

### The conducts

The game also records the conducts a character kept.

| Conduct | Ascensions | Share |
|---|---:|---:|
| Never rerolled the starting inventory | 325 | 97% |
| Never broke a Sokoban rule | 229 | 68% |
| Never polymorphed yourself | 196 | 59% |
| Never wished for an artifact | 195 | 58% |
| Never polymorphed objects | 55 | 16% |
| Never genocided | 41 | 12% |
| Never wished at all | 26 | 8% |
| Vegetarian | 8 | 2% |
| Atheist | 5 | 1.5% |

A few of these are interesting. At most a third of ascenders broke a Sokoban rule, so the Luck penalty for it doesn't end a run: the [Sokoban section](#mines-sokoban-and-the-order-to-do-them) says what it costs. A majority never polymorphed themselves. Almost nobody keeps a food-restricted conduct all the way.

The one thing to read from the first row is that the ordinary way to play, with no reroll, is also the way almost everybody ascends. The nethackrc in this book leaves reroll off.

# Part Two: The First Two Thousand Turns

## The opening turns

Of the games in the data that reached turn 1,000, 31% were dead before turn 2,000. The monsters that did it are the subject of [the chapter on early killers](#what-actually-kills-characters-early). This chapter covers the decisions that come first: what to do with your kit and your pet, when the first prayer works, how Elbereth behaves in 5.0, and what to leave alone.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 388" role="img" aria-label="Dead before turn 2,000" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Dead before turn 2,000</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">share of 17,558 games that reached turn 1,000, by role</text><text x="122.0" y="68.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Healer</text><rect x="130" y="56" width="386.8" height="17" fill="#6b2c2c" rx="2"/><text x="522.8" y="68.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >40.3%</text><text x="122.0" y="90.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Knight</text><rect x="130" y="78" width="349.9" height="17" fill="#6b2c2c" rx="2"/><text x="485.9" y="90.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >36.4%</text><text x="122.0" y="112.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Priest</text><rect x="130" y="100" width="349.6" height="17" fill="#6b2c2c" rx="2"/><text x="485.6" y="112.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >36.4%</text><text x="122.0" y="134.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Caveman</text><rect x="130" y="122" width="348.3" height="17" fill="#6b2c2c" rx="2"/><text x="484.3" y="134.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >36.3%</text><text x="122.0" y="156.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Rogue</text><rect x="130" y="144" width="335.7" height="17" fill="#6b2c2c" rx="2"/><text x="471.7" y="156.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >35.0%</text><text x="122.0" y="178.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Ranger</text><rect x="130" y="166" width="319.4" height="17" fill="#6b2c2c" rx="2"/><text x="455.4" y="178.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >33.3%</text><text x="122.0" y="200.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Archeologist</text><rect x="130" y="188" width="318.7" height="17" fill="#6b2c2c" rx="2"/><text x="454.7" y="200.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >33.2%</text><text x="122.0" y="222.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Tourist</text><rect x="130" y="210" width="305.8" height="17" fill="#6b2c2c" rx="2"/><text x="441.8" y="222.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >31.9%</text><text x="122.0" y="244.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wizard</text><rect x="130" y="232" width="298.3" height="17" fill="#6b2c2c" rx="2"/><text x="434.3" y="244.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >31.1%</text><text x="122.0" y="266.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Samurai</text><rect x="130" y="254" width="287.3" height="17" fill="#6b2c2c" rx="2"/><text x="423.3" y="266.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >29.9%</text><text x="122.0" y="288.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Valkyrie</text><rect x="130" y="276" width="251.5" height="17" fill="#6b2c2c" rx="2"/><text x="387.5" y="288.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >26.2%</text><text x="122.0" y="310.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Barbarian</text><rect x="130" y="298" width="229.9" height="17" fill="#6b2c2c" rx="2"/><text x="365.9" y="310.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >23.9%</text><text x="122.0" y="332.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Monk</text><rect x="130" y="320" width="228.4" height="17" fill="#6b2c2c" rx="2"/><text x="364.4" y="332.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >23.8%</text><text x="122.0" y="354.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >All roles</text><rect x="130" y="342" width="296.1" height="17" fill="#6b2c2c" rx="2"/><text x="432.1" y="354.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >30.8%</text><text x="130.0" y="382.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Games that die before turn 1,000 are not in the data, so the true early death rate is higher.</text></svg>
```

*Share of games alive at turn 1,000 that were dead before turn 2,000, by role. Games that ended earlier are not counted, so the true rates are higher.*

Players pick their roles, and Monk and Barbarian attract people with some experience while Healer does not. Still, the order roughly follows starting hit points and armor.

### Know what your kit is for

<!-- audit
2026-12-25 starting inventories checked against u_init.c (5.0):
- Archeologist: a worn fedora raises the Luck baseline by 1 (timeout.c nh_timeout, baseluck += 1), so Luck moves from 0 to +1 at the next turn divisible by 600 and stays. Bullwhip is d2; pick-axe skill can reach Expert.
- Healer: 4 healing + 4 extra healing. healup() adds max HP only when the heal overflows: healing +1 (uncursed or blessed), extra healing +2 uncursed or +5 blessed (potion.c peffect_healing, peffect_extra_healing). Companion errors: none on this.
- Tourist: the potions are extra healing (2), not healing; 4 magic mapping; 10 random food items (u_init.c Tourist[]). The Companion said "a couple of healing potions". Camera: flash_hits_mon (uhitm.c): within 2 squares (dist2 < 9) a monster flees 3 times in 4, and at dist2 < 3 (adjacent) blindness has no timer, i.e. permanent; further away it lasts rnd(1+50/dist2) turns.
- Wizard: no food at all, and none added for orcs (u_init.c Wizard[], u_init_race).
- Knight: mounting fails if ulevel + tameness < rnd(20) (steed.c mount_steed), damage rn1(5,10) = 10..14. A starting pony has tameness 10 (dog.c initedog): XL1 fails 9 in 20, XL5 5 in 20, XL10 never.
- Rogue: the kit has a potion of sickness; only missiles (darts, arrows, shuriken) can be poisoned, not daggers (is_poisonable).
- Starting alignment record 0 for Cav, Pri, Tou, Val, Wiz; 10 for the rest (role.c initrecord).
-->

Most roles need no advice: wield what you start with and hit things. A few kits have a use people miss.

**Archeologist.** Wear the fedora. In 5.0 it raises your Luck by one, arriving at the next turn divisible by 600 and staying. That helps your prayers, as the prayer section explains. Wield the pick-axe, not the whip: it does d6 and is your best skill.

**Healer.** The eight potions are your hit points. A potion that heals past your maximum raises the maximum: one point for healing, two for extra healing, five for blessed extra healing. At level 1 your maximum is about a dozen, so any potion drunk in an emergency overflows. Drink them when you are in trouble and collect the gain anyway. The wand of sleep is a ray and bounces back off walls, so don't zap it at one next to you.

**Knight.** Walk for now. Mounting fails if your level plus the pony's tameness is below a d20 roll, and a fresh pony has tameness 10. At level 1 you fall off 45% of the time for 10 to 14 damage, most of your hit points. At level 5 it is still one try in four. At level 10 it cannot fail.

**Tourist.** The two potions are extra healing, the scrolls are magic mapping, and the darts are your only real weapon, so throw them from behind the pet. The camera is better than it looks: a flash from adjacent blinds a monster for good, and within two squares it also flees three times in four. A blind monster ignores Elbereth, so choose one or the other.

**Wizard.** You have no food. Hungry arrives around turn 750 and Weak around 850, so your first prayer is likely decided by hunger. Eat what you and the kitten kill. Take off the cloak of magic resistance before you read-test scrolls: destroy armor hits the cloak first.

**Everyone else.** Valkyries, Barbarians, Samurai and Cavemen can simply fight; follow the rest of this chapter anyway. Rangers and Rogues should shoot or throw before contact and melee only what is already hurt.

### The pet will not feed itself

Your pet's hunger clock starts at about turn 1,000. Five hundred turns later it is "confused from hunger" and down to a third of its hit points, and 250 turns after that it starves: turn 1,750 if it never eats. It eats fresh corpses whenever it stands on one, hungry or not, so it eats what dies near it. Let it. When something dies next to your pet, step off and don't take the meal unless you are Weak.

Pets also leave. One that is not adjacent when you take the stairs stays behind, and each 150 turns apart costs one point of loyalty. A starting pet has ten, so about 1,500 turns away is enough for it to go wild or hostile, and sooner if it would have starved in the meantime. That is the likely source of the 378 deaths in the data, out of 16,255, that name a kitten or little dog as the killer; some name the animal ("a kitten called Dot"). The data can't say how many were abandoned pets. Hitting your own pet does the same thing faster.

What a pet will fight changed in 5.0. At full health it attacks monsters up to two levels above its own; each fifth of health it loses lowers that by one, so at 60% to 80% it fights only its own level or lower. A little dog (level 2) takes on a gnome lord or a dwarf when healthy and never a small mimic. It attacks peaceful monsters freely and you pay nothing. It avoids a floating eye nine times in ten, and the tenth time it attacks and is paralyzed. A little dog or kitten moves at 18, which makes it the best answer to a giant bat.

On the stairs, wait until the pet is adjacent. One that is eating or trapped won't follow.

### The first prayer

<!-- audit
2026-12-25 prayer rules re-read in the 5.0 source:
- Timeout starts at 300 and drops 1 per turn (u_init.c, allmain.c). Major trouble is answered at timeout <= 200, minor at <= 100 (pray.c can_pray). A prayer that is too soon: timeout += rnz(250), Luck -3, god angered (pray.c prayer_done p_type 0 -> gods_upset).
- Major troubles: Weak hunger, HP <= 5 or HP*divisor <= maxHP with divisor 5 at XL1-5, 6 at XL6-13, 7 at 14-21 (maxHP capped at 15*XL), stoning, sliming, strangling, sickness, lava, cursed levitation, lycanthropy. Minor: cursed items, Hungry, blindness, stun, confusion (pray.c critically_low_hp, in_trouble). Prayer fixes Weak by resetting nutrition to 900.
- pleased(): record < 4 (STRIDENT): action = 1 if record > 0, else 0 on half of rnl(2) draws; action 0 fixes nothing. Off an altar action = rn1(Luck+2,1) capped at 3: action 3 (needed to fix minor trouble) has chance Luck/(Luck+2): 1/3 at Luck 1, 3/5 at Luck 3. At Luck 0 minor troubles are never fixed.
- Start record: 0 for Cav, Pri, Tou, Val, Wiz (role.c). xkilled adds mtmp->malign: set_malign gives always-hostile and coaligned 0 (neutral hero vs newts, jackals, rats), always-hostile not coaligned max(5,|align|), other hostile coaligned 3 or more, other hostile not coaligned |align| (makemon.c set_malign, mon.c xkilled).
- New timeout after a successful prayer is rnz(350): over 300,000 simulated draws, median 349, 75th percentile 582, 90th 880, 99th 1892; chance a repeat major-trouble prayer works after 300 / 500 / 1000 turns is 66% / 88% / 94.5%.
- Luck < 0 fails every prayer; Friday the 13th sets the Luck baseline to -1 (timeout.c, allmain.c). Mirror broken: Luck -2 (dothrow.c, uhitm.c).
- Companion errors: Rule 4 says prayer "will almost certainly save you" with decent alignment; it misses the alignment-0 coin flip for five roles.
-->

Your god answers a prayer about serious trouble once the prayer timeout is 200 or less. It starts at 300 and drops by one a turn, so a real emergency is answered from about turn 100. The old advice to wait a thousand turns is wrong, and has cost players a prayer that would have worked.

Serious trouble means Weak from hunger, choking, stoning or sliming, food poisoning or illness, lycanthropy, cursed levitation, or low hit points. Low is 5 or fewer, or a fifth of your maximum or less, at levels 1 to 5 (a sixth at 6 to 13). At 16 maximum the number is 5; at 40, 8. There is a gap between "too healthy to pray" and "one hit from dead", and at 6 hit points a dwarf with a mattock lives in it. Escape or Elbereth first; pray when you can't.

Three things disappoint a first prayer.

*Alignment zero.* Valkyries, Wizards, Priests, Cavemen and Tourists begin at alignment 0; the other roles begin at 10. At zero your god does nothing half the time, which is a coin flip at the worst moment. Any positive alignment is enough for your god to fix your worst problem, so kill something hostile before you need it. What counts is not obvious. Killing an always-hostile monster of your own alignment earns nothing, and for a neutral hero that includes newts, jackals and sewer rats. Always-hostile monsters of a different alignment are worth at least 5, so a lawful or chaotic hero gets it from anything hostile, and a neutral one wants a kobold or a goblin.

*Minor trouble.* Off an altar, at Luck 0, your god fixes only major trouble. Praying because you are merely Hungry, or because your armor is cursed, gets "You feel that your god is pleased" and nothing else, and resets the timeout. Minor trouble is fixed only when Luck is above zero, and then only some of the time: one prayer in three at Luck 1.

*Luck below zero.* Every prayer fails. That includes a Sokoban shortcut, a killed peaceful (half the time) and a broken mirror. On a Friday the 13th your Luck is -1 from the start and no prayer works at all.

A prayer made too soon is worse than none: it costs 3 Luck and angers your god. After a good prayer the next timeout is random and wide: half of them are 350 or less, one in ten is over 880. A second major-trouble prayer works two times in three after 300 turns, nine times in ten after 500, and nineteen times in twenty after 1,000.

<!-- audit
2026-12-25 food: Hungry at nutrition <= 150, Weak <= 50, start 900, ration 800, cram 600, lembas 800, tripe 200 (eat.c newuhs, objects.h). Corpse age: always safe under 30 turns, always tainted past about 175 (eat.c; Companion audit 2026-05-18).
-->

Food is mostly a prayer question for the first thousand turns. You start with 900 nutrition and use one a turn. Eat fresh corpses (under 30 turns old) and save the rations for levels where nothing is edible. If you are Weak and the prayer is available, pray: it resets you to 900. Don't pray for Hungry.

### Elbereth, 5.0 version

<!-- audit
2026-12-25 Elbereth checked against 5.0 (engrave.c, monmove.c, mon.c, allmain.c, hack.c):
- Engraving is now an occupation (engrave.c engrave()): fingers in dust write 10 characters per action, so Elbereth takes one action and exists from then on; a dulled weapon or a gem writes 1 character per action. The Companion's "instant/several turns" table is right for 5.0 only in effect.
- Nothing in 5.0 smudges or erases an engraving because a monster was frightened by it: sengr_at is called only from onscary (monmove.c), teleport.c and the hypocrite check (mon.c); distfleeck sets scared for an adjacent monster and calls monflee for rnd(10) turns, rnd(100) one time in seven. The older rule (a scared monster erases it one time in seven) is from memory of 3.6 and not checkable here.
- Ways it wears: monsters acting on their own square (monmove.c wipe_engr_at), you fighting, throwing, kicking, applying a whip or digging (uhitm.c, dothrow.c, dokick.c, apply.c, dig.c: u_wipe_engr), you leaving the square (hack.c maybe_smudge_engr, up to rnd(5) characters on the old and new squares), and a random scuff of 1 to 3 characters on 1 turn in 40+3*Dex (allmain.c). Being hit does not scuff (mhitu.c has no wipe call).
- Each dust character becomes a random symbol with probability 1/25 when written (engrave.c): 28% of Elbereths. Matching is case-insensitive and needs the whole engraving to be the word (sengr_at strict).
- Ignored by humans and elves (S_HUMAN), unique monsters, minotaurs, shopkeepers and guards, priests in their temple, blind and peaceful monsters, the Riders, Angels, lawful minions and the Wizard; dead in Gehennom and the endgame (monmove.c onscary). A scared monster with no square to move to attacks anyway (monmove.c panicattk).
- Hypocrisy (mon.c setmangry): any attack from the square deletes the engraving, whatever its kind, if the target would have respected it or is peaceful, and costs 5 alignment (rnd(5) if record <= 5). Companion's audit of 2026-05-23 confirmed for thrown, zapped and cast attacks.
-->

Elbereth in 5.0 is a different tool from the one in older guides. Write it with `E`, `-` for your fingers, and the word; if something is already written there, answer no to adding to it. It takes one action. Look at it afterward with `:`: more than one dust Elbereth in four is misspelled, and the game says "You write in the dust" either way.

A monster that is next to you, would respect the word, and sees you standing on it, turns and runs for a few turns. It does nothing else:

- Anything at range keeps firing. Archers, spell-casters and gnomes with crossbows ignore it; break line of sight instead.
- Humans and elves, minotaurs, shopkeepers, guards, uniques and blind monsters walk through it.
- A frightened monster with nowhere to go attacks anyway. A dead-end corridor with three more behind the first is that case.

Better than before: a monster being scared no longer smudges it, and being hit no longer scuffs it. You wear it out yourself. Standing on it scuffs it about once in 80 turns, and stepping off it smudges it, so a long rest needs a look at the word every few turns.

Worse than before: any attack from the square, melee, thrown, fired, zapped or cast, deletes the engraving whatever it was made of, and you lose alignment and get "You feel like a hypocrite". The wipe only happens when the target would have respected it, so hitting a human or a blind monster from Elbereth is free. It also kills the old Rogue habit of standing on Elbereth in a doorway and throwing daggers at whatever waits outside.

So write it to stop fighting, not to fight: when you are hurt and can't leave, and before the dwarf has made the last of your hit points. Then quaff, eat, change weapons, put on armor, wait for the pet. When you want the fight back, step off. Burning it with a wand of fire or lightning stops the scuffing, but your own attacks still erase it.

A scroll of scare monster does the same thing without the engraving's weaknesses, but turns to dust if you pick it up the wrong way. Pick one up once; after that, drop it only where you mean to leave it.

### Fight on the stairs

<!-- audit
2026-12-25 stairs and resting:
- Only some monsters follow you across a staircase: your pets, a shopkeeper you owe, the Wizard, and adjacent monsters flagged as stalkers that are not fleeing (mondata.c levl_follower, dog.c keepdogs). Of the early killers in the data only the homunculus is a stalker (monsters.h M2_STALK): giant bat, dwarf, dwarf lord, rothe, giant, soldier and fire ants, gnome and gnome lord, hill orc, hobbit, small mimic, pony, jackal and giant spider are not. Zombies and imps are stalkers too.
- 5.0 hit point regeneration below level 10 is a per-turn chance of (level + Con)% to heal 1 HP when not encumbered (allmain.c regen_hp); 3.4.3 healed far more slowly at low level.
-->

Almost nothing on the first eight levels follows you up or down a staircase. The monsters that do are your pets, a shopkeeper you owe, and adjacent "stalkers" that are not running away: zombies, imps, homunculi. Giant bats, dwarves, rothes, ants, gnomes, hill orcs and mimics stay behind. This is the most reliable escape the early game offers, and few players use it. Fight on the stairs when you are unsure, and when your hit points are under half, go up and rest there.

Resting works better in 5.0 than it used to. Each turn you heal a point with probability (level + Constitution) percent, so at level 1 with Con 16 you recover about one hit point in six turns, and a hundred turns of `20s` puts back most of a level 1 hero's health. Monsters you left are still on the level when you return, so the stairs buy time, not a kill. Use the time to put on armor, eat and let the pet catch up.

### Unknown items on the first four levels

<!-- audit
2026-12-25 supply chests (mklev.c): every level above the Oracle has a 2/3 chance of one chest (2/3) or large box (1/3), locked 5/6, holding a potion of healing (half the time, sometimes two) or one of extra healing, speed, gain energy, enchant weapon, enchant armor, confuse monster, scare monster (rerolled if cursed), wand of digging, or a healing spellbook. The level with the Mines stairs gets a food ration (3/5), cram or lembas.
2026-12-25 scroll probabilities per 1000 (objects.h): identify 180, light 90, enchant weapon 80, remove curse 65, enchant armor 63, teleportation 55, destroy armor 45, create monster 45, magic mapping 45, amnesia 35, fire 30, punishment 15. Destroy armor picks the cloak first, then body armor, with a 1/4 chance each that a helmet, gloves, boots or shield replaces the choice (do_wear.c some_armor).
2026-12-25 fountains (fountain.c): a quaff rolls 1-30; 23 is a water demon, a wish only if rnd(100) > 80 + level (17% at Dlvl 3); 21 poison, 22 snakes, 28 a nymph.
2026-12-25 #force (Companion audit 2026-12-03, lock.c): a blade breaks about 0.7% a turn against a 6% a turn chance to open, about one attempt in ten; a blunt weapon destroys the box a third of the time and shatters potions.
2026-12-25 engrave-testing a wand uses a charge (engrave.c zapwand/zappable); digging, fire and lightning identify themselves.
-->

Every level above the Oracle has a two in three chance of a supply chest, new in 5.0 and the best thing in the early dungeon. It is usually a chest, sometimes a large box, usually locked, and holds at least one item for staying alive: half the time a potion of healing, otherwise extra healing, speed, energy, enchant armor or weapon, confuse monster, scare monster, a wand of digging or a healing spellbook. Open every box you see on those levels. A lock pick, key or credit card opens one safely; forcing it with a blade breaks the blade about one time in ten, and bashing it with a blunt weapon wrecks the box a third of the time, potions included. The level with the Mines stairs holds food the same way.

For unknown scrolls, a shop price is the first test: the cheapest scroll, 20 zorkmids before markup, is identify, and identify is also the most common scroll (18%). Reading the rest at full health is a fair gamble. Destroy armor (4.5%) takes your cloak, amnesia (3.5%) takes some of your map and discoveries, fire (3%) singes, punishment (1.5%) chains a ball to you. None of them kills a healthy character. Potions are riskier and rarely worth drinking: sleeping with a monster nearby is the usual way they hurt.

Don't quaff from fountains. A quaff has a 1 in 30 chance of a water demon, which grants a wish only about one time in six at Dlvl 3 and otherwise usually kills a level 1 character.

Engrave-test wands. `E`, then the wand letter, gives a message that identifies some outright (digging, fire, lightning) and narrows the rest. It uses a charge, and it is still the cheapest information in the early game.

### What not to do on levels 1 to 4

- **Don't take the Mines stairs because they were the first stairs you found.** [The next chapter](#mines-sokoban-and-the-order-to-do-them) says when to go.
- **Don't pick up gray stones.** One kind is a loadstone, which is heavy and cannot be dropped. [The nethackrc](#nethackrc) keeps them out of your pack; if you see one anyway, kick it, and if it doesn't move, leave it.
- **Don't melee a floating eye.** The blue `e` paralyzes you for a long time if you hit it while it can see. Throw things or walk around.
- **Don't leave the pet.** A few turns of waiting is cheaper than losing it.
- **Don't kill peacefuls.** It costs five alignment and, half the time, a point of Luck, and that is your next prayer.
- **Don't go below Dlvl 4 weak.** Rothes, soldier ants and dwarves with mattocks live on Dlvl 5 to 8. I would rather reach Dlvl 5 at experience level 5.
- **Don't stay Hungry.** Eat at the message, and keep a ration for the day the level has no corpses.

## Mines, Sokoban and the order to do them

Two side branches decide a lot of games: the Gnomish Mines, which 76% of the games in the data enter, and Sokoban, which 19% enter. Do Sokoban first unless you are a dwarf or a gnome, go in at experience level 6 or better, and treat Minetown as a place to spend gold and test curses, not as a goal. The rest of the chapter says why, and how much the numbers can support.

### What the data shows, and what it can't

<!-- audit
2026-12-25 numbers from data/xlogfile.nh500, cohort of 17,558 games (1,000+ turns, accounts with <= 100 such games), achievements from the achieveX field:
- Entered Mines 13,285 (75.7%); Minetown 6,242 (35.6%; 47.0% of Mines entrants); luckstone 1,197 (6.8%; 19.2% of Minetown reachers); Sokoban 3,288 (18.7%); prize 1,111 (6.3%; 33.8% of Sokoban entrants).
- All 335 ascensions entered the Mines and Minetown; 333 (99.4%) entered Sokoban; 297 (88.7%) took the prize; 296 (88.4%) the luckstone. Of 14,270 games that never entered Sokoban, 2 ascended; of 4,273 that never entered the Mines, 0.
- Median game length: 2,331 turns without Sokoban, 10,978 with it.
- Deaths (death not quit/ascended/escaped) in the Mines (dnum 2): 6,174 of the 13,285 Mines entrants (46.5%); human 43.9%, dwarf 51.7%, gnome 49.0%, elf 51.9%, orc 46.8%. Deaths in Sokoban (dnum 4): 1,059 of 3,288 entrants (32.2%).
-->

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 200" role="img" aria-label="What ascenders did on the way down" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >What ascenders did on the way down</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">share of the 335 ascensions in the data</text><text x="222.0" y="69.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Entered the Mines</text><rect x="230" y="56" width="380.0" height="18" fill="#6b2c2c" rx="2"/><text x="616.0" y="69.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >100.0%</text><text x="222.0" y="93.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Reached Minetown</text><rect x="230" y="80" width="380.0" height="18" fill="#6b2c2c" rx="2"/><text x="616.0" y="93.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >100.0%</text><text x="222.0" y="117.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Entered Sokoban</text><rect x="230" y="104" width="377.7" height="18" fill="#6b2c2c" rx="2"/><text x="613.7" y="117.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >99.4%</text><text x="222.0" y="141.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Took the Sokoban prize</text><rect x="230" y="128" width="336.9" height="18" fill="#6b2c2c" rx="2"/><text x="572.9" y="141.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >88.7%</text><text x="222.0" y="165.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Took the Mines' End luckstone</text><rect x="230" y="152" width="335.8" height="18" fill="#6b2c2c" rx="2"/><text x="571.8" y="165.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >88.4%</text><text x="230.0" y="194.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Compare the funnel: 76%, 36%, 19%, 6% and 7% of all games.</text></svg>
```

*Nearly every ascension went through the Mines and Sokoban and took both prizes. Compare the funnel: 6% and 7% of all games do.*

Almost every ascender did all of it. Of the 335 ascensions, 99% entered Sokoban, 89% took the prize and 88% took the luckstone. Of the 14,270 games that never entered Sokoban, two ascended.

That does not prove the prize makes you win. A game has to survive long enough to reach Sokoban, and the median game that never gets there is 2,300 turns long against 11,000 for one that does. Players who take the prize are also players who play carefully and have the patience for a puzzle. What the figures do say is that this is the usual route of the people who win, and that very few of the games on NAO take it.

They also say the branches cost lives. Of the games that entered the Mines, 46% ended with the hero dead in the Mines. Of those that entered Sokoban, 32% died there. Dwarvish and gnomish heroes did not do better in the Mines (52% and 49% dead there, against 44% for humans), though they also get further into them. What killed them was not the residents but rothes, giant ants and giant bats. The residents killed everyone else: dwarves 9% of human deaths in the Mines, gnome lords 7%, gnomes 6%, and for elves and orcs a dwarf was 13%. The data cannot tell you whether a stronger hero would have survived the same trip; it can tell you that arriving early is the common way to die.

### Whether to enter the Mines

The first stairs you find on Dlvl 2 to 4 may be the Mines branch: a second down staircase on a level, leading to ragged cave levels with no rooms. You can always skip them. Everyone who ascends goes eventually, so the question is when.

<!-- audit
2026-12-25 Mines checked against dungeon.lua, minefill.lua, role.c, makemon.c:
- Branch on Dlvl 2-4 (base 2, range 3); Minetown on Mines level 3 or 4, so Dlvl 5-8; Mines' End Dlvl 10-13; 8 or 9 levels (dungeon.lua).
- Every filler level places 6-8 gnomes, a gnome lord, 2 dwarves, 2 random G, and one more h or G (minefill.lua), plus random generation.
- Peace: always-hostile monsters first, then race: human hatemask gnome|orc; elf hates orc; dwarf loves dwarf|gnome, hates orc; gnome loves dwarf|gnome, hates human; orc hates human|elf|dwarf (role.c); otherwise the monster is peaceful only if its alignment sign matches yours, with chance rn2(16+record) and rn2(2+|align|) both non-zero (makemon.c peace_minded). Dwarves are lawful 4, gnomes alignment 0.
- Dwarf kit (makemon.c m_initweap): cloak 6/7, iron shoes 6/7; one in four is armed: short sword, then mattock (1/2) or axe-or-spear with a roundsharp shield, plus an iron helm and mithril 1/3; else pick-axe 1/3 or dagger 2/3 of the other three quarters. Mattock overall 1/8, pick-axe 1/4, helm 1/4. A monster's weapon attack adds dmgval of the wielded weapon to its dice (uhitm.c mhitm_ad_phys), so a mattock dwarf does d8+d12.
- Gnomes in the Mines: 1/20 carry a candle at level creation (makemon.c m_initweap case S_GNOME). Other weapons: gnome 5/14 armed (darts, crossbow+bolts, bow+arrows, daggers, aklys), gnome lord 5/12 (makemon.c default branch).
-->

Whether the Mines are a fair fight depends on your race and your level.

A dwarvish or gnomish hero finds nearly everything in them peaceful, which makes the first Mines levels a pleasant walk to Minetown. The risk moves to the random monsters, so go at level 3 or 4 with the pet. A lawful human meets mostly peaceful dwarves and all-hostile gnomes. Everyone else, including humans of other alignments, elves and orcs, faces all of it at once.

Every filler level has 6 to 8 gnomes, a gnome lord, two dwarves and a few more gnome-class monsters, all placed before you arrive. A gnome is weak by itself, but about three in ten carry something to throw or shoot: darts, daggers, a crossbow, a bow. The dwarves are the problem. One in eight carries a mattock and hits for d8 plus d12 (up to 20), which is more than a level 1 hero's hit points. One in four carries a pick-axe, and you may hear "crashing rock" before you see them.

At level 6 with AC 6 or better the fight is a good one. At level 2 it isn't, and that is when most people arrive. Dwarves also drop what you most need. Six in seven wear iron shoes (AC 2), one in four an iron helm (AC 2), and the occasional mithril coat. On Mines level 1, a dwarf killed at the stairs is better equipment than anything you have found in the dungeon so far.

How to take a dwarf: it moves at 6 against your 12, so you can throw, step back, and throw again without it ever being adjacent. Fight on the stairs; it won't follow you up. If one with a mattock reaches you at under 20 hit points, go up.

### Minetown

Minetown is Mines level 3 or 4, so Dlvl 5 to 8. The town is peaceful and the watchmen are on your side, unless you steal, dig, break a door or anger a peaceful, and then the watch captain (level 10, two 3d4 weapon hits, and unaffected by Elbereth because he is human) comes for you. In the data 122 heroes died to watch captains. If you hear "Halt, thief!" or "Halt, vandal!", stop what you are doing.

One time in seven the town is Orcish Town instead: no shops, no priest, an unaligned altar, and a pack of hill orcs, Mordor orcs and an orc captain walking the streets. If the first thing you see is orcs and iron bars, go back up.

<!-- audit
2026-12-25 Minetown (minetn-1..7.lua): 1/7 is Orcish Town; every other variant has a temple (altar alignment random) and a candle shop (Izchak), a tool shop and a general store; variant 3 also has a wand shop and variant 4 a book shop. Altar BUC flash works on any altar except when blind (do.c, Companion audit 2026-12-03).
2026-12-25 protection (priest.c priest_talk): suggested = peak XL * rn1(101, 150 + 40*cheapskates) = 150..250 per level; quan = gold/(3*suggested), at least 1; the prompt quotes suggested*quan and twice that. Offer >= 2*suggested*quan and < 3*suggested*quan gives floor(offer/(2*suggested)) iterations; the first sets protection to rn1(3,2) = 2..4, later ones add 1 each (to 9, then 1 in N). So the first donation costs 300..500 per peak experience level for 2..4 AC points, and each further point the same price again. Less than the first quote: "Cheapskate" and the next price rises 40 per level; offering nothing costs alignment.
-->

Three things are worth doing.

**Drop everything on the altar.** Any altar, of any alignment, flashes black for cursed and amber for blessed. Do it once, with everything you carry, before you wear or use another unknown thing.

**Buy protection from the priest if you can afford it.** Chat to the priest and pay the second number in the prompt. The price is set by the highest experience level you have ever reached: between 300 and 500 zorkmids per level for the first donation, which gives 2 to 4 points of permanent AC. Further donations cost the same again for one point each. So the first payment is the one that matters, and it is cheapest early, which pulls against the advice to go at a higher level. At level 6 that is 1,800 to 3,000, more gold than most heroes have found. If you cannot afford the first quote, pay nothing: a gift below it from someone who could pay more makes you a cheapskate and raises the price next time.

**Sell and price-identify.** Shops pay half the base price, so an offer narrows down what an unknown scroll or potion is. Sell what you don't need, because gold is what the priest wants.

What to skip: almost everything on the shelves. The candle shop matters only if you will go for the Candelabrum, which is deep in the game, and the gold is better spent on the priest.

### The luckstone

<!-- audit
2026-12-25 Mines' End (minend-1..3.lua): each variant places one not-cursed luckstone carrying the achievement; minend-1 also has four mimics posing as a luckstone, loadstone, flint and touchstone, plus one real cursed loadstone, among gem piles (minend-1.lua 55-77). A luckstone carried not-cursed adds 3 to Luck (set_moreluck, attrib.c); Luck = u.uluck + u.moreluck (you.h) and prayer fails when that sum is negative (pray.c can_pray).
2026-12-25 Companion error: it says an uncursed luckstone keeps a Sokoban Luck penalty "for good", so prayer stays broken. A penalty of -1 under a carried non-cursed luckstone gives Luck +2, so prayer works; the stone only stops the penalty itself from timing out.
-->

Mines' End has one luckstone in each of its three maps, and it is the usual source of Luck. A non-cursed luckstone in your pack adds 3 to your Luck. That matters in two ways. A prayer for minor trouble, the kind a Luck of 0 never fixes, works three times in five at Luck 3. And a Luck penalty such as Sokoban's no longer makes your prayers fail, because the stone's 3 is added to it. The stone also stops Luck from timing out toward zero, which is good while you are above it and bad if a penalty is stuck below. A blessed stone lets bad Luck time out and still keeps good Luck; carry it blessed if you can.

Take the luckstone if you are strong and the map is cooperative. In one of the three maps the real stone sits among mimics posing as stones and a real cursed loadstone. Search before you step on any stone, at full hit points: a giant mimic found that way can still stick to you. The kick test is not reliable there. Only 7% of the games in the data get it, which is 19% of those that reach Minetown.

### Sokoban

The entrance is the extra up staircase on the level below the Oracle, Dlvl 6 to 10. Sokoban is four levels, each higher than the last, and on each you push boulders into pits or holes to open a route to the stairs up. The levels come premapped, teleportation is off, and the walls can't be dug. Their monsters are chosen as if you were deeper than the entrance: the first floor counts as one level below it, the top as four. A Dlvl 8 entrance has Dlvl 12 monsters on the top floor, and the data shows what that does to a hero who arrives at level 5: leocrottas, soldier ants, owlbears and mumakil are the top killers there.

The first floor has two scrolls of earth near the entrance. Do not read them. It also has four food items, a ring and a wand lying about.

<!-- audit
2026-12-25 Sokoban Luck (trap.c sokoban_guilt: Luck -1 and the Sokoban conduct counter): called when you squeeze onto or past a boulder with the m prefix or by dropping everything (hack.c), step over one as a giant (hack.c), dismount onto one (steed.c), polymorph a boulder (zap.c poly_obj), fracture one by force bolt, striking or digging (zap.c fracture_rock, dig.c) and read a scroll of earth (read.c). Not penalised: pushing a boulder into a corner (you simply lose the level), bare-handed force-fighting a boulder, thrown or fired missiles passing over boulders (only the heavy iron ball stops, zap.c bhit), a boulder filling a pit or hole, and monsters destroying boulders. Luck recovers 1 per 600 turns, or per 300 with the Amulet or an angry god, unless a luckstone holds it (timeout.c).
2026-12-25 top floor (soko1-1.lua, soko1-2.lua): a filled treasure zoo with two giant mimics posing as boulders; prize at a random spot, 75% bag of holding, 25% amulet of reflection, both not cursed, with a cursed scroll of scare monster and a burned Elbereth under it. Floors 2-4 place no monsters, only random generation (soko*.lua). Level difficulty = depth + 2*(entry_lev - dlevel + 1) in a branch that builds up (dungeon.c level_difficulty).
2026-12-25 bag of holding explodes if a bag of holding, bag of tricks or wand of cancellation is put in (pickup.c).
-->

The rules, and what breaking them costs. You can push a boulder only straight, never diagonally, and you cannot squeeze diagonally between boulders. Each break of the following costs 1 Luck, and each one counts against the Sokoban conduct:

- squeezing past a boulder you can't push (including dropping your pack to fit)
- stepping over a boulder as a giant
- breaking one: force bolt, a wand of striking, digging with a pick-axe, polymorphing it
- reading a scroll of earth
- dismounting onto a boulder

Things that look like cheating and cost nothing: throwing daggers and arrows past a boulder at the monster behind it, pushing a boulder into a corner (you lose the level, not Luck), and letting a boulder fill a pit. Pits and holes can't be crossed even by flying or levitating, and the pit is the only place in the level where being stuck is fine: you climb out.

Luck comes back one point per 600 turns unless a luckstone holds it where it is, so a single slip costs you a prayer for up to 600 turns, not the game. The prize is there whether or not you broke a rule.

The top floor is a treasure zoo with the prize in the middle, and two of its boulders are giant mimics (level 9, two 3d6 claws that stick to you). If a boulder is not one the puzzle needs, it may be a mimic: it is slow, but it holds on once it touches you. Wake the zoo from its door, not from inside it.

The prize is a bag of holding three times in four and an amulet of reflection once. You cannot choose; the level chose when it was made. Wear the amulet at once. Use the bag: never put a wand of cancellation, a bag of tricks or another bag of holding in it. The scroll of scare monster under the prize is cursed and crumbles when picked up, so leave it.

### Who gets through

<!-- audit
2026-12-25 per-role Sokoban from the cohort (entrants, prize, died in Sokoban): Caveman 53, 60.4%, 20.8%; Barbarian 297, 41.8%, 29.0%; Samurai 176, 40.9%, 30.1%; Knight 192, 38.0%, 28.1%; Ranger 100, 38.0%, 30.0%; Archeologist 124, 37.1%, 37.9%; Priest 149, 36.9%, 42.3%; Monk 239, 36.4%, 30.1%; Healer 96, 36.5%, 30.2%; Valkyrie 675, 33.2%, 31.3%; Tourist 209, 33.0%, 27.8%; Rogue 216, 27.3%, 26.4%; Wizard 762, 25.9%, 37.8%. Share of each role's committed games that entered Sokoban ranges from 9% (Archeologist) to 32% (Monk).
-->

Among the games that entered Sokoban, about a third took the prize, and the roles barely differ. Barbarians and Samurai took it in 41%, Valkyries 33%. The two outliers are Wizards, who took it in 26% and died there in 38%, and Priests, who died there in 42%. Rogues took it least (27%) without dying there more often than others. Cavemen took it in 60% of 53 entries, too few to lean on. The reading I'd take: the top floor's zoo and its mimics are a melee problem, so a Wizard or Priest should arrive with a ranged attack and a pet, and should expect to leave and come back.

### The Oracle, and the order

The Oracle is the level with the centaur statues, one above Sokoban's entrance. She sells two things: rumors and experience points. A first consultation of each kind gives experience, a tenth of the price: 5 points for the 50 zorkmid minor one and between 55 and 100 for a major one, which costs 500 plus 50 per level. It is not a bargain, and the gold is worth more at the priest. Don't drink from her fountains.

My order, then. Descend the main dungeon to the Oracle, opening supply chests and passing the Mines stairs. If you are a dwarf or a gnome, take the Mines first, at level 3 or 4 with the pet: it is peaceful, Minetown's priest is at his cheapest, and you can afford the trip. Everyone else goes to Sokoban at level 6 or higher, takes the prize, and then goes to Minetown for the temple and to the bottom of the Mines for the luckstone. The Mines are better at level 8 with a bag of holding and a plan than at level 3 with a kitten.

## What actually kills characters early

Most early deaths come from a short list of ordinary monsters, met at the wrong experience level, in the wrong place, with no way out. The useful question for each is not how to beat it but what it is good at, and what that tells you to do instead. Most of the answers are not "fight in a corridor".

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 234" role="img" aria-label="What kills you on Dlvl 1-4" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >What kills you on Dlvl 1-4</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">share of the 5,773 deaths on those levels</text><text x="122.0" y="67.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >giant bat</text><rect x="130" y="56" width="179.6" height="16" fill="#6b2c2c" rx="2"/><text x="315.6" y="67.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >5.6%</text><text x="122.0" y="88.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >dwarf</text><rect x="130" y="77" width="128.6" height="16" fill="#6b2c2c" rx="2"/><text x="264.6" y="88.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >4.0%</text><text x="122.0" y="109.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >small mimic</text><rect x="130" y="98" width="104.8" height="16" fill="#6b2c2c" rx="2"/><text x="240.8" y="109.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.3%</text><text x="122.0" y="130.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >gnome lord</text><rect x="130" y="119" width="99.2" height="16" fill="#6b2c2c" rx="2"/><text x="235.2" y="130.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.1%</text><text x="122.0" y="151.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >rothe</text><rect x="130" y="140" width="99.2" height="16" fill="#6b2c2c" rx="2"/><text x="235.2" y="151.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.1%</text><text x="122.0" y="172.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >gnome</text><rect x="130" y="161" width="88.1" height="16" fill="#6b2c2c" rx="2"/><text x="224.1" y="172.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.8%</text><text x="122.0" y="193.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >hobbit</text><rect x="130" y="182" width="79.8" height="16" fill="#6b2c2c" rx="2"/><text x="215.8" y="193.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.5%</text><text x="122.0" y="214.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >homunculus</text><rect x="130" y="203" width="75.9" height="16" fill="#6b2c2c" rx="2"/><text x="211.9" y="214.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.4%</text></svg>
```

*What killed the heroes that died on Dlvl 1 to 4.*

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 234" role="img" aria-label="What kills you on Dlvl 5-8" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >What kills you on Dlvl 5-8</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">share of the 8,172 deaths on those levels</text><text x="122.0" y="67.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >rothe</text><rect x="130" y="56" width="126.9" height="16" fill="#6b2c2c" rx="2"/><text x="262.9" y="67.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >4.0%</text><text x="122.0" y="88.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >dwarf</text><rect x="130" y="77" width="126.1" height="16" fill="#6b2c2c" rx="2"/><text x="262.1" y="88.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.9%</text><text x="122.0" y="109.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >giant ant</text><rect x="130" y="98" width="90.1" height="16" fill="#6b2c2c" rx="2"/><text x="226.1" y="109.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.8%</text><text x="122.0" y="130.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >soldier ant</text><rect x="130" y="119" width="81.8" height="16" fill="#6b2c2c" rx="2"/><text x="217.8" y="130.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.6%</text><text x="122.0" y="151.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >gnome</text><rect x="130" y="140" width="70.5" height="16" fill="#6b2c2c" rx="2"/><text x="206.5" y="151.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.2%</text><text x="122.0" y="172.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >gnome lord</text><rect x="130" y="161" width="69.3" height="16" fill="#6b2c2c" rx="2"/><text x="205.3" y="172.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.2%</text><text x="122.0" y="193.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >hill orc</text><rect x="130" y="182" width="68.1" height="16" fill="#6b2c2c" rx="2"/><text x="204.1" y="193.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.1%</text><text x="122.0" y="214.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >fire ant</text><rect x="130" y="203" width="64.2" height="16" fill="#6b2c2c" rx="2"/><text x="200.2" y="214.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.0%</text></svg>
```

*What killed the heroes that died on Dlvl 5 to 8.*

The data cannot tell you whether a given death was avoidable. A hero killed by a rothe may have walked into five of them at experience level 2, or had every escape and ignored them. What it can say is where the deaths are. The median hero killed by a giant bat or a small mimic had 23 to 28 maximum hit points. The median hero killed by a soldier ant had 59 and had been playing for 4,800 turns, so that one is a mid-game killer that happens to appear on the early floors.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 278" role="img" aria-label="How fast the early killers move" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >How fast the early killers move</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">movement points per turn; you have 12 unless Fast</text><text x="222.0" y="68.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >giant bat</text><rect x="230" y="56" width="348.3" height="17" fill="#6b2c2c" rx="2"/><text x="584.3" y="68.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >22</text><text x="222.0" y="90.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >giant ant, soldier ant, fire ant</text><rect x="230" y="78" width="285.0" height="17" fill="#6b2c2c" rx="2"/><text x="521.0" y="90.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >18</text><text x="222.0" y="112.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >pony</text><rect x="230" y="100" width="253.3" height="17" fill="#6b2c2c" rx="2"/><text x="489.3" y="112.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >16</text><text x="222.0" y="134.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >homunculus</text><rect x="230" y="122" width="190.0" height="17" fill="#6b2c2c" rx="2"/><text x="426.0" y="134.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >12</text><text x="222.0" y="156.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >rothe, hill orc</text><rect x="230" y="144" width="142.5" height="17" fill="#6b2c2c" rx="2"/><text x="378.5" y="156.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >9</text><text x="222.0" y="178.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >gnome lord</text><rect x="230" y="166" width="126.7" height="17" fill="#6b2c2c" rx="2"/><text x="362.7" y="178.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >8</text><text x="222.0" y="200.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >dwarf, gnome</text><rect x="230" y="188" width="95.0" height="17" fill="#6b2c2c" rx="2"/><text x="331.0" y="200.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >6</text><text x="222.0" y="222.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >small mimic</text><rect x="230" y="210" width="47.5" height="17" fill="#6b2c2c" rx="2"/><text x="283.5" y="222.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3</text><text x="222.0" y="244.2" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >floating eye</text><rect x="230" y="232" width="15.8" height="17" fill="#6b2c2c" rx="2"/><text x="251.8" y="244.2" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >1</text><text x="230.0" y="272.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">A speed-18 monster gets three moves for every two of yours. Speed 6 gets one.</text></svg>
```

*Speed in movement points per turn. You have 12 unless you are Fast.*

Speed is the number to learn first. A monster of speed 18 acts three times for your two and you cannot outrun it. One of speed 9 acts three times for your four, so you can leave it behind. One of speed 6 or less will never catch you at all.

### Stairs beat nearly everything

<!-- audit
2026-12-25 follow rule (dog.c keepdogs): only pets, following shopkeepers, the Wizard, and adjacent non-fleeing monsters with M2_STALK follow. Checked in monsters.h: giant bat, dwarf, rothe, ants, gnomes, gnome lord, hill orc, hobbit, small mimic, pony, jackal and giant spider do not have M2_STALK. Homunculus has it, as do imps and zombies. Companion (Rule 6, chapter on fighting): "fight in a corridor" is generic; the stairs rule is not in it.
-->

Stand on the stairs. If a fight goes wrong, go up or down. Monsters follow you only if they are adjacent when you leave and are the kind that follow, and almost none of the early killers are. Giant bats, dwarves, rothes, every ant, gnomes, hill orcs, small mimics and ponies stay behind. Homunculi, imps and zombies do follow. When you come back, they will be somewhere else, and you will have hit points.

This costs a turn or two of walking, and it is the best defence available to a hero with nothing in the pack. It is the reason to fight at the top of the Mines stairs, to open Dlvl 3 and 4 from the stairs you arrived on, and to prefer the up stairs when you can't decide. A fight you can leave at any moment is a fight where only a single bad turn hurts.

The second tool is Elbereth, covered in [the opening chapter](#the-opening-turns). It works on every killer in this chapter, but it costs a turn to engrave while the monster hits you, so it is a second line after the stairs. Fighting from the square wipes it.

### Giant bats

<!-- audit
2026-12-25 monsters.h giant bat: lvl 2, speed 22, bite 1d6, M2_WANDER. m_move: bats move erratically: roughly one move in three is random (monmove.c). Companion says bats do 1d4; that is the plain bat. Giant bat deaths in the cohort: 324 on Dlvl 1-4, 160 on Dlvl 5-8; median max HP at death 28; Archeologists 2.1x over-represented, Rogues 1.4x, Healers 1.3x against their share of deaths (data, cohort deaths on Dlvl 1-8: 484 giant bat kills, 382 in the main dungeon).
-->

The top killer on Dlvl 1 to 4. A giant bat is level 2, bites for d6, and has speed 22, so it bites close to twice per turn. That is about four hit points a turn against an unarmored hero, and a character with 12 maximum hit points has three turns. But a bat flutters: roughly a third of its moves are random, so it hits you less often than the speed suggests and it is hard to pin down.

You can't outrun it and you can't corner it, so the only plans are to kill it or stop it from biting. The kill is not hard: it has about nine hit points, and any real weapon does it in two hits. What kills heroes is arriving with no weapon wielded, or fighting it at 6 hit points because it is "only a bat". Wield your weapon, let the pet engage it, and do not chase it when it flutters away. If you are at less than a third of your hit points, go up the stairs: it will not follow, or engrave Elbereth if you aren't on them.

Archeologists die to it twice as often as their share of deaths would predict, and Rogues and Healers more often than average. They start with the fewest hit points.

### Dwarves

<!-- audit
2026-12-25 dwarf: lvl 2, speed 6, weapon d8 (monsters.h); weapon damage adds dmgval, so a mattock d12 makes d8+d12 (max 20). Companion (Common Combat Deaths) says a mattock "does up to 12 damage"; its own table gives d8+d12. The kit: makemon.c m_initweap. Of 554 dwarf deaths on Dlvl 1-8, 471 were in the Mines; Tourists 1.65x, Rogues 1.5x, Priests 1.4x, Valkyries 0.4x.
-->

A dwarf is slow and fragile and carries the hardest hit in the early game. One in eight has a mattock, which hits for d8 plus d12 and can do 20 in one blow. One in four has a pick-axe, which hits for d8 plus d6. The rest have an axe, a dagger or nothing. You find out which only when it swings.

The answer is distance. A dwarf moves at 6, half of your speed, so you can step back, throw a dagger or fire an arrow, and step back again, and it never reaches you. If you cannot do that, fight it from the stairs. If you are already adjacent to one with a two-handed weapon and under 20 hit points, don't trade blows: go up. Dwarves are 9% of human deaths in the Mines and 13% for elves and orcs, who find them hostile.

Then kill the next one, because a dwarf is the best loot in the early game: the iron helm, the iron shoes, the pick-axe that lets you dig down past the rest of the Mines, possibly a mithril coat. Heroes who die to dwarves are mostly heroes who went into the Mines to get this and were not ready to pay for it.

### Rothes

<!-- audit
2026-12-25 rothe: lvl 2, speed 9, claw 1d3, bite 1d3, bite 1d8 (monsters.h), generated in small groups. m_initgrp (makemon.c): group size rnd(n), divided by 4 below XL3 and by 2 below XL5, minimum 1. Rothe deaths: 324 on Dlvl 5-8 (top killer there), 179 on 1-4; 310 of 503 in the main dungeon; median max HP at death 39; Cavemen 1.6x, Priests 1.5x, Archeologists 1.5x, Barbarians 0.6x.
-->

The top killer on Dlvl 5 to 8. A rothe has three attacks (d3, d3 and d8), averaging 8 hit points a round, and it comes in groups. At speed 9 it acts three times for your four, so three rothes together do about 20 hit points a turn. This is why they kill heroes who have survived everything else: a hero at level 5 with 40 hit points feels safe and is dead in two turns.

The group size is cut at low levels, which is why you rarely meet a pack at level 1 and why the same level 1 hero who gets lucky down the stairs meets a bigger group at level 5. Rothes are slower than you, so you can walk away from a pack and keep walking. Fighting one at a time in a corridor is the correct use of a corridor: the first rothe plugs it and the other two wait. In the open, go up the stairs or leave.

### Gnomes and gnome lords

<!-- audit
2026-12-25 gnome: lvl 1, speed 6, weapon d6; gnome lord lvl 3, speed 8, weapon d8 (monsters.h; checked speed and dice only). Weapon table (makemon.c m_initweap, S_GNOME): gnome 5/14 armed, gnome lord 5/12. Deaths: gnome lord 331 of 356 on Dlvl 1-8 in the Mines; gnome 339 deaths. Roles over-represented: gnome lord Rogue 1.8x, Priest 1.8x, Tourist 1.6x; gnome Samurai 1.6x, Healer 1.5x.
-->

Gnome lords kill more heroes than gnomes do, though a gnome lord is only a gnome with two more points of speed, a bigger die and a higher level. The reason is the kit: about two lords in five hold a crossbow, a bow, daggers or darts, and they fire it from range while you are walking toward them. Walk toward a line of gnomes in the open Mines and you take volleys without hitting back.

Fight them from a corridor mouth, where only one or two can fire, and use the narrow places the Mines levels have. Do not chase a gnome that retreats: it is drawing you into the others. Their weapons are worth taking: daggers are the best early thrown weapon, and a gnome with a candle carries one in about one case in twenty.

### Small mimics

<!-- audit
2026-12-25 small mimic: lvl 7, speed 3, one claw 3d4, no AD_STCK (monsters.h; only large and giant mimics stick). Shops: mkshobj_at (shknam.c) makes a mimic on a stocked square with probability depth/100 or so; recorded in the chapter notes, not re-derived here. Deaths: 189 on Dlvl 1-4 (222 of 243 in the main dungeon); median max HP 23; Archeologists 2.2x, Knights 1.6x. Companion mimic note: "small mimics are brown"; colours not checked; its tell for a `]` glyph is from 3.4.3 (strange-object glyph) and was not verified in 5.0.
-->

Level 7 on Dlvl 3 or 4, with a 3d4 claw. It is the only common early monster that out-levels you by five. Almost all of them are in shops, posing as an item, and you meet one by walking into it.

Its speed is 3. It acts once for every four of your turns, so it deals about two hit points per turn of the fight, and unlike its larger cousins it never sticks to you. If you walk into one, step away and you are free; nothing else will follow you out of the shop. The deaths come from standing and trading with it at under 25 hit points, because its claw does 7 on average and it has about 30 hit points. If you want the experience, which is large for the level, throw things at it from two squares away, or fight it at full health and walk away at under 15.

Searching as you walk the aisles of a shop shows a mimic before you touch it.

### Ants

<!-- audit
2026-12-25 giant ant: lvl 2, speed 18, bite 1d4. soldier ant: lvl 3, speed 18, bite 2d4 + sting 3d4 poison (AD_DRST). fire ant: lvl 3, speed 18, bite 2d4 + fire bite 2d4, small group. Poison (mhitu.c AD_DRST): only 1 in 8 sting hits poisons; mhitu poisoned(): in 5.0 the "instakill" case is 1/30 and is a heavy damage roll (max HP loss, fatal only if HP is at or below it), 5/30 lose a point of an attribute, the rest extra damage; poison resistance negates it. Deaths: giant ant 230 on Dlvl 5-8 and 135 on 1-4; soldier ant 209 on 5-8; fire ant 164 on 5-8. Soldier ant median max HP 59, median 4,800 turns; Samurai 2.4x over-represented, Monks 1.7x. 87 of 231 soldier-ant deaths were in the main dungeon, 102 in the Mines, 42 in Sokoban.
-->

An ant has speed 18. You get two actions for its three, so it always gets more attacks than you, and you cannot get away. That is all a giant ant is: it bites for d4, and a hero at level 3 beats it. A soldier ant is the same speed with two attacks, a 2d4 bite and a 3d4 sting, and about 19 hit points a turn if both hit. A fire ant bites for 2d4 and 2d4 fire, and the fire burns your scrolls and potions.

Against a soldier ant you will lose a straight fight until you have around 50 hit points and AC 4 or better. Median heroes killed by one had 59. What works is not being there: stairs, if you are on them, and Elbereth, if you are not. Engraving takes one action, and the ant gets one and a half attack rounds while you do it, so do it at about 25 hit points, not at 10. Once it is engraved, fight from the square only if you can accept that attacking from it wipes the engraving; stand on it and rest, throw nothing, and let the ants wander off.

The poison is less dreadful than the old games made it. Poison resistance saves you a few hit points and a point of Strength now and then; the sting is the damage, not the poison. Giant spiders, level 5 with speed 15 and a 2d4 poisonous bite, are the same problem deeper down and a worse one: treat them like soldier ants.

### Orcs, ponies, and the rest

<!-- audit
2026-12-25 hill orc: lvl 2, speed 9, weapon d6, large groups (G_LGROUP). pony: lvl 3, speed 16, kick 1d6, bite 1d2. homunculus: lvl 2, speed 12, bite 1d3 sleep (AD_SLEE; sleep resistance negates; otherwise 1 in 5 hits, rnd(10) turns; mhitu.c), chaotic, M2_STALK. Thrown food tames a domestic animal (mondata.h befriend_with_obj): any food for dogs and cats; for ponies and horses only vegetarian food (apple, carrot). Companion: homunculus sleep "puts you to sleep for several turns" is right; the Companion's elf-at-XL4 sleep resistance was not rechecked. Deaths: hill orc 174 on Dlvl 5-8; pony 151 on 5-8; homunculus 137 on 1-4; kitten 130 and little dog 121 on Dlvl 1-4 (378 across the cohort, some of them named pets).
-->

**Hill orcs** come in large groups, each hitting for d6 at speed 9. Fighting in a corridor is the right answer for orcs, because the group is the problem: one at a time they are easy, three at once are not. An orcish hero usually finds them peaceful, which is a real advantage on these floors.

**Ponies** have speed 16, a d6 kick and a d2 bite, and a hostile one is hard to get away from. A pony is a domestic animal, so a thrown apple or carrot tames it. A Knight starts with both.

**Homunculi** bite for 1d3 and put you to sleep for up to ten turns unless you are sleep resistant. Alone, one is trivial. With anything else in sight, sleeping is how you die, so kill it first or leave. It follows you on the stairs, which makes it one of the few early monsters that does.

**Kittens and little dogs** are among the top killers on Dlvl 1 to 4, and the data can't say how many were once your pets. A kitten has speed 18 and bites for d6, so a hostile one is as dangerous as a giant ant. A pet that has gone wild can be won back by throwing it food; a tripe ration or a fresh corpse will do. One that has gone hostile from neglect is worth the trouble.

### What to do

Which of these are you fighting? If you can't tell, assume it is the one that kills you.

The routine is short. Fight on the stairs when you can, and take the other stairs when you can't. Throw things at anything slow. At under a third of your hit points, leave, rather than rest and hope. Learn the speeds in the figure: a monster of speed 18 or more can't be outrun and must be stopped by stairs or Elbereth; one of speed 9 or less can be outrun. Look at what you are about to fight on arrival, before you step off the stairs.

# Part Three: Building a Character

## Armor, AC and enchanting

<!-- audit
2026-12-25 (checked against NetHack-5.0 source):
- Enchant armor (read.c, seffect_enchant_armor): the piece evaporates when its enchantment s > 3 (> 5 for elven armor and a Wizard's cornuthaum) and rn2(s) != 0, so survival at +4 is 1/4, at +5 1/5. At +3 or below the scroll never destroys anything; the limit is a limit on reading, not on owning. This matches the Companion's thresholds ("above +3, above +5 for special armor"), but the Companion does not say that survival is 1/s, nor that a read AT +3 is safe.
- Amount gained (read.c): base (4 - spe)/2, +1 for elven/cornuthaum-Wizard, +1 if the armor is not magical (oc_magic), +1 if the scroll is blessed; result rnd(s). If s <= 0 the gain is 1 with chance 1/spe (only when spe > 0), else 0. Cursed scroll negates it.
- The "suddenly vibrates unexpectedly" warning prints only if the NEW enchantment exceeds the limit, always for special armor but with chance 1/7 for ordinary armor (read.c, end of seffect_enchant_armor). Silence is not safety.
- Dragon scales -> dragon scale mail merge requires s >= 0 after the roll (read.c): an uncursed or blessed scroll merges; blessed adds +1 and blesses the result; a cursed scroll does not. The merge check comes after the evaporation check; scales at +0 are not at risk.
- some_armor (do_wear.c): the scroll picks the cloak if you wear one, else the suit, else the shirt; then each of helmet, gloves, boots, shield in turn replaces that choice with chance 1/4 (always, if nothing was chosen yet). It is not a uniform pick.
- A non-cursed scroll also uncurses the piece it hits (read.c).
- Confused read: erodeproofs (non-cursed scroll) and repairs existing erosion; cursed removes proofing (read.c). Companion confirmed.
- Monster to-hit (mhitu.c, mattacku): tmp = AC_VALUE(u.uac) + 10 + monster level, hits if tmp > rnd(20 + attack index); AC_VALUE of a negative AC is -rnd(-AC). Damage (mhitu.c, hitmu): if u.uac < 0, damage -= rnd(-u.uac), minimum 1. Rays (zap.c, zap_hit): with chance 1 in 20 the roll is rnd(10) < ac; otherwise hit if 3 - rn2(20) < AC_VALUE(ac). AC is capped at +/-99 in 5.0 (do_wear.c, find_ac; it was +127/-128 earlier).
- Erosion reduces armor value by at most the item's base AC, never below it (hack.h ARM_BONUS); enchantment still counts.
- Dragon scale mail: AC 9, weight 40, material dragon hide (objects.h). Scales AC 3, weight 40. Plate mail AC 7, weight 450, iron. Dragon hide is below iron in the material list, so is_metallic is false and the casting penalty does not apply (objclass.h, spell.c:2191). Companion audit "DSM +3 vs mail +9" confirmed.
- Spellcasting (spell.c percent_success): metallic suit adds the role's armor penalty (halved under a robe; a robe over a non-metal suit SUBTRACTS the full penalty); any shield adds the role's shield penalty and one heavier than a small shield (weight > 30) quarters the final chance (halves for the role's special spell); metallic helmet +4, metallic gloves +6, metallic boots +2; Knights are exempt for clerical spells. Wizard: base 1, shield 3, armor 10 (role.c). Helm of brilliance is glass, not iron, so it is exempt. Companion audits (2026-05-18, 2026-07-30, 2026-12-05) agree.
- Monk: any body armor, dragon scale mail included, takes the role's armor penalty (20) off martial-arts to-hit (uhitm.c:397). Companion audit confirmed. 5.0 has no Monk AC bonus in find_ac; the unarmored bonus is to hit.
- Floor armor generation (mkobj.c:1085-1097): fumble boots, levitation boots, gauntlets of fumbling and helm of opposite alignment are cursed 9 times in 10; every other piece is cursed with -rne(3) enchantment 9/10 * 1/11 of the time, plus a further 5% from blessorcurse. Overall about 12% of ordinary armor is cursed.
- Rust trap (trap.c, trapeffect_rust_trap): five outcomes: head, left arm (shield, else two-hander, then gloves), right arm (weapon, then gloves), and two outcomes that hit the cloak, or the suit if there is no cloak, or the shirt. Iron rusts; iron and copper also corrode (objclass.h).
- Grease (trap.c, erode_obj, grease_protect): protects against rust and corrosion from water, rust monsters and acid; it does NOT protect against burning (erode_obj clears the grease check for fire), and each protection use has a 50% chance to wear the grease off. Blessed items also resist erosion 1 time in 4 at Luck 0 (rnl(4) == 0). Companion's "grease does not stop theft" confirmed in steal.c.
- Theft (steal.c, steal): worn armor and accessories count 5 each in the draw, other items 1. A nymph asked for body armor under a cloak takes the cloak; shirt under suit takes the suit. Curses do not stop a nymph; they only stop monkeys.
- Priest protection (priest.c:631-700): each chat draws a suggested donation of peak-XL times 150-250 (+40 per earlier cheapskate refusal); an offer of at least twice, less than three times, the suggested amount gives protection: the first purchase 2-4 AC, later ones +1 each while below 9 (above that, with chance 1/current value). Most older guides say 400 x XL; in 5.0 the prompt names the amount.
- MC: Companion audit (uhitm.c:87 and armor-table facts) taken as written: MC1 30%, MC2 60%, MC3 90%.
- Dragon scale drop rate (mon.c:597): one in three for a fresh kill, one in twenty for a revived dragon.
- Not verified and left out: whether crystal plate mail cracks from impacts in practice; exact fire-burn order of worn pieces.
-->

Armor decides how often monsters hit you, and below about -10 it decides mostly how hard they hit. Most of this chapter is arithmetic you can do at the keyboard, and a few rules that cost people their best item: when to stop reading enchant armor, why dragon scale mail beats everything else you can find, and which armor to leave on the floor.

### Read the scroll at +3, and then stop

The famous safe limit is +3. Here is what it means exactly. When you read a scroll of enchant armor, the game looks at the piece it picked. If that piece is already above +3, it evaporates unless a die roll of one in its enchantment level comes up. At +4 you keep the armor one time in four. At +5, one in five. At +3 or below nothing can go wrong. So the limit is on when you read, not on what you may own: a +3 piece can take one more scroll safely, and ends up at +4 or +5.

Elven armor, and a Wizard's cornuthaum, have a limit of +5 in place of +3. Those pieces, and only those, also warn you: after a scroll takes them above the limit, they "vibrate unexpectedly." Ordinary armor gives the warning one time in seven, so seeing nothing does not mean you are safe. Count the plusses yourself, because you will not get a reliable alarm.

How much a scroll adds depends on the armor.

| Armor now | Uncursed scroll | Blessed scroll |
|---|---|---|
| Plain armor at -1 or +0 | 1 to 3 | 1 to 4 |
| Plain armor at +1 or +2 | 1 to 2 | 1 to 3 |
| Plain armor at +3 | 1 | 1 to 2 |
| Magical armor at +0 | 1 to 2 | 1 to 3 |
| Magical armor at +1 or +2 | 1 | 1 to 2 |
| Magical armor at +3 | 1 in 3 chance of +1, else nothing | 1 |

"Magical" means anything with a power: a cloak of magic resistance, a shield of reflection, speed boots and dragon scale mail. They take less from each scroll. Elven armor gets one more point. The practical result: put your scrolls into plain, non-magical pieces first, and read blessed scrolls on magical ones. A cloak of magic resistance that is already +3 will eat two uncursed scrolls on average for each point.

Three more rules about the scroll.

**It picks the piece for you.** If you wear a cloak, the scroll goes to the cloak. With no cloak, it goes to the suit, and with no suit, to the shirt. Each of your helmet, gloves, boots and shield then has a one in four chance, in turn, of taking over. So to enchant your dragon scale mail you take off the cloak, and everything else you don't want hit, before you read. People forget this and waste a scroll on a +0 pair of low boots.

**An uncursed scroll also uncurses the piece it enchants.** A cursed -2 helmet becomes a plain -1 helmet that you can take off. If you wear a lot of unknown armor, this is the cheapest remove curse you will find.

**Read it confused to proof iron.** An uncursed scroll read while confused makes the piece rustproof, burnproof or corrosion-proof as appropriate and repairs old damage; it adds no enchantment, and so risks nothing. Use one on the iron suit or helmet you plan to wear all game. A cursed scroll read confused strips the protection.

Don't read one while wearing nothing: with no armor on, the scroll is wasted.

### What AC does and doesn't do

AC works against two separate rolls, and the second one is the surprise.

The first roll is whether a monster hits you. A monster hits if ten plus its level plus your AC beats a d20. When your AC is zero or positive, that number is exact. When it is negative, the game takes a random number from 1 up to your AC, in the other direction. So at AC -20 your AC for the purpose of that roll is anything from -1 to -20, evenly, and averages about -10.

The second roll is damage. Every hit that does damage is reduced by a random number from 1 up to your negative AC, and does at least 1. At AC -20, each hit loses 10 points on average.

Here is what those rules give, for the percentage of a monster's attacks that hit:

| Your AC | Level 3 | Level 8 | Level 13 | Level 20 |
|---|---|---|---|---|
| 10 | 100 | 100 | 100 | 100 |
| 0 | 60 | 85 | 100 | 100 |
| -10 | 32 | 57 | 82 | 99 |
| -20 | 16 | 34 | 57 | 84 |
| -30 | 11 | 23 | 38 | 62 |

Read across the bottom of the table. Against a level 20 monster, AC -20 still lets 84 attacks in 100 land, and AC -30 still lets 62 through. Medusa is level 20, and so are many things in Gehennom. You do not become untouchable. What a low AC gives you is two things: a big drop in hits from the many low-level monsters, and, against everything, a large cut in damage per hit. The cut is bigger than the table suggests, because damage reduction is applied on every hit that does land. At AC -20 a soldier ant's 2d4 bite does 1 damage almost every time, and a minotaur's 3d10 claw drops from about 16 to about 6.

Rays work a little differently. A wand, a spell or a breath weapon has to beat your AC on a d20 roll, with the same randomising for a negative AC. The result is that AC -20 lets a ray hit you about 30 times in 100, and AC -10 about 52. Those are still large chances to take a death ray. Armor does not replace reflection or magic resistance, whatever its number says.

There is a cap, at plus or minus 99, that you will never see.

One more fact about armor and damage: erosion lowers a piece's value by up to its base AC, never below it, and the enchantment still counts. A +3 plate mail that is "very rusty" (two levels) loses two of its seven points and keeps its +3. Rust hurts, but it does not undo your enchantments.

### Dragon scale mail beats the alternatives

Dragon scale mail gives 9 points of AC, more than plate mail's 7, at a weight of 40 against plate mail's 450. It is not metal, so wearing it does not hurt your spellcasting, which plate and mithril do. It never rusts. And it carries one defense: gray gives magic resistance, silver gives reflection, orange gives sleep resistance and free action, blue gives shock resistance and speed, black gives disintegration and drain resistance, green gives poison and sickness resistance, yellow gives acid and stoning resistance, white gives cold resistance and slow digestion, red gives fire resistance. Nothing else you can wear packs that much into one slot.

Scales, the thing dragons leave behind, have the same defense and only 3 points of AC, at the same weight. Wear the scales, then read a non-cursed scroll of enchant armor on them (with the cloak off): they merge into dragon scale mail at the same enchantment as before. A blessed scroll adds a point and blesses the result. A cursed scroll does nothing of the kind. A dragon drops scales one time in three when you kill it, and one in twenty if it was revived, so don't count on them: most dragon scale mail in the dungeon comes from a wish.

Which color? The two worth a wish or a dragon fight are gray and silver, and the choice is about which slot you want free.

- **Gray** gives magic resistance in the suit slot. That frees your cloak slot for a cloak of protection, whose magic cancellation is the best in the game (see below).
- **Silver** gives reflection in the suit slot. That frees your shield slot, and leaves the cloak slot to a cloak of magic resistance.

If you already have reflection from Sokoban's amulet or a shield, take gray. If you have a cloak of magic resistance and nothing to reflect with, take silver. For the other colors, a ring or an intrinsic can do the same job for less: fire, cold, shock, poison and sleep resistance all come off corpses, and free action and speed have other sources. Don't spend a dragon on orange or blue when a ring of free action is lying in a shop.

Two cautions. A Monk who wears any body armor, dragon scale mail included, loses 20 to hit with martial arts. The armor is not worth that to a Monk until very late, when AC matters more than accuracy. And dragon scale mail is magical, so it follows the lower row of the enchantment table: it needs more scrolls per point, and past +3 it evaporates like anything else.

### The other pieces, in the order I'd wear them

Take stock of the AC each slot offers at +0:

- **Body.** Dragon scale mail 9. Plate mail 7. Dwarvish mithril 6, elven mithril 5, and splint and banded mail 6. Chain mail 5, scale mail 4. Below that is ring mail and leather at 1 to 3.
- **Cloak.** 0 to 3. Cloak of protection 3, with 3 magic cancellation. Oilskin cloak 1 with 2. Robe 2 with 2. Cloak of magic resistance, displacement, invisibility, alchemy smock and the elven cloak 1 each.
- **Shield.** Shield of reflection 2. Large shield and the dwarvish roundshield 2. The rest 1. A shield rules out two-handed weapons.
- **Helmet.** Dwarvish iron helm 2. The rest 1. Helm of telepathy, caution and brilliance 1 and a power.
- **Gloves.** 1. Gauntlets of power set your Strength to 25; gauntlets of dexterity add their enchantment to Dexterity.
- **Boots.** Iron shoes and high boots 2. The rest 1, with powers on speed, water walking, jumping and elven boots.
- **Shirt.** 0 at +0, and not worth the trouble until you have enchantment to spare.

Total these for about the best you are likely to find and you get 19: dragon scale mail 9, cloak of protection 3, dwarvish helm 2, gloves 1, high boots 2, shield of reflection 2. That leaves you at AC -9. To reach -20 you need eleven more points, from enchantment, a ring of protection or a temple priest. The base values alone will not take you there.

The sensible order, if you are choosing what to enchant: the pieces you will keep until the end, which means the suit, the cloak, the helmet, the boots, the gloves and the shield you will wear all game. Don't spend a scroll on a +0 helmet you intend to replace.

Wear what you find, with two exceptions. **About one piece of floor armor in eight is cursed**, and the curse usually comes with a -1 to -3. That is a small price when your AC is 6 or worse, so put on ordinary body armor, helmets, shields and cloaks without testing them. But test boots, gloves and conical hats first: fumble boots, levitation boots, gauntlets of fumbling and the helm of opposite alignment are cursed nine times out of ten, and each is a disaster. Levitation boots you can't take off leave you floating, unable to go down stairs, with no way to pick up anything. An altar, or your pet's refusal to step on them, tells you what you need to know. If you have neither, leave unidentified boots and gloves behind until you do.

### Body armor and spellcasters

Metal body armor has a fixed price that depends on your role. For a Wizard it adds 10 to the penalty, and in a formula where the penalty comes off the top, it is like losing half your spell power and then ten points more. Here is a concrete case. A Wizard whose spell has a base chance of 70 percent casts it 88 percent of the time in cloth, and 31 percent of the time in plate mail. In dragon scale mail the Wizard is back to 88.

So the costs, for a caster:

- **A metal suit** pays the role's full armor penalty, halved if you wear a robe over it. Plate mail, mithril and chain mail all count. Mithril counts: it is metal in the game's eyes.
- **A robe over no metal at all** actually lowers the penalty, by the role's full armor amount. A Wizard who wears a robe and no metal armor casts better than one who wears nothing.
- **A metal helmet** costs 4, **metal gloves** 6, and **metal boots** 2. Leather, cloth and glass cost nothing. A helm of brilliance is glass, and it gives you Intelligence and Wisdom. Leather gloves, elven boots and an elven leather helm cost nothing.
- **Any shield** costs a flat amount (3 for a Wizard), and a shield heavier than a small shield cuts your chance to a quarter. A small shield and the two light resistance shields avoid the quartering and pay the flat cost.

The opinion: a Wizard should not wear metal body armor, ever. Wear dragon scale mail or crystal plate mail (glass), or nothing, and put the AC into cloak, robe, boots and enchantment. A Knight casting clerical spells pays no metal penalty at all.

### Magic cancellation matters more than it looks

Your worn armor gives you a magic cancellation number from 0 to 3, the highest among the pieces you wear. Whenever a monster's attack tries to do something more than damage (drain a level, poison you, paralyze, put you to sleep, slow you, turn you into a werewolf, give you a disease, slime you, teleport you) that number is the chance it fails: 0, 30, 60 or 90 percent. It does not stop gazes, breath, a cockatrice's touch or a mind flayer's tentacles.

The cloak of protection gives 3 by itself. Most other cloaks give 1; the oilskin cloak and robe give 2. An amulet of guarding adds 2. So the plan for the late game is a cloak of protection at 90%: the effects that kill you quietly stop happening nine times in ten. It is a separate defense from magic resistance, and you want both.

### Protection from a temple priest

If you find a temple with a peaceful priest, and you have gold, chat to him. In 5.0 the priest asks for a donation, and the prompt tells you the amount. He draws a figure of your highest experience level times a number from 150 to 250, and offers you two figures: the suggestion, and twice the suggestion. Offer twice the suggestion, or more but less than three times, and you get protection. The first purchase is worth two to four points, and each later one a point (while you are below 9). If you offer too little and still have gold, he calls you a cheapskate and raises the next figure by 40 per level.

At experience level 8 that means about 3,200 gold for the first purchase, which is why this works best in Minetown at XL 5 or 6. The old rule of 400 times your level is a good rule of thumb for the average draw. The first purchase is the best price in the game: two to four AC for the gold you probably spent on nothing.

### Rust, fire and theft

Know what each of these can reach.

**Rust** attacks iron only: plate mail, chain mail, helmets and iron shoes. Iron also corrodes. Mithril, dragon hide, leather, cloth and glass pieces are safe from both. Water rusts your iron: a fountain dip, a pool you crawl out of, and a rust trap, which hits your head, a shield or gloves, your weapon, or with three chances in five your cloak first, then your suit if you wear no cloak. So a cloak over an iron suit absorbs most trap hits, and the cloak doesn't rust.

**Fire** burns cloth, leather and wood: your cloak, robe, shirt, leather gloves and boots. Grease won't stop it.

**Grease** works against rust and corrosion, from water, rust monsters and acid, and it doesn't last: each time it blocks something there is a coin-flip chance it wears off. It is worth putting on iron armor before a swim, and not worth much more.

**Proofing** is better. Blessed armor resists erosion one time in four by itself, and a confused read of enchant armor (above) makes the damage permanent-proof. Do that to your iron suit once and forget it.

**Nymphs and theft.** A nymph picks what to steal at random, but your worn armor and accessories count five times as much as anything in your pack. If you wear body armor under a cloak she takes the cloak, and she takes a shirt only after the suit. A curse on the item does not protect it; a curse stops only animals like monkeys. So the cloak is the piece that gets lost most: if it is your cloak of magic resistance, you lose your magic resistance at the worst moment. Kill nymphs from a distance, with a thrown or fired weapon or a wand. Never melee one while wearing something you can't spare: she teleports away with the item.

### What AC to have, and when

Humans who ascend take a long time to get to low AC. The figures in this paragraph come from the NAO calibration records of 89 ascended games, sampled from recordings (so they are sparse, and mix every role: read them as a shape, not a measurement). At game turns 5,000 to 10,000, human ascenders are on about Dlvl 6, experience level 7, at AC 1. At 10,000 to 15,000: Dlvl 6, level 9, AC 1. At 15,000 to 20,000: Dlvl 7, level 10, AC -1. Only between 20,000 and 25,000 turns does the typical AC fall, to about -8, and the AC of those ascenders goes to -20 or lower after that. In the data used for this book, the median ascension takes 56,967 turns. They spend the first 20,000 to 25,000 turns of their game on Dlvl 1 to 8: the Mines, Minetown, Sokoban and the Oracle. They build the kit first and go deep afterward.

That is the pattern to copy. My targets, and the reasons from the tables above:

- **Dlvl 1 to 4:** whatever you have. A helmet, boots and the armor you find; AC 6 or better.
- **Sokoban and the Mines:** AC 4 or better by Minetown, with a body armor and a shield or helmet. Buy protection if you have the gold.
- **Dlvl 10 to 12, the Quest portal level, the big room:** AC 0 to -3. Monsters of level 3 to 8, the ordinary run of this depth, hit 60 to 85 times in 100 at AC 0, and 32 to 57 at -10.
- **Medusa, around Dlvl 21 to 24:** AC -10, and reflection or a blindfold.
- **The Castle and the Valley:** AC -15, the cloak of protection on, and magic resistance. The Castle's soldiers are level 6 and up, its dragons level 15.
- **Gehennom:** AC -20 and the rest of the chapter's kit. Below -25 you are paying a scroll for a point of damage reduction.

The point of all of it is that AC is bought with time spent on the early levels, in scrolls and gold you pick up, and no cleverness gets it faster. Going down early with AC 0 doesn't save time. It moves the fight to a place where each hit does twice the damage.

## Resistances and what needs what

<!-- audit
2026-12-25 (checked against NetHack-5.0 source):
- Magic resistance (Antimagic) stops: magic missile and striking/force bolt (zap.c:2715, 2793, 4411), the death ray (zap.c:4497), the monster spells touch of death, destroy armor, stun, psi bolt/open wounds at half damage, confuse and weaken (mcastu.c:284-773), polymorph traps (trap.c:2486, 2846), and, both a benefit and a cost, ordinary teleport traps and involuntary level teleporters (teleport.c:1502, 1550). It does not stop Medusa's gaze, breath weapons, or an ordinary rotted-corpse poisoning. Companion table: "magic traps do not check it" kept as written (not re-checked).
- No role starts with magic resistance except the Wizard, who starts WEARING a cloak of magic resistance (u_init.c:169). Companion audit 2026-07-30 (no role grants it intrinsically) confirmed.
- Medusa's gaze (mhitu.c, gazemu): blocked by being blind, by stoning resistance, or by being unaware; REFLECTION reflects it and kills her unless she cannot see you (invisible, without her seeing invisible) or she reflects. Medusa's level has no hard floor, so you can dig down from the arrival island and land on the Castle's west bank (medusa-1.lua flags; castle.lua teleport_region, dir=down). Medusa: level 20, bite poisonous, flies and swims (monsters.h:2836).
- 5.0 change: reflection and free action both stop the floating eye's passive paralysis; being unable to see it does too (uhitm.c:6015-6045). Free action also stops gelatinous cube and ghoul paralysis (uhitm.c:3448, 6054).
- Poison (attrib.c, poisoned()): with no resistance, a poisoned hit is an instadeath only 1 time in 30 (1 in 30 for thrown arrows too) and only if your HP is no more than 6+4d6 (10 to 34); otherwise you lose max HP, Con and one more attribute. The Companion's "instakill" framing overstates it for a healthy character. Rotted corpses are food poisoning, a different thing (they appear in the cohort deaths as "poisoned by a rotted ...").
- Lizard corpse (eat.c:827, 1237): cures stoning, cuts Stun and Confusion to 2 turns, and may give a few turns of stoning resistance (d(3,6) turns, level 5 vs chance 6, so usually). Companion line on acid blob confirmed (eat.c:994).
- Unicorn horn (apply.c, use_unicorn_horn): fixes sickness, blindness, hallucination, vomiting, confusion, stun, deafness, nothing else (no attribute restore in 5.0); uncursed fixes 0 troubles 35%, 1 35%, 2 23%, 3 6%; blessed up to 7. A cursed horn causes a trouble. Cursed or not it is still worth carrying.
- Lava (trap.c, lava_effects): fire resistance lets you walk through lava; organic boots burn off. Water walking alone: lava hurts 6d6 and burns your items (the Companion's "fireproofed boots cross lava" is true only with fire resistance or enough HP to take 6d6; not retested). 
- Valley (valley.lua): noteleport, hardfloor, nommap; fixed traps include one sleeping gas trap, two anti-magic and two magic traps. Castle (castle.lua): noteleport; walls and floor not diggable; five trap doors inside; four soldiers outside the drawbridge, two barracks, four dragons guarding the storerooms, eight sea monsters in the moat. Levitation stops you from falling through a trap door (trap.c, check_in_air).
- Wizard's Tower (wizard1.lua map): a ring of water surrounds the central chamber; the outer walls are non-diggable and non-passwall.
- Telepathy: intrinsic works only blind; worn/extrinsic also within 8 squares when you can see (youprop.h:156-157). Companion confirmed.
- Prayer (pray.c:1166-1345): with no trouble and good Luck, "pat on head" picks rn2((Luck+6)/2); case 5 grants telepathy, then speed, then stealth, then protection; cases 7 and 8 crown you if alignment >= 20, giving see invisible and fire, cold, shock, sleep and poison resistance. That needs Luck 10 or more.
- Role intrinsics: attrib.c:23-105, copied as the figure. Race: elf sleep resistance XL4, orc poison resistance XL1.
- Sokoban prize (soko1-1.lua, soko1-2.lua): one top floor gives the bag of holding 75% and the amulet of reflection 25%, the other the reverse, so about half of all games get each. The Companion's single figure does not say this.
- 5.0 change: a wand of speed monster zapped at yourself no longer gives intrinsic speed, only a temporary very-fast state (zap.c:2845). A blessed potion of see invisible grants the intrinsic only 1 time in 10 (potion.c:867; 1 in 4 if you already are invisible, less if you already see invisible).
- Fire traps are generated only in Gehennom (mklev.c:1983). A helmet blocks a mind flayer's head attack 7 times in 8 (uhitm.c:3235).
- Acidic corpses also cure delayed stoning (eat.c:3944).
- Levels below Medusa: four in five are mazes (mklev.c:1287). Cohort deaths there are mostly minotaurs.
- Not verified and left out: exact chance for a corpse to convey a resistance at each level; Perseus statue contents; whether soldiers carry wands of sleep; which demon lord uses which ray; the Plane of Water requirement.
-->

You can't carry every defense, and the dungeon doesn't need you to. It asks for a short list at each gate, and the deaths come from walking up to a gate with the wrong half of it. This chapter gives the list, says where each item comes from, and ends with an order to collect them in.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 990 472" role="img" aria-label="What you need at each gate" style="display:block;margin:1.2em auto;max-width:990px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="495.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >What you need at each gate</text><text x="495.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">Each gate also needs everything from the gates before it</text><defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6b6358"/></marker></defs><path d="M245.0 89.0 C252.0 89.0 252.0 89.0 259.0 89.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M407.0 89.0 C414.0 89.0 414.0 89.0 421.0 89.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M569.0 89.0 C576.0 89.0 576.0 89.0 583.0 89.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M731.0 89.0 C738.0 89.0 738.0 89.0 745.0 89.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><rect x="97.0" y="62" width="148" height="54" rx="5" fill="#6b2c2c" stroke="#6b2c2c" stroke-width="1.4"/><text x="171.0" y="93.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >Medusa</text><rect x="97.0" y="126" width="148" height="54" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="171.0" y="143.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Reflection, or a</text><text x="171.0" y="157.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >blindfold with</text><text x="171.0" y="171.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >telepathy</text><rect x="97.0" y="190" width="148" height="54" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="171.0" y="207.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Water: levitation,</text><text x="171.0" y="221.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >water walking, or</text><text x="171.0" y="235.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >dig down</text><rect x="97.0" y="254" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="171.0" y="278.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Magical breathing</text><text x="171.0" y="292.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(eels drag you in)</text><rect x="97.0" y="318" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="171.0" y="342.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Poison resistance,</text><text x="171.0" y="356.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >AC -10 or lower</text><rect x="97.0" y="382" width="148" height="54" rx="5" fill="#f1e0dc" stroke="#6b2c2c" stroke-width="1.4"/><text x="171.0" y="399.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Her gaze: instant</text><text x="171.0" y="413.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >stoning. Eels:</text><text x="171.0" y="427.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >drowning</text><rect x="259.0" y="62" width="148" height="54" rx="5" fill="#6b2c2c" stroke="#6b2c2c" stroke-width="1.4"/><text x="333.0" y="93.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >The Castle</text><rect x="259.0" y="126" width="148" height="54" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="333.0" y="143.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Open the bridge:</text><text x="333.0" y="157.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >opening, knock, or</text><text x="333.0" y="171.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >the passtune</text><rect x="259.0" y="254" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="333.0" y="278.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Reflection</text><text x="333.0" y="292.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(dragon breath)</text><rect x="259.0" y="318" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="333.0" y="342.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Levitation or water</text><text x="333.0" y="356.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >walking (the moat)</text><rect x="259.0" y="382" width="148" height="54" rx="5" fill="#f1e0dc" stroke="#6b2c2c" stroke-width="1.4"/><text x="333.0" y="399.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Soldiers, dragons,</text><text x="333.0" y="413.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >moat eels, a</text><text x="333.0" y="427.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >falling bridge</text><rect x="421.0" y="62" width="148" height="54" rx="5" fill="#6b2c2c" stroke="#6b2c2c" stroke-width="1.4"/><text x="495.0" y="93.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >The Valley</text><rect x="421.0" y="126" width="148" height="54" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="495.0" y="143.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Magic resistance</text><text x="495.0" y="157.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(liches, destroy</text><text x="495.0" y="171.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >armor spell)</text><rect x="421.0" y="254" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="495.0" y="278.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Sleep resistance</text><text x="495.0" y="292.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(the gas trap)</text><rect x="421.0" y="318" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="495.0" y="342.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Cold resistance</text><text x="495.0" y="356.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(liches' touch)</text><rect x="421.0" y="382" width="148" height="54" rx="5" fill="#f1e0dc" stroke="#6b2c2c" stroke-width="1.4"/><text x="495.0" y="406.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Level drain, liches,</text><text x="495.0" y="420.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >undead crowds</text><rect x="583.0" y="62" width="148" height="54" rx="5" fill="#6b2c2c" stroke="#6b2c2c" stroke-width="1.4"/><text x="657.0" y="93.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >Gehennom</text><rect x="583.0" y="126" width="148" height="54" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="657.0" y="150.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Fire resistance</text><text x="657.0" y="164.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(lava, fire traps)</text><rect x="583.0" y="190" width="148" height="54" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="657.0" y="214.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Reflection and</text><text x="657.0" y="228.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >magic resistance</text><rect x="583.0" y="254" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="657.0" y="278.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Poison, cold and</text><text x="657.0" y="292.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >sleep resistance</text><rect x="583.0" y="318" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="657.0" y="342.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >See invisible,</text><text x="657.0" y="356.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >free action</text><rect x="583.0" y="382" width="148" height="54" rx="5" fill="#f1e0dc" stroke="#6b2c2c" stroke-width="1.4"/><text x="657.0" y="399.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Lava, demon lords,</text><text x="657.0" y="413.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >the invisible</text><text x="657.0" y="427.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Wizard of Yendor</text><rect x="745.0" y="62" width="148" height="54" rx="5" fill="#6b2c2c" stroke="#6b2c2c" stroke-width="1.4"/><text x="819.0" y="93.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >The invocation</text><rect x="745.0" y="126" width="148" height="54" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="819.0" y="143.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Levitation or water</text><text x="819.0" y="157.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >walking (the Wizard's</text><text x="819.0" y="171.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Tower moat)</text><rect x="745.0" y="190" width="148" height="54" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="819.0" y="214.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Everything before,</text><text x="819.0" y="228.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >all at once</text><rect x="745.0" y="254" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="819.0" y="278.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Drain resistance</text><text x="819.0" y="292.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(Vlad's Tower)</text><rect x="745.0" y="318" width="148" height="54" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="819.0" y="349.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >A helmet, life saving</text><rect x="745.0" y="382" width="148" height="54" rx="5" fill="#f1e0dc" stroke="#6b2c2c" stroke-width="1.4"/><text x="819.0" y="399.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Wizard of Yendor,</text><text x="819.0" y="413.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Vlad, mind flayers,</text><text x="819.0" y="427.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >arch-liches</text><text x="495.0" y="466.0" font-size="12" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">Dark outline: must have. White: strongly advised. Rose: what kills you without them.</text><text x="88.0" y="157.0" font-size="13" fill="#6b2c2c" text-anchor="end" font-weight="600" >Must have</text><text x="88.0" y="285.0" font-size="13" fill="#6b2c2c" text-anchor="end" font-weight="600" >Strongly</text><text x="88.0" y="349.0" font-size="13" fill="#6b2c2c" text-anchor="end" font-weight="600" >advised</text><text x="88.0" y="413.0" font-size="13" fill="#6b2c2c" text-anchor="end" font-weight="600" >Kills you</text></svg>
```

*What each gate needs, and what kills you without it. Every gate also needs what came before it.*

### What the game does to people at the gates

Of 17,558 NAO games that lasted a thousand turns (from accounts with no more than 100 such games), 696 (4.0 percent) killed Medusa and 575 went on into Gehennom. So the wall is Medusa. Between killing her and entering Gehennom, 107 more died, which is 15 percent of those who killed her. In Gehennom itself 111 died, about one in five of those who got in. Of those who went in, about six in ten ascended (335 ascensions in all).

Medusa's own level is hard to see in the death records, because the game records only the depth. In the main dungeon, on Dlvl 21 to 24 (which includes the levels just above her), 82 players who had not yet killed her died. Seven were petrified by her gaze, and ten were drowned by an eel or a python in the water. Seven more were stoned by cockatrices. In the whole cohort, 15 players died of her gaze. These deaths are about reflection and about water, and nearly all of them are a missing item rather than bad luck.

Between Medusa and the Castle the levels are mostly mazes: four in five are, and the leading killer is the minotaur. At the Castle, 12 died when the drawbridge fell on them, and 11 more drowned, mostly to eels. Of 922 deaths at Dlvl 10 or deeper in the main dungeon, 8.4 percent were stoning (cockatrices and Medusa), 6.1 percent were blasts, rays and fire, and 3.6 percent were drowning. In Gehennom the top single cause of death was molten lava, 12 of the 111.

These are NAO players of every skill. The numbers say where defenses fail, and not how much each defense is worth.

### Magic resistance and reflection come first

These two do different jobs and you need both.

**Magic resistance** makes you immune to the touch-of-death spell and the destroy-armor spell that liches and other casters use, to the wand of death's ray, to magic missile, to striking and force bolt, and to polymorph traps. It also halves the damage from some of the other spells. Polymorph traps start appearing at Dlvl 8, and Orcus in Gehennom always carries a wand of death. Magic resistance does not stop breath, gazes or poison.

It has a cost: it blocks teleport traps and level teleporters. That sounds good and usually is, but you can no longer use a trap to get somewhere. Take the cloak off to use one.

The sources are few. A cloak of magic resistance. Gray dragon scale mail. The artifact Magicbane, wielded. A Wizard starts wearing the cloak, and no other role starts with any. That is why the standard kit is gray dragon scale mail with a cloak of protection over it: the scale mail is the resistance and the cloak is the magic cancellation.

**Reflection** bounces rays and breath back to where they came from. Magic resistance stops the death ray but not a black dragon's disintegration breath; reflection stops both, and it stops lightning, cold and fire from dragons and from wands. It turns Medusa's gaze back on her and kills her. And in 5.0 it also makes a floating eye harmless to hit in melee. It does not stop spells or touch attacks.

Sources: silver dragon scale mail, a shield of reflection, an amulet of reflection. The amulet is the Sokoban prize about half the time (the other half it is a bag of holding), which is the reason to do Sokoban.

If you have to choose, get reflection before Medusa and magic resistance before the Valley. The order follows from where each one kills you.

### Medusa: three problems, one level

Medusa waits by the downstairs on an island, and the level around it is water. It poses three problems.

**Her gaze.** You can avoid it by being blind (a blindfold), by having stoning resistance, or by reflection, which kills her. Blind, you still face her weapon and her poisonous bite, and without telepathy you can't see her. A blindfold with telepathy shows you every mind on the level, so you can fight her blind: that is the standard plan, and the price is a floating eye corpse.

**The water.** You cannot walk to her island. Your options are levitation (ring or boots), water walking boots, or digging down. Digging down on the arrival island takes you to the Castle's west bank and skips Medusa entirely, but you also skip her loot and lose the Medusa achievement, and you still have to cross water at the Castle. It is the fallback. If you levitate, take along something to break a curse: levitation boots that turn out cursed leave you unable to come down.

**The eels.** Giant eels and electric eels wrap you and drown you if you stand beside water. Magical breathing, in an amulet, prevents the drowning. Without it, stay out of reach of the water's edge and don't fight an eel from the shore.

### Poison, and why not to fear it too much

Without poison resistance, each poisonous hit has a small chance of being "deadly." That chance is one in thirty, for a bite, a sting and a poisoned arrow alike, and even then you die only if your hit points are at or below a number between 10 and 34. At more than 34 HP, the bad outcome is a loss of maximum HP, of Constitution, and of three points of another attribute. That hurts, and it adds up over a long game. It is not a lottery of instant death for a healthy character.

So: poison resistance is a good thing to get in the early game and not an emergency. Barbarians, Healers and orcs start with it. Monks get it at level 3, and Tourists at 20. The rest of you get it from killer bee or scorpion corpses (unusually good odds), most other poisonous corpses, or a ring or amulet. Eat only fresh corpses: in this cohort 38 players died of a rotted gnome corpse alone.

### Free action, sleep resistance and see invisible

**Free action** stops paralysis from gelatinous cubes and ghouls, from monster spells, and from a floating eye's passive gaze. It does not stop slowing. Sources: a ring of free action, or orange dragon scale mail. Without it, a gelatinous cube can paralyze you for many turns while everything near you attacks.

**Sleep resistance** stops sleep gas traps, sleep rays and sleeping attacks. Elves have it from level 4, Monks from level 1. Everyone else can get it from an elf corpse (not your own race), from orange dragon scale mail, or from prayer-gifted crowning. The Valley has a sleeping gas trap, and any hostile with a wand of sleep turns an ordinary fight into a loss.

**See invisible** matters more than its reputation. In this data, an invisible stalker killed 15 of the 922 players who died at Dlvl 10 or deeper in the main dungeon, and four more were killed by an invisible Wizard of Yendor in Gehennom. You need a ring of see invisible; a Monk has it from level 1, and a Ranger from 15. A blessed potion of see invisible gives it permanently one time in ten, and a crowning gives it for certain.

### Telepathy, speed and the way home

**Telepathy** works from the intrinsic only while you are blind. Then you see every mind on the level. An extrinsic source (a helm, an amulet) also shows you minds within eight squares when you can see. The only common source is a floating eye corpse, and it conveys it always. Kill the eye from a distance with a wand or arrows, or while blind, or with free action or reflection; don't melee it.

**Speed.** Intrinsic speed gives you an extra move about a third of the time. Speed boots, or blue dragon scale mail, give about two in three. Barbarians, Cavemen, Knights and Valkyries get it at level 7, Archeologists at 10, Samurai and Monks at the start. A wand of speed monster no longer gives the intrinsic in 5.0: zapped at yourself it gives a few dozen turns of very fast and nothing permanent.

**Levitation** is for crossing, not for living in. Check these before you rely on it:

- A ring of levitation you can remove is a tool. Levitation boots you can't remove are a trap.
- You can't pick up anything, or go down stairs, while levitating.
- You can't fall through the Castle's trap doors while floating, and those trap doors are the way down to the Valley. Take it off before you reach them.

**Water walking** crosses water but not lava: over lava you take 6d6 damage and your leather boots burn up. Fire resistance is what lets you walk through lava, and even then unprotected leather boots burn off.

### Two things to carry from the start

**A lizard corpse.** It never rots, cures stoning when eaten, and shortens confusion and stun to two turns. Carry one from the first time you see one. Stoning accounted for 77 of those 922 deep deaths. With a lizard corpse, delayed stoning is a nuisance; without one you need an acidic corpse or a prayer.

**A unicorn horn.** It cures confusion, stun, blindness, hallucination, vomiting, deafness and sickness. It fixes more than one problem per use only some of the time: an uncursed horn fixes nothing about a third of the time, so apply it twice. A cursed horn makes things worse, so identify it first with a pet or an altar.

### The Castle, the Valley and Gehennom

**The Castle** is a fortress with a drawbridge. You need a way to open it: a wand of opening, the spell of knock, or the five-note tune, played on a horn or flute (a prayer with decent Luck will hint at the notes, or you can find them by playing the drawbridge's mastermind game). A wand of striking or force bolt destroys the bridge and leaves open moat in front of the gap. The walls can't be dug. Inside: soldiers, four dragons around the storerooms, and the throne room court. Outside, eight sea monsters in the moat. The trap doors toward the east end of the central hall drop you into the Valley.

Reflection is the Castle's defense: dragon breath and the wands soldiers zap at you. Levitation or water walking get you across the moat if you destroyed the bridge, and let you attack from the other side. Stay off the moat edge.

**The Valley** has no teleport, no magic mapping and no digging down. It has a sleeping gas trap, two anti-magic traps and two magic traps, and a lot of undead: ghosts, vampires and vampire bats, zombies, mummies and a lich. Magic resistance is what the lich needs. Level drain is the other danger, and drain resistance (a black dragon, or the new shield of drain resistance) is worth having. Mostly the Valley is a long walk, and the way to survive is to fight in doorways and to pray when your hit points are low.

**Gehennom proper.** Fire resistance is the one thing you must have. Lava is the leading single killer there, and the mazes have fire traps. With fire resistance you can walk through lava. Without it you have to levitate, and one slip is fatal. A ring of fire resistance, red dragon scale mail, or the intrinsic from a fire ant or red mold corpse all do it. Add reflection and magic resistance. Demon lords throw spells at you, and Orcus carries the wand of death. In this cohort Demogorgon and Yeenoghu killed 11 of the 111 who died in Gehennom.

**The invocation.** Everything before. The Wizard's Tower has an inner moat, so you need levitation or water walking there. Vlad's Tower has vampires, and drain resistance saves levels. Master mind flayers eat brains through the head; a helmet blocks seven of every eight tentacle attacks. And you want an amulet of life saving, because the last levels are the places where a good kit still gets killed once.

### Where each one comes from

A corpse conveys a resistance with a chance that rises with the monster's level: a monster of level 10 conveys it two times in three, a level 3 monster one time in five, and the exceptions (floating eye, killer bees, scorpions) are generous. Eat only corpses you know are safe, and never anything that has been dead for a long time.

| Defense | Corpses | Items |
|---|---|---|
| Fire | red dragon, fire ant, fire giant, hell hound, salamander, red mold | ring; red dragon scales |
| Cold | white dragon, frost giant, winter wolf, brown mold, blue jelly | ring; white dragon scales |
| Shock | blue dragon, electric eel | ring; blue scales; shield of shock resistance (new in 5.0) |
| Sleep | any elf | orange scales |
| Poison | killer bee, scorpion, green dragon, most poisonous corpses | ring; amulet versus poison; alchemy smock; green scales |
| Magic resistance | none | cloak; gray scales; Magicbane |
| Reflection | none | silver scales; shield; amulet |
| Free action | none | ring; orange scales |
| See invisible | none | ring; blessed potion (1 in 10) |
| Telepathy | floating eye (always) | helm; amulet |
| Drain resistance | none | black scales; shield of drain resistance (new in 5.0) |

The one source that gives several at once is a crowning. If you pray safely, with no trouble, while your Luck is high (10 or more, which in practice means a luckstone) and your alignment is good, the god sometimes crowns you, and you gain see invisible and fire, cold, shock, sleep and poison resistance. A lesser outcome of the same prayer, at lower Luck, grants telepathy, then speed, then stealth. It is not a plan, but a player with a luckstone and a long timeout should know it is on the table.

### Where you get each one, by role

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 732 426" role="img" aria-label="What each role starts with" style="display:block;margin:1.2em auto;max-width:732px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="366.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >What each role starts with</text><text x="366.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">a column entry shows the experience level at which it arrives; 1 means from the start</text><text x="157.0" y="72.0" font-size="13" fill="#6b2c2c" text-anchor="middle" font-weight="600" >Poison</text><text x="231.0" y="72.0" font-size="13" fill="#6b2c2c" text-anchor="middle" font-weight="600" >Cold</text><text x="305.0" y="72.0" font-size="13" fill="#6b2c2c" text-anchor="middle" font-weight="600" >Sleep</text><text x="379.0" y="72.0" font-size="13" fill="#6b2c2c" text-anchor="middle" font-weight="600" >Fire</text><text x="453.0" y="72.0" font-size="13" fill="#6b2c2c" text-anchor="middle" font-weight="600" >Shock</text><text x="527.0" y="72.0" font-size="13" fill="#6b2c2c" text-anchor="middle" font-weight="600" >Magic res.</text><text x="601.0" y="72.0" font-size="13" fill="#6b2c2c" text-anchor="middle" font-weight="600" >See invis.</text><text x="675.0" y="72.0" font-size="13" fill="#6b2c2c" text-anchor="middle" font-weight="600" >Fast</text><rect x="8" y="80" width="716" height="24" fill="#f5f0e8"/><text x="112.0" y="96.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Archeologist</text><text x="675.0" y="96.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL10</text><text x="112.0" y="120.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Barbarian</text><text x="157.0" y="120.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >1</text><text x="675.0" y="120.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL7</text><rect x="8" y="128" width="716" height="24" fill="#f5f0e8"/><text x="112.0" y="144.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Caveman</text><text x="675.0" y="144.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL7</text><text x="112.0" y="168.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Healer</text><text x="157.0" y="168.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >1</text><rect x="8" y="176" width="716" height="24" fill="#f5f0e8"/><text x="112.0" y="192.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Knight</text><text x="675.0" y="192.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL7</text><text x="112.0" y="216.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Monk</text><text x="157.0" y="216.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL3</text><text x="231.0" y="216.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL13</text><text x="305.0" y="216.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >1</text><text x="379.0" y="216.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL11</text><text x="453.0" y="216.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL15</text><text x="601.0" y="216.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >1</text><text x="675.0" y="216.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >1</text><rect x="8" y="224" width="716" height="24" fill="#f5f0e8"/><text x="112.0" y="240.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Priest</text><text x="379.0" y="240.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL20</text><text x="112.0" y="264.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Ranger</text><text x="601.0" y="264.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL15</text><rect x="8" y="272" width="716" height="24" fill="#f5f0e8"/><text x="112.0" y="288.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Rogue</text><text x="112.0" y="312.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Samurai</text><text x="675.0" y="312.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >1</text><rect x="8" y="320" width="716" height="24" fill="#f5f0e8"/><text x="112.0" y="336.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Tourist</text><text x="157.0" y="336.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL20</text><text x="112.0" y="360.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Valkyrie</text><text x="231.0" y="360.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >1</text><text x="675.0" y="360.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL7</text><rect x="8" y="368" width="716" height="24" fill="#f5f0e8"/><text x="112.0" y="384.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wizard</text><text x="527.0" y="384.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="600" >cloak</text><text x="120.0" y="418.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Elves get sleep resistance at XL4; orcs get poison resistance at XL1. The Wizard's is a worn cloak.</text></svg>
```

*Experience level at which each role gains its defenses. Orcs and elves add their own, and the Wizard's magic resistance is a worn cloak.*

What each role is missing:

- **Valkyrie.** Cold from the start. She needs poison, fire, shock and sleep from items, and reflection and magic resistance from the usual places.
- **Wizard.** Magic resistance from the first turn, in a cloak. A Wizard whose cloak is stolen or ruined has no resistance left, and no protection from the wand of death.
- **Monk.** The broadest set, almost all of it intrinsic by level 15. A Monk needs reflection and magic resistance and not much else, and shouldn't wear body armor to get them.
- **Barbarian, Healer, Tourist, Orc.** Poison. Everyone else should seek it.
- **Samurai, Knight, Archeologist, Caveman, Rogue.** Speed or stealth and no resistance: everything comes from items. **Priest** (fire at 20) and **Ranger** (see invisible at 15) are nearly as bare, and a Priest sees which items are cursed, which makes him the safest role for trying unknown rings and boots.

### The order to collect them in

This is my order, from the first game turn to the Castle. Where good players disagree I say so.

1. **A way to cure stoning, and a unicorn horn** (Dlvl 1 to 10). A lizard from any source; a horn from the first unicorn you meet that is not co-aligned.
2. **Poison resistance** (Dlvl 5 to 10, unless you start with it). Killer bees and scorpions, or a ring.
3. **Free action** (before Dlvl 10). Some players take speed first and free action second. I take free action: speed makes a fight easier and paralysis ends it.
4. **Sleep resistance and see invisible** (Dlvl 10 to 15). Neither is rare for long, and both appear on the lists of causes of death.
5. **Telepathy** (any time you can kill a floating eye safely). Cheap, and it makes a blindfold into a weapon.
6. **Reflection** (before Medusa). Sokoban, or the first silver dragon.
7. **Magic resistance** (before the Valley, sooner if you can). If you are a Wizard you have it; the rest should get a cloak or gray dragon scale mail.
8. **Levitation or water walking** (before Medusa). These are the tools that are easy to forget, and you can't improvise one at the water's edge.
9. **Fire, shock and cold resistance** (before Gehennom). Fire first.
10. **Magical breathing** (before Medusa, if you can). Not for everyone, but nothing replaces it.

## Luck, prayer and altars

<!-- audit
2026-12-25: all claims below re-read in the 5.0 source (pray.c, timeout.c, attrib.c, mon.c, do.c, sit.c, uhitm.c, dothrow.c, insight.c), not copied from the Companion. Carried over and re-checked:
- timeout.c nh_timeout: baseline Luck is +1 on a full moon, -1 on Friday the 13th, -4 after killing your quest leader, +1 for an Archeologist wearing a fedora. Luck moves one point toward baseline every 600 turns (300 with the Amulet or an angry god). A luckstone changes which direction may time out: stone_luck(FALSE) is blessed minus cursed. Blessed: good Luck stays, bad Luck recovers. Uncursed: both stay. Cursed: bad stays, good decays. [Companion audit 2026-09-27, confirmed.]
- attrib.c: u.uluck is clamped to +-10 (change_luck); a luckstone or luck artifact adds u.moreluck of +-3 (set_moreluck); Luck is the sum, so the range is -13..+13. Several luck items never exceed 3; a cursed one cancels the others. confers_luck(): any LUCKSTONE or an artifact with SPFX_LUCK (Heart of Ahriman, Tsurugi of Muramasa, Orb of Fate).
- Mines' End and the Sokoban prize luckstones are created "not-cursed" (minend-*.lua, sp_lev.c): uncursed, not blessed.
- Luck effects checked: to-hit adds sgn(Luck)*((|Luck|+2)/3) (uhitm.c find_roll_to_hit); rnl() shifts by Luck/3 for ranges up to 15 and by Luck for larger ones, and is used by about 40 call sites (untrapping, lock work, #force, thrown holy water, prayer action). [Companion audit 2026-07-30 removed enchant-scroll success, wand wresting and fountain wishes from the list of things Luck helps: those use plain rn2. Confirmed.]
- Luck losses: killing a peaceful -1 half the time and a pet -1 always (mon.c xkilled); "You murderer!" -2 (lawful/neutral killing an always-peaceful human or a pet) plus loss of telepathy; killing a co-aligned unicorn -5; killing the quest leader -20 immediately and +7 anger; breaking a mirror -2; Sokoban cheats -1 each (sokoban_guilt); cannibalism -2..-5 (eat.c); breaking an egg you laid -1 each (max -5). No Sokoban-stairs penalty exists. [Companion audit 2026-05-19.]
- Gems to unicorns: identified real gem to a co-aligned unicorn +5, cross-aligned -3..+3; a gem type you have merely named +2 (co-aligned) or -1..+1; unknown +1 or -1..+1 (dothrow.c gem_accept). The has_oname/oc_uname branch means naming the gem type is enough. Glass never changes Luck.
- Companion audit 2026-05-19 "ID gems for shopkeeper +1 is fabricated": confirmed, nothing in shk.c touches Luck.
-->

<!-- audit
2026-12-25 (prayer and sacrifice, pray.c re-read):
- can_pray: p_type 0 "too soon" when ublesscnt > 200 (major trouble), > 100 (minor), > 0 (none); p_type 1 "too naughty" when Luck < 0 (the total, with the luckstone's 3), god angry, or alignment < 0. Timeout starts at 300 (u_init.c) and falls 1 a turn (allmain.c). [Companion audit 2026-12-03, confirmed.]
- On an altar of a different, non-opposite alignment the alignment test uses record/2; on the opposite one it uses -record (can_pray). A p_type 2 prayer reaches pleased(), which prints "well-pleased", does adjalign(-1) and returns before the timeout is reset or any trouble is fixed.
- pleased(): off an altar action = rn1(Luck+2,1) capped at 3; below alignment 4 action is 1 if record > 0, else 1 or 0 by rnl(2). Case 1 fixes the worst major trouble, case 2 all major troubles, case 3 also the worst trouble (so a minor one if no major remains). Minor troubles are therefore never fixed at Luck 0 off an altar. Timeout after success is rnz(350). [Companion audits 2026-12-03, confirmed.]
- in_trouble() lists, critically_low_hp() thresholds (maximum capped at 15*XL; divisors 5,6,7,8,9 by rank): confirmed. Hungry is minor, Weak major.
- angrygods maxanger = 3*ugangr + (-Luck/3 if Luck > 0 or alignment >= 4, else -Luck), clamped 1..15; rn2(maxanger): 0-1 "displeased", 2-3 lose Wis and a level, 4-5 curse items, 6 punishment, 7-8 minion, higher: lightning and disintegration. Every call first sets u.ublessed = 0. A first too-soon prayer sets Luck -3 and anger +1 before this roll. [Companion audit 2026-12-03, confirmed; the outcome odds are new.]
- Prayer in Gehennom: "can't help you", angrygods unless rnl(record) is 0. Undead form with a lawful god (always) or neutral (1 in 10): p_type -1, rehumanize and rnd(20) damage. The Companion says "kills you": it does not, it injures.
- "shimmering light" and u.uinvulnerable only when p_type == 3 (dopray); nomul(-3) makes the prayer last 3 turns.
- Enlightenment: "You can/cannot safely pray" is printed only by magic enlightenment (wand, potion, end of game, wizard and explore modes); the ^X attributes screen in a normal game is basic only (insight.c doattributes).
- zap.c makewish: every wish ends with u.ublesscnt += rn1(100,50) ("the gods take notice").
- Sacrifice (pray.c dosacrifice, sacrifice_value, eval_offering): value = difficulty+1 if killed within 50 turns (acid blob exempt); anger falls by value*3/24 (chaotic *2/24); negative alignment gains the value; otherwise timeout falls by value*300/24 (chaotic 500/24); at timeout 0, not angry: artifact gift first (needs XL 3 and uluck >= 0, 1 in 6+2*gifts*existing artifacts), then Luck += value*10/48, capped so Luck never exceeds the value. Unicorn neither yours nor the altar's, on your co-aligned altar: +3 value, +5 alignment. Cannibalism exemption: Caveman role or orc race (eat.c CANNIBAL_ALLOWED). Gift cap: gift_value > value excluded unless it is the role's own artifact (artifact.c mk_artifact).
- Altar conversion (offer_different_alignment_altar): success when rn2(8+XL) > 5; Luck +1 or -1; minion needs rnl(XL) > 6 and a high alignment record (3/4 of the limit on success, 7/8 on failure); priest angry only on success. Negative alignment: you convert once (Luck -3, timeout +300), afterwards -5 Luck and +3 anger. [Companion audit 2026-12-03, confirmed with the corrected minion condition.]
- NAO cohort (17,558 games of 1,000+ turns): 45 "killed by the wrath of ..." deaths, 17 of them Valkyries (18.2% of games), median 2,728 turns.
-->

Luck is a hidden number that the game checks in prayer, in combat and in a few dozen small rolls. You can't see it, so you manage it by knowing what moves it. Prayer is the one place where bad Luck kills you, and a co-aligned altar is how you repair both.

### Luck is hidden, and a luckstone is the cure

Luck runs from -13 to +13. Every 600 turns it moves one point back toward its baseline, which is 0, or +1 on a full moon and -1 on Friday the 13th. The game reads the real date, so on those days you simply start with that Luck. Carrying the Amulet or having an angry god halves the interval to 300 turns.

Luck adds to your to-hit (+1 at Luck 1 to 3, +2 at 4 to 6, up to +5 at 13) and shifts a good many small rolls, such as untrapping and forcing locks. Negative Luck spoils wishes, and any negative value makes prayer unsafe. Nothing on the status line shows it. A potion or wand of enlightenment says "lucky", "very lucky" (5 or more) or "extremely lucky" (10 or more), with "un" in front if it is bad.

A luckstone adds 3 to Luck while it sits in your main inventory (not in a bag), and it changes what times out:

| Luckstone | Luck | Good Luck | Bad Luck |
|---|---|---|---|
| Blessed | +3 | stays | wears off |
| Uncursed | +3 | stays | stays |
| Cursed | -3 | wears off | stays |

Bless it. The stones at Mines' End and in Sokoban come uncursed, which also locks in any bad Luck you pick up by mistake, so dip yours in holy water. Never carry a cursed one: it holds you at -3 or worse and makes every prayer unsafe. The Heart of Ahriman, the Tsurugi of Muramasa and the Orb of Fate count as luckstones too. Several never add more than 3, and a cursed one cancels a blessed one.

A gray stone you haven't identified may be a loadstone. Kick it first. A luckstone, a touchstone or flint slides away; a loadstone only goes "Thump!". In the cohort 1,197 of 17,558 games (6.8%) picked up the Mines' End stone, and 296 of the 335 ascenders did.

### What costs Luck

Most of these feel harmless when you do them.

- Killing a peaceful: -1, half the time. Killing your pet: -1 every time, plus 15 points of alignment. A lawful or neutral hero who kills a peaceful human takes -2 more, loses telepathy, and is called a murderer.
- Killing a unicorn of your own alignment: -5.
- Breaking a mirror, by kicking, throwing or hitting with it: -2.
- Sokoban shortcuts (squeezing past a boulder, breaking one, reading earth): -1 each.
- Eating your own race: -2 to -5, and permanent aggravate monster. Cavemen and orcs are exempt.
- A prayer that is too soon: -3. Failing to convert an altar: -1.
- Breaking an egg you laid: -1 each, to -5.

Killing your quest leader is the worst by far: Luck drops 20 at once (it floors at -10), your god becomes very angry, and your baseline falls by 4 for the rest of the game. Never attack him, even when he turns you away.

### What gives Luck

Unicorns are the strongest source. Throw a real gem at a unicorn of your alignment: +5 if you have identified that kind of gem, +2 if you have only named the type (`#name` anything), +1 if you know nothing. A unicorn of another alignment gives a random result from -3 to +3, so don't. Glass changes nothing either way, which makes it a safe present for a unicorn you want gone. The unicorn keeps the gem, turns peaceful and leaves.

Sacrifice is the other source, but only once your prayer timeout is zero, and it never lifts Luck above the value of the offering. That limit makes it a late-game tool (details below).

### What prayer fixes

Prayer is free healing that works with the monster still adjacent. Your god fixes the worst trouble you have. These are the major ones:

- stoning, sliming, strangulation, lava, illness
- Weak or Fainting from hunger
- standing in a stinking cloud
- low hit points: 5 or fewer, or at most 1/5 of your maximum at XL 1 to 5, 1/6 at XL 6 to 13, 1/7 at XL 14 to 21, then 1/8 and 1/9 (the maximum is counted as at most 15 per level)
- lycanthropy, being Overtaxed with Strength drained by more than 3, stuck in a wall, cursed levitation, a cursed two-hander welded to you, a cursed blindfold

Everything else is minor: plain Hungry, blindness, stun, confusion, hallucination, wounded legs, drained attributes, fumble gear, cursed worn items, being punished.

With Luck 0 off an altar the god picks a number from 1 to 2. On a 1 he fixes your worst major trouble. On a 2 he fixes all of them. A minor trouble gets fixed only on a 3, which needs Luck 1 or more, so at Luck 0 a prayer for minor trouble alone fixes nothing and still uses up your prayer. Alignment matters too: below 4 you get at most the worst major trouble, and at 0 or below the god helps only about half the time. Cavemen, Priests, Tourists, Valkyries and Wizards start at exactly 0, so kill some hostile monsters before your first emergency.

If nothing is wrong and your alignment is 14 or higher, the god may do you a favor instead: mend or bless your weapon, uncurse your pack, grant telepathy, speed or stealth, or at 20 crown you.

### Four things make prayer unsafe

Prayer works when none of these is true:

1. **Luck is below zero.** That includes the -1 of Friday the 13th and the -3 of a cursed luckstone. The luckstone's +3 counts, so a blessed one makes a bad day safe.
2. **Your god is angry.** Too-soon prayers cause it, and so do same-race sacrifices and killing quest guardians. It never wears off. Only sacrifice at a co-aligned altar reduces it.
3. **Alignment is below zero.** Apply a stethoscope to yourself: "nominally" is exactly zero, "insufficiently" is negative, anything else is fine.
4. **The timeout is too high.** It starts at 300 and falls by 1 a turn. The god listens at 200 or less when you are in major trouble, 100 or less for minor, 0 for none. So the first prayer is safe from turn 100 if you are in real trouble. After a successful prayer the timeout resets to a random number with a median of 350 and a long tail: under 890 nine times in ten, over 1,200 about once in twenty (below XL 15; above it the tail is longer).

How likely the timeout has dropped far enough, by turns since your last prayer:

| Turns since | Major trouble | Minor trouble | Nothing wrong |
|---|---|---|---|
| 100 | 44% | 22% | 5% |
| 300 | 66% | 55% | 44% |
| 500 | 87% | 77% | 66% |
| 1,000 | 95% | 93% | 92% |
| 1,500 | 98% | 98% | 98% |

Wait 1,000 turns when you can afford to and 500 when you can't. Two things push the timeout up that you might forget: every wish adds 50 to 149, and an artifact gift resets it to a fresh random number. Don't plan an emergency prayer right after either.

Gehennom is closed to you: your god "can't help", and usually gets angry at the attempt. An undead form is refused too (a lawful god always, a neutral one one time in ten) and you are torn out of it and hurt for up to 20 points.

### What a failed prayer costs

First, every failed prayer strips the divine protection you bought from priests, however mild the god's reply. Two thousand zorkmids of AC can go in one impatient prayer.

A first prayer that is merely too soon takes 3 Luck, makes your god angry, and rolls on the anger table. With decent alignment that is about a coin flip between "You feel that your god is displeased" and losing a level and a point of Wisdom. Below alignment 4, cursed items join the list. Every later prayer is now "too naughty" and rolls with a bigger number, which runs through lightning and disintegration. In the cohort, 45 of 17,558 games ended "killed by the wrath of" a god. 17 of them were Valkyries, who are 18% of the games. Their median death was on Dlvl 5 around turn 2,700, and 32 of the 45 died on Dlvl 6 or above. I can't say why Valkyries lead the list. They start at alignment 0, which is one candidate, and the sample is small.

### How to know without testing

The game shows you three of the four conditions:

- **Timeout:** offer a corpse at a co-aligned altar. "You have a hopeful feeling" means the timeout dropped but isn't zero. "A feeling of reconciliation" means zero. Otherwise count turns.
- **Alignment:** the stethoscope.
- **Luck and anger:** enlightenment, from a wand or a potion, says "You can safely pray" or "You cannot safely pray" in plain words and mentions an angry god. The attributes screen in an ordinary game does not.

A safe prayer shows "You are surrounded by a shimmering light" when it begins, and you can't leave once it has. If you don't see the light, you have already lost.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 244" role="img" aria-label="Can you pray now?" style="display:block;margin:1.2em auto;max-width:960px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="480.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Can you pray now?</text><text x="480.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">timeout limits: 200 for major trouble, 100 for minor trouble, 0 for none</text><defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6b6358"/></marker></defs><path d="M149.0 88.0 C168.0 88.0 168.0 88.0 187.0 88.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="168.0" y="84.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">no</text><path d="M305.0 88.0 C324.0 88.0 324.0 88.0 343.0 88.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="324.0" y="84.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">no</text><path d="M461.0 88.0 C480.0 88.0 480.0 88.0 499.0 88.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="480.0" y="84.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">no</text><path d="M617.0 88.0 C636.0 88.0 636.0 88.0 655.0 88.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="636.0" y="84.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">no</text><path d="M773.0 88.0 C792.0 88.0 792.0 88.0 811.0 88.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="792.0" y="84.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">yes</text><path d="M90.0 114.0 L90.0 140.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="90.0" y="123.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">yes</text><path d="M246.0 114.0 L246.0 140.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="246.0" y="123.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">yes</text><path d="M402.0 114.0 L402.0 140.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="402.0" y="123.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">yes</text><path d="M558.0 114.0 L558.0 140.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="558.0" y="123.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">yes</text><path d="M714.0 114.0 L714.0 140.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><text x="714.0" y="123.0" font-size="11" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">no</text><rect x="31.0" y="62" width="118" height="52" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="90.0" y="85.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >In Gehennom,</text><text x="90.0" y="99.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >or undead form?</text><rect x="187.0" y="62" width="118" height="52" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="246.0" y="85.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Luck below 0?</text><text x="246.0" y="99.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(luckstone counts)</text><rect x="343.0" y="62" width="118" height="52" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="402.0" y="85.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >God angry, or</text><text x="402.0" y="99.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >alignment below 0?</text><rect x="499.0" y="62" width="118" height="52" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="558.0" y="85.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >On another</text><text x="558.0" y="99.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >alignment's altar?</text><rect x="655.0" y="62" width="118" height="52" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="714.0" y="78.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Timeout low</text><text x="714.0" y="92.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >enough for</text><text x="714.0" y="106.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >your trouble?</text><rect x="811.0" y="62" width="118" height="52" rx="5" fill="#6b2c2c" stroke="#6b2c2c" stroke-width="1.4"/><text x="870.0" y="92.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >Pray</text><rect x="31.0" y="140" width="118" height="52" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="90.0" y="163.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Do not pray.</text><text x="90.0" y="177.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Find another way.</text><rect x="187.0" y="140" width="118" height="52" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="246.0" y="156.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Do not pray.</text><text x="246.0" y="170.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Blessed luckstone,</text><text x="246.0" y="184.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >wait for Luck.</text><rect x="343.0" y="140" width="118" height="52" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="402.0" y="156.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Do not pray.</text><text x="402.0" y="170.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Sacrifice at your</text><text x="402.0" y="184.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >own altar.</text><rect x="499.0" y="140" width="118" height="52" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="558.0" y="163.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Do not pray.</text><text x="558.0" y="177.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Step off the altar.</text><rect x="655.0" y="140" width="118" height="52" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="714.0" y="163.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Wait, or fix it</text><text x="714.0" y="177.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >another way.</text><text x="480.0" y="238.0" font-size="12" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">A stethoscope shows alignment; enlightenment shows Luck and anger; a co-aligned altar shows the timeout.</text></svg>
```
*The whole decision. The last box depends on how bad your trouble is.*

### A cross-aligned altar helps with nothing

Use another god's altar to test curses and for nothing else. If your alignment is the opposite of the altar's (lawful against chaotic), your alignment is counted backwards, so the prayer is "too naughty". On an altar one step away from yours (a neutral hero at a lawful altar) it is counted at half, and a prayer that would otherwise be safe achieves nothing: the altar's god is "well-pleased", fixes nothing, costs you a point of alignment, and leaves your timeout alone. An unsafe prayer there is unsafe in the usual way.

### Sacrifice

Use `#offer` on a fresh corpse at a co-aligned altar. Fresh means killed in the last 50 turns (an acid blob never spoils). The value is the monster's difficulty plus 1: a soldier ant is 8, a troll 10, an ettin 14, a minotaur 18. Pick up a cockatrice corpse only with gloves. Your own race, a former pet, and a unicorn of the altar's alignment are all forbidden, and the first costs a non-chaotic hero 5 Luck and a lot of trouble. A unicorn that matches neither your alignment nor the altar's, offered on your own altar, is worth three extra value points and +5 alignment, so keep the hostile ones.

What the offering does depends on your state, in this order:

1. **God angry:** anger falls by value times 3 divided by 24, rounded down (times 2 for a chaotic). A troll takes one point off. "A feeling of inadequacy" means the offering was too small. When the anger is gone entirely, negative Luck returns to 0.
2. **Alignment negative:** the value is added to it.
3. **Timeout above zero:** it drops by about 12 per value point (20 for a chaotic): a troll takes off about 125. This is why you sacrifice early.
4. **Everything in order:** a chance of an artifact, then Luck.

The gift needs XL 3 and Luck 0 or more. The chance is 1 in 6 for the first, then 1 in (6 + twice your gifts times the artifacts in the game), so it thins out. A role with its own artifact gets that one first, whatever the offering; otherwise the corpse's value caps what can appear. A gift resets your timeout.

If no gift comes, Luck goes up by the value times 10 divided by 48, never past the value: +1 for values 5 to 9, +2 for 10 to 14, +3 for 15 to 19, +4 for 20 to 23, +5 for 24. A kobold never helps. A single big kill does.

### Converting an altar

Offering on an altar of another alignment tries to convert it. The chance is (XL + 2) in (XL + 8): one in three at XL 1, 54% at XL 5, two in three at XL 10, three in four at XL 15. Success gives +1 Luck and the altar becomes yours. Failure costs 1 Luck. Converting an altar in a temple turns the priest hostile, and temple priests hit hard. At XL 8 and above with excellent alignment, either result can bring a minion of the god you displaced.

If your alignment is negative the altar converts you instead, once: Luck -3, timeout +300, and you serve a god you did not choose. Later tries just cost Luck and anger. You never need to convert an altar to learn curses: any altar flashes amber for blessed and black for cursed, and shows nothing for uncursed.

### A routine that keeps the button working

Treat prayer as one emergency heal every thousand turns, and play as if you don't have it for the turns after you use it.

- In the first 100 turns you can't use it at all. Fight hostile things in that stretch so your alignment is above 3 when you need it.
- Don't spend it on Hungry. Eat, or wait for Weak. A hunger prayer in the middle of a fight leaves you with no answer to the soldier ants twenty turns later.
- When hit points hit the line (1/6 or 1/7 of your maximum in the middle game), decide in that turn: prayer if the timeout is likely fine, otherwise stairs or Elbereth. A prayer you hesitate over is one you make at 2 hit points.
- Before you drop into the Valley of the Dead, remember that prayer ends there. Everything below the Castle needs another way to heal: potions, a unicorn horn, spells, and an escape item. The last safe prayer is on the Castle's level.
- If you found a co-aligned altar, bring corpses of anything tough to it. Sacrificing is how you find out the timeout is zero, and a troll corpse takes 125 turns off a bad one.

### Mistakes that cost a prayer

- Praying while Hungry. Hungry is minor, so at Luck 0 nothing is fixed and the prayer is spent. Wait for Weak, or eat.
- Reading "hopeful feeling" as "safe". Only "reconciliation" means zero.
- Praying with a cursed luckstone you never tested, or on Friday the 13th without a blessed one.
- Praying again because the first one "did nothing". It did something: it reset the timeout.
- Praying after a wish. The wish added up to 149 turns.

## Identification without scrolls of identify

<!-- audit
2026-12-25: re-read in the 5.0 source (shk.c, objects.h, engrave.c, mkobj.c, zap.c, read.c, potion.c, do.c, do_wear.c, dogmove.c, spell.c, weapon.c). Carried over from the Companion and re-checked:
- Altar: do.c doaltarobj flashes amber (blessed) or black (cursed) and says "land on the altar" for uncursed; it sets bknown either way. Any altar, whatever its alignment. [Companion audit 2026-05-18.]
- Pets: dogmove.c dog_move skips squares with a cursed object unless it has no other choice (1 in 13*uncursed squares), and prints "<pet> steps reluctantly onto <object>" when it does step on one (cursemsg). Food it likes overrides the test. A pet that walks around proves little; the message proves cursed. [Companion 2026-05-18; the message wording and the 1/(13n) chance are new here.]
- Prices: shk.c get_cost multiplies in order: unidentified surcharge 4/3 for oid%4 == 0 (oid_price_adjustment; not for glass gems), dunce cap OR (Tourist below XL 15) OR any worn shirt with no body armor or cloak, 4/3 once, then Charisma (>18 1/2, 18 2/3, 16-17 3/4, 11-15 1, 8-10 4/3, 6-7 3/2, <=5 2), rounded as (x*10/div+5)/10. getprice: weapon and armor add 10 per positive spe; wand with spe -1 is 0 (quoted as 5); uncursed plain water 0 (quoted as 5). set_cost (selling): 1/2, or 1/3 under the dunce/Tourist/shirt condition, and 3/4 of that on unidentified goods from a shopkeeper whose id is a multiple of 4. [Companion 2026-05-18 and 2026-07-30 audits, confirmed. The Companion's "angry shopkeeper keeps a 1/3 surcharge" is not repeated here.]
- Base prices were generated from objects.h, not copied: scrolls, potions, rings, wands as in the lists below. Every non-Yendor amulet is 150. Spellbooks cost 100 per level. Potion of healing is 20 here (11.5% of potions); the wand of stasis (150) is in this version.
- Engrave-test: engrave.c doengrave_sfx_item_WAN. Wand of digging, fire, lightning identify themselves; light, secret door detection, create monster, enlightenment and wishing run their normal zap effect. No message: nothing, opening, locking, probing, undead turning, stasis. "Bugs stop moving": sleep or death. "Bugs speed up/slow down", "riddled by bullet holes", "ice cubes", "fights your attempt to write" (striking). Cancellation, make invisible and teleportation make an existing engraving vanish (cold only a burned one); polymorph changes it. A cursed wand blows up 1 time in 100 (WAND_BACKFIRE_CHANCE). Cancelled wand turns to dust; a wand with 0 charges "is too worn out to engrave". Escaping at the text prompt wastes the message ("glows then fades"). [Companion 2026-05-18 and 2026-12-03.]
- COMPANION CORRECTION: it says a wand of make invisible zapped at an object hides it. In 5.0 zap.c bhito, make invisible does nothing to objects. Telling the three "vanishes" wands apart: price ($150 against $200) and then teleportation (the object moves) against cancellation (no visible change).
- Wand of wishing engraved: zapnodir makewish, with the Luck test (zap.c).
- Rings: mkobj.c: teleportation, polymorph, aggravate monster and hunger are generated cursed 9 times in 10; any other uncharged ring 1 in 10 of the time; chargeable rings are cursed with a negative spe about 4 times in 5. Amulets of strangulation, change and restful sleep are cursed 9 times in 10. Sink messages in do.c dosinkring. [Companion 2026-05-18.]
- Helm of opposite alignment and dunce cap curse themselves when worn (do_wear.c Helmet_on).
- Scroll of amnesia in 5.0 (read.c forget, spell.c losespells, weapon.c drain_weapon_skill): it does NOT erase the map or your discoveries. It makes 0 to all of your spells unreadable (unless the scroll is blessed) and drains rnd(5) skill advancements (rnd(3) blessed), refunding the slots. The Companion's old description in scroll lists should be checked against this.
- Potion of sickness: -3 to -6 in one random attribute (-1 with poison resistance) plus rnd(10) HP (+5 cursed); Healers immune (potion.c peffect_sickness).
- some_armor (do_wear.c): destroy armor hits the cloak first, else body armor, else shirt, and each worn helmet, glove, boot and shield replaces that choice with probability 1/4.
-->

Four tests settle most of what you pick up: an altar for blessed and cursed, the shop for the price, the floor for engraving with wands, and your pet for a cheap second opinion. The scroll of identify is what you use on what is left. This chapter is about doing those four well and not hurting yourself while you do.

### Find out cursed before anything else

Every sensible test starts with BUC. An unknown ring that is not cursed is mostly harmless to try. The same ring cursed may weld itself to your finger.

**An altar** is free and exact. Drop the item on any altar, of any alignment: an amber flash is blessed, a black flash is cursed, and no flash is uncursed. Do the whole pack at once.

**Your pet** is the second choice. A pet will not step on a cursed object if it has anywhere else to go. Drop the thing in a corridor or doorway the pet has to cross. If it crosses and the game says "steps reluctantly onto", the object is cursed. If it walks around in a room, that is a hint; if it walks across without a message, that proves little, because food the pet likes overrides the test.

The tests have a gap. A helm of opposite alignment or a dunce cap tests uncursed and curses itself when you put it on. Half of the etched, crested and visored $50 helmets are the opposite-alignment kind, so leave them in the pack.

Priests see BUC on everything without testing. If you play one, skip this section.

### Read the price tag

Every object has a fixed base price, and that price survives the shuffling of appearances. In a shop you get it for free: stand on an item and look (`:`), or pick it up, and the game names a price ("for sale, 133 zorkmids"). You can also drop your own item and decline when the shopkeeper makes an offer. Do both and you can read the base price almost exactly.

The numbers you see are the base price times some factors:

- **Charisma, for buying.** At 11 to 15, you pay the base price. At 16 or 17 it is 3/4, at 18 2/3, at 19 and up 1/2. At 8 to 10 it is 4/3, at 6 or 7 3/2, at 5 and below double. Charisma does not change what shopkeepers offer you.
- **The Tourist markup.** A dunce cap, being a Tourist below XL 15, or any visible shirt with no body armor or cloak over it adds one third to buying prices and cuts the sell offer from half to a third. They don't stack with each other. Put a cloak over the Hawaiian shirt.
- **The one-in-four surcharge.** About one unidentified object in four carries a permanent extra third on its buying price. It depends on the object itself, so two stacks of the same potion can quote differently, and one object quotes the same every time you ask. It disappears when you identify the type. Glass gems don't get it.
- **The shopkeeper.** About one shopkeeper in four offers only three quarters of the usual sell offer on unidentified goods, every time. If your offers come out odd, calibrate on something with a known price.

For an ordinary buyer (Charisma 11 to 15, no Tourist markup), what you see for each base price:

| Base | Sell offer | Buy quote | Buy, surcharged | Buy at Cha 8-10 | at Cha 8-10, surcharged |
|---:|---:|---:|---:|---:|---:|
| 20 | 10 | 20 | 27 | 27 | 36 |
| 50 | 25 | 50 | 67 | 67 | 89 |
| 60 | 30 | 60 | 80 | 80 | 107 |
| 80 | 40 | 80 | 107 | 107 | 142 |
| 100 | 50 | 100 | 133 | 133 | 178 |
| 150 | 75 | 150 | 200 | 200 | 267 |
| 200 | 100 | 200 | 267 | 267 | 356 |
| 300 | 150 | 300 | 400 | 400 | 533 |
| 500 | 250 | 500 | 667 | 667 | 889 |

(Rounded; you can compute any other row.) Note that the same quote can mean different things: 133 is a base-100 object with the surcharge at average Charisma, or a base-100 object with no surcharge at Charisma 8 to 10. The sell offer settles it. Selling offers ignore Charisma and the surcharge, so twice the offer is the base price when the usual half applies; if it comes out as a third or three eighths of base, you have a Tourist condition or a stingy shopkeeper.

Enchantment shows in the price too: each point of positive enchantment adds 10 to a weapon or piece of armor. A $18 pair of boots is +1 elven or kicking boots, and a $60 helmet is a +1 fancy one.

### Price groups that matter

**Scrolls.** These are where the price does the most work.

- $20 is identify. Read it.
- $50 is light. Ignore.
- $60 is enchant weapon, or blank paper if the label is "unlabeled". Read it with the weapon you want enchanted in hand.
- $80 is enchant armor or remove curse, about half each. Read it wearing only armor you want enchanted.
- $100 is the dangerous group: destroy armor (14%), fire, scare monster, teleportation, confuse monster, magic mapping, gold detection and food detection. Destroy armor takes the cloak first, then body armor, then the shirt, and each helmet, glove, boot or shield you wear has a one-in-four chance to take the hit instead. So strip to a junk cloak and nothing else of value, and read these on a level you've cleared.
- $200 is create monster, taming, amnesia or earth. In 5.0, amnesia no longer wipes your map or your discoveries. It makes some or all of your spells unreadable and takes one to five advancements off your skills. If you cast, don't read $200 scrolls until you have to; a blessed one is milder.
- $300 is genocide, punishment, charging or stinking cloud, equally likely. Learn the BUC first: a cursed scroll of genocide creates the monster you name around you. If you read an unknown $300 scroll and it asks what to charge, pick your best wand.

**Potions.**

- $20 is healing, and only healing. Drink it when hurt.
- $50 is see invisible, booze, fruit juice or sickness. A quarter of these are sickness, which takes 3 to 6 points off a random attribute. Don't drink-test them. Dip an arrow or a dart: if it comes out poisoned, it was sickness.
- $100 includes water. A "clear" potion is water, and plain water costs 5, so a clear potion quoted at $100 is holy or unholy. The rest is restore ability, confusion, hallucination, extra healing and sleeping. Drink the others behind a closed door, with no monsters about.
- $150 includes blindness, 250 to 450 turns of it. Have a unicorn horn or a safe place before you drink.
- $200 is speed, levitation, enlightenment, full healing or polymorph. Test them before you wear anything you'd be sorry to burst.
- $250 is oil (apply it: it lights) or acid.
- $300 is gain ability, paralysis (40% of them) or gain level. Paralysis can kill you if anything walks in. Know the BUC, lock the door, and be at full hit points.

**Rings.** The bad ones are hunger, aggravate monster, teleportation, polymorph and levitation. The first four are generated cursed nine times in ten. A ring that tests uncursed or blessed is therefore almost never one of them, and you can put it on and take it off again.

- $100: adornment, protection, stealth, sustain ability, hunger, warning, protection from shape changers.
- $150: gain strength or constitution, increase accuracy or damage, aggravate monster, three resistances, invisibility, see invisible.
- $200: regeneration, searching, levitation, fire resistance, free action, slow digestion, teleportation.
- $300: conflict, teleport control, polymorph, polymorph control.

The enchanted ones (gain strength, constitution, accuracy, damage, protection) can be negative: watch your stats when you put one on, and take it off if they drop.

**Amulets** are all $150, so price tells you nothing. The three bad ones (strangulation, change, restful sleep) are cursed nine times in ten, so an uncursed amulet is almost always safe to try. Strangulation kills in six turns; take it off at once. If it is cursed and stuck, pray: strangulation is a major trouble.

**Wands** are mostly sorted by the engrave test, not by price.

- $100: light or nothing.
- $150: striking, digging, magic missile, make invisible, slow or speed monster, undead turning, opening, locking, probing, secret door detection, enlightenment, stasis.
- $175: fire, cold, sleep or lightning.
- $200: create monster, polymorph, teleportation or cancellation.
- $500: wishing or death.

### Engrave-test every wand

You need a floor you can write on, the wand, and a spare turn. First write something in the dust with your finger (`E`, `-`), then engrave with the wand (`E`, the wand), and when it asks what to write, type a letter. Do not press Escape: the charge is already spent, and escaping loses the message.

Check the wand's BUC first. A cursed wand blows up one time in a hundred when engraved.

What you see:

| You see | It is |
|---|---|
| "This is a wand of digging!" (also fire, lightning) | digging with gravel flying up; fire with flames; lightning with an arc, and it blinds you |
| The wand simply takes effect: a lit room, a new monster, a flash of self-knowledge, a wish prompt | light, create monster (one, sometimes a crowd), enlightenment, wishing, and secret door detection |
| "The bugs on the ground speed up" or "slow down" | speed monster, slow monster |
| "The bugs stop moving!" | sleep or death ($175 or $500) |
| "A few ice cubes drop" | cold |
| "Riddled by bullet holes" | magic missile |
| "The wand unsuccessfully fights your attempt to write" | striking |
| The existing writing changes | polymorph |
| The existing writing vanishes | cancellation, make invisible or teleportation |
| Nothing | nothing, opening, locking, probing, undead turning, stasis |

For the "vanishes" wands, price splits make invisible ($150) from the others ($200). Zap one at a dagger on the floor: teleportation sends it away, cancellation leaves it where it is. For the silent group, zap at a closed door or chest (opening, locking), at a monster (probing), at a fresh corpse (undead turning), and accept that the last few can stay unnamed. A wand of create monster is a real monster: engrave with your weapon wielded.

A wand of wishing asks for the wish at the engrave prompt, and uses its charge. If Luck is negative the wish can fail and the charge goes anyway (see [the chapter on wishes](#wishes)).

### Armor by price

Price sorts the shuffled armor well, and it is the one test that works on things you must not wear to find out. $30 boots are fumbling or levitation, and both are usually cursed: leave them. $50 boots are speed, water walking or jumping: wear them once the BUC is clear. A $60 cloak is invisibility or magic resistance, and a $50 cloak is protection or displacement: wear either. $8 boots are elven or kicking; $8 gloves are plain leather; $50 gloves are fumbling, power or dexterity, and only a test can separate them.

Don't try on or use up shop goods to learn what they are. A cursed piece of armor you can't take off is still on your bill, and anything you read or drink in the shop is yours to pay for.

### The sink, and why not to bother

Dropping a ring down a sink gives a message for every ring type, but the messages overlap ("the sink glows" for both protection and warning, for example) and the ring is usually gone. Only searching and slow digestion come back. Pouring a potion into a sink hints at a few (oil, acid, levitation, polymorph) and uses it up. Do it only with a spare, and only when you have nothing better.

### A worked quote

A shopkeeper quotes an unidentified potion at 133. You have Charisma 12 and no shirt showing. Drop it and decline the offer: they offer 50, so the base price is 100, and the 133 is the one-in-four surcharge. A $100 potion that isn't clear is restore ability, confusion, hallucination, extra healing or sleeping. A second potion of the same kind may quote 100, because the surcharge belongs to the object. That is not a different potion.

### Where the scrolls of identify go

Don't read them on things the price already sorts. Use them on amulets, which cost the same whatever they are, on a ring you must wear in a hurry (a $200 one that could be teleportation or free action), on a bag you suspect, and on a wand that stays silent when you engrave it. Everything else has a cheaper test.

### Name what you learn

Call the type by what you saw: `#name`, then the object type, and a short note. I call scroll types by their price ("80") and wands by their engrave message ("bugs stop"). Next time you find the same appearance the note is there. The game also asks you to name an item type after an effect it can't identify. Answer it.

### What to ignore

Don't spend turns on what can't help or hurt. The $50 scroll is light. A wand of nothing is a wand of nothing. Booze and fruit juice only feed you. Spellbooks are priced at 100 times their level, so the price is the level. [The chapter on skills and spells](#skills-attributes-and-spells) says which ones are worth reading.

## Wishes

<!-- audit
2026-12-25: verified against the 5.0 source (zap.c makewish, objnam.c readobjnam, read.c recharge, mkobj.c, sit.c, fountain.c, apply.c, potion.c, allmain.c, dat/castle.lua, dat/tower1.lua, dat/orcus.lua).
- Wand of wishing: created with spe 1 (mkobj.c), not 1-3. Castle (castle.lua): one wand, in one of the four towers. recharge() (read.c): wishing has a limit of 1, so a first charge sets spe to 1; an uncursed or blessed charging adds the charge only when spe is 0; a second recharge always explodes (n > 0 for WAN_WISHING). A wand of wishing that is itself wished for is made with spe -1 90% of the time (0 otherwise) and recharged=1, so it is useless. The source comment says wands cannot give more than three wishes. Wrest: 1/121 per zap at spe 0, then the wand turns to dust. [Companion 2026-12-03: confirmed.]
- orcus.lua: Orcus Town gives either a magic marker or a magic lamp (a coin flip) as compensation for the reduced wishes at the Castle. The Companion says "guaranteed marker or lamp": one of the two, never both.
- Amulet of Yendor: the first time you pick it up, allmain.c offers a wish (5.0 only). Answering "nothing" skips it without counting against the conduct.
- Vlad's Tower: tower1.lua places a throne at the top. sit.c special_throne_effect: each sit has a 1 in 3 chance of an effect (rnd(6) > 4), effect rnd(13): 1 to 4 give a wish and the throne vanishes (no Luck check); 5 permanent level loss; 6 grease; 7 lose an intrinsic; 8 level teleport to the Vibrating Square level; 9 summon three demons; 10 confused remove curse; 11 polymorph; 12 acid, rnd(80) damage; 13 attribute shuffle. So 4/13 per effective sit and about 10% per sit. The Companion's "about one in ten" is right.
- Ordinary throne: same 1 in 3 gate, effect rnd(13), case 6 is the wish, and it asks Luck + rn2(5) < 0 first (a bad-Luck wish is turned into +1 Luck). The throne vanishes with 1 in 3 chance after every sit that has an effect (see sit.c). I counted about 7.7% wish per throne; not simulated.
- Magic lamp: dorub/apply.c, 1 in 3 per rub to release the djinni when spe > 0 and the lamp is not cursed. Djinni (potion.c djinni_from_bottle, chance = rn2(5)): blessed: wish 80%, 5% each tame, peaceful, vanishes, hostile; uncursed: 20% each of the five; cursed: hostile 80%, 5% each of the others including the wish. Lamps found are blessorcurse(2): 25% blessed, 25% cursed. Smoky potion: 1/(13+2*born) chance per quaff of a smoky potion. [Companion 2026-12-03: confirmed.]
- Fountain: quaff rnd(30) == 23 water demon, dip rnd(30) == 21; wish if rnd(100) > 80 + level_difficulty(); so (20 - difficulty)% and never at difficulty 20 or deeper. Companion has the same, "stop at about Dlvl 20".
- makewish: Luck + rn2(5) < 0 on a wand wish gives "Nothing happens" and spends the charge (zapwand only). It prints "The gods take notice" and adds rn1(100,50) to the prayer timeout (50 to 149) for every wish. Wishing for "nothing" returns without counting.
- Parsing (objnam.c readobjnam): quantity honored when cnt < rnd(6), or candles up to 7, or rocks, gems, ammo and missiles up to 20; otherwise the default quantity (the C comment says this is deliberate). Enchantment of weapons, armor, weapon-tools and charged rings: if spe > rnd(5) and spe > the random object's spe it becomes 0, so +1 always, +2 4/5, +3 3/5, +4 2/5, +5 1/5, +6 or more never. Companion's "+3 is the practical maximum" is true for expectation; the table is new. Luck below zero: blessed becomes cursed, erodeproof fails, spe above 2 goes negative. Wands: spe capped at the random default. Silent substitutions: Amulet of Yendor to a cheap plastic imitation, Candelabrum to a candle, Bell of Opening to a bell, Book of the Dead to a blank paper, magic lamp to oil lamp. Artifacts: quest artifacts and "rn2(nartifact_exist()) > 1" are denied ("you feel something in your hands, but it disappears"; the wish is spent, but artifact_exists(..., FALSE) un-registers it, so the artifact stays available); it counts as one already existing, so denial is (n-2)/n, never with n 1 or 2. wisharti counts even when denied.
- NAO cohort (WRITING.md): 17,558 games of 1,000+ turns by accounts with at most 100 such games; 335 ascensions. Wish counts for ascenders: 0:26, 1:2, 2:20, 3:37, 4:51, 5:60, 6:52, 7:35, 8:27, 9:12, 10:3, 11:3, 12:5, 13:1, 208:1 (a bot). Gehennom entrants who did not ascend (240): median 3, 30 zero. Of the 407 who obtained the Amulet 32 made no wish.
- Not verified, so left out: charges of a wished magic marker; charge counts of a wished wand of death; the shop price of a magic lamp (base 50 here, so it is rarely for sale and I give no price); the chance a wish with no BUC word comes out cursed.
-->

A wish is the largest single decision you make in a game, and the game gives you more of them than you probably think. The ascenders in the NAO data made a median of five. The skill is spending them in the right order on the right things, and knowing which sources are worth the risk.

### How many wishes people really get

Of the 335 ascensions in the cohort, 26 made no wish at all. The median ascender made five. The distribution is lumpy where the sources are:

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 300" role="img" aria-label="Wishes made by ascenders" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Wishes made by ascenders</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">335 ascensions</text><line x1="54" y1="60.0" x2="684" y2="60.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="64.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >66</text><line x1="54" y1="106.0" x2="684" y2="106.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="110.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >50</text><line x1="54" y1="152.0" x2="684" y2="152.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="156.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >33</text><line x1="54" y1="198.0" x2="684" y2="198.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="202.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >16</text><line x1="54" y1="244.0" x2="684" y2="244.0" stroke="#c4a882" stroke-width=".5"/><text x="48.0" y="248.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >0</text><rect x="55.0" y="171.5" width="43.0" height="72.5" fill="#6b2c2c" rx="1.5"/><text x="76.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >0</text><rect x="100.0" y="238.4" width="43.0" height="5.6" fill="#6b2c2c" rx="1.5"/><text x="121.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >1</text><rect x="145.0" y="188.2" width="43.0" height="55.8" fill="#6b2c2c" rx="1.5"/><text x="166.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >2</text><rect x="190.0" y="140.8" width="43.0" height="103.2" fill="#6b2c2c" rx="1.5"/><text x="211.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >3</text><rect x="235.0" y="101.8" width="43.0" height="142.2" fill="#6b2c2c" rx="1.5"/><text x="256.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >4</text><rect x="280.0" y="76.7" width="43.0" height="167.3" fill="#6b2c2c" rx="1.5"/><text x="301.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >5</text><rect x="325.0" y="99.0" width="43.0" height="145.0" fill="#6b2c2c" rx="1.5"/><text x="346.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >6</text><rect x="370.0" y="146.4" width="43.0" height="97.6" fill="#6b2c2c" rx="1.5"/><text x="391.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >7</text><rect x="415.0" y="168.7" width="43.0" height="75.3" fill="#6b2c2c" rx="1.5"/><text x="436.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >8</text><rect x="460.0" y="210.5" width="43.0" height="33.5" fill="#6b2c2c" rx="1.5"/><text x="481.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >9</text><rect x="505.0" y="235.6" width="43.0" height="8.4" fill="#6b2c2c" rx="1.5"/><text x="526.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >10</text><rect x="550.0" y="235.6" width="43.0" height="8.4" fill="#6b2c2c" rx="1.5"/><text x="571.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >11</text><rect x="595.0" y="230.1" width="43.0" height="13.9" fill="#6b2c2c" rx="1.5"/><text x="616.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >12</text><rect x="640.0" y="241.2" width="43.0" height="2.8" fill="#6b2c2c" rx="1.5"/><text x="661.5" y="260.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >13</text><text x="369.0" y="276.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >wishes in the game</text><text x="14.0" y="152.0" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" transform="rotate(-90 14 152.0)">games</text><text x="54.0" y="294.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">26 ascenders never made a wish.</text></svg>
```
*Wishes made by the 335 ascenders, 0 to 13; one outlier with 208 is not drawn.*

The shape follows from where wishes come from. The Castle wand is the main one: it has one charge, a scroll of charging gives it one more, and wresting gets a last one before it turns to dust, which is up to three. Add the Amulet of Yendor, which in 5.0 offers a wish the first time you pick it up, and the throne at the top of Vlad's Tower, which is one more. The median of five is close to the sum of those fixed sources. Only two ascenders had exactly one wish, because anyone who makes a wish at all gets at least two from the Castle wand and the Amulet. About 41% made six or more, and the extras came from magic lamps, fountains and thrones.

The 26 who made none declined everything, most likely the Amulet's too, and some of them won anyway: by roles, four Samurai, four Wizards, three Tourists, three Rangers, two each of Rogues, Valkyries, Priests, Monks and Healers. Thirty of the 240 non-ascenders who reached Gehennom made none either. A wish is not required.

### Where wishes come from

**Magic lamp.** It is worth finding because you control its odds. Each rub has a one in three chance of releasing the djinni, and the lamp then turns into an oil lamp. A blessed lamp gives a wish 80% of the time; an uncursed one only 20%, and a cursed one 5%, with an 80% chance of a hostile djinni. So bless it before you rub. A lamp that you just found is cursed one time in four. Check the BUC with an altar or a pet, and use holy water on an uncursed one.

**Fountain.** Quaffing from a fountain has a 1 in 30 chance of a water demon, and dipping 1 in 30 too. The demon grants a wish with probability (20 minus the level's difficulty) percent, and never below difficulty 20. At Dlvl 1 that is 19%, and by mid-game it is about 10% or less. A demon that doesn't grant it attacks, and it is strong. This is a source for the first few levels of an ordinary game and not worth it later.

**Smoky potion.** Each one has a small chance of a djinni, with the same table as the lamp; blessed is again the one to drink.

**Thrones.** Any throne is a gamble. A third of sits have an effect, and a wish is one of thirteen effects, and after any sit the throne may vanish. That is about one wish per thirteen throne rooms, with level drain, summoned minions and damage along the way. If your Luck is negative the wish turns into +1 Luck. Don't plan on it. The throne at the top of Vlad's Tower works better: each effective sit is a wish in four out of thirteen, and nothing there checks Luck. Expect to sit about ten times for a wish. The other nine in thirteen include a permanent level loss, three demons, and 80 points of acid.

**The Castle wand.** One wand of wishing lies in one of the four towers, with one charge. You must cross the drawbridge and the moat to get it. Zap it once, then read a scroll of charging at it, which leaves it with one more charge. A second recharge makes it explode, and a cursed scroll strips the charge. When the wand shows "You wrest one last charge", you have got the last wish, and the wand is gone. Wresting takes about 120 zaps on average, so plan to fill the wait with something.

**The Amulet.** The first time you pick up the Amulet of Yendor you are offered a wish, and you can say "nothing" to refuse it. Take it: this is the cleanest wish in the game, because by then you know what you are missing.

**Orcus Town.** If you go through it you can find a magic marker or a magic lamp (the game picks one). The level's script says it makes up for the reduced wishes at the Castle.

### Phrasing

The parser is forgiving about words and strict about numbers.

- **Quantity.** You get as many as you asked for only if the number is smaller than a six-sided die roll: two work 4 times in 6, three 3 in 6, four 2 in 6, five 1 in 6, and six or more never. Otherwise you get one. Candles go up to seven; stones, gems, arrows, darts and other missiles up to twenty. This is not worth the gamble for anything but ammunition.
- **Enchantment.** Armor, weapons and rings are limited by a similar roll. A +1 always lands, +2 four times in five, +3 three in five, +4 two in five, +5 one in five. If the roll fails the item is +0, not +1. The expected enchantment is 1.6 for +2 and 1.8 for +3. Ask for +2 and be done.
- **Say everything you want.** "Blessed greased fixed +2 gray dragon scale mail" gets a blessed, greased, rustproof, +2 piece of armor. Leave out "blessed" and you get whatever the game rolls, which can be cursed. Leave out "fixed" and it can rust or burn.
- **Bad Luck sabotages it.** With negative Luck your blessed becomes cursed, the erodeproofing fails and anything above +2 goes negative. Fix your Luck first.
- **Wands and tools.** The charges are limited to the random default, so a wished wand has an ordinary number of charges. A wand of wishing is made nearly empty and is useless. Don't wish for one.
- **Silently substituted.** The Amulet of Yendor becomes a fake, the Candelabrum a candle, the Bell of Opening a plain bell, the Book of the Dead blank paper, a magic lamp an oil lamp. The game doesn't tell you.
- **Artifacts.** Quest artifacts are always refused, and others are refused more and more often as artifacts come into existence in the game, including the ones you were given: the chance is (n minus 2) in n for n existing, nothing at all for the first two. A denied wish is spent: "you feel something in your hands, but it disappears", and you have nothing.

### What to wish for

I would put survival ahead of damage, and permanent items ahead of everything else.

**Reflection and magic resistance, in different slots.** Both come as armor, and the game makes the pair easy: a cloak of magic resistance and silver dragon scale mail (reflection plus body armor). Neither uses the amulet slot, which you leave for life saving. If you can wish for only one, take magic resistance, because reflection has more substitutes: a shield, an amulet, or a dragon.

**Gray dragon scale mail** does magic resistance and armor in one piece, and then you need reflection from somewhere else. It's the right first wish if you are short of both and the Castle is distant. If you already have a source of reflection, this is the best single wish in the game.

**A blessed amulet of life saving.** It is the wish for the Amulet of Yendor's offer or a lamp. It pays back the moment you would have died, and nothing else you can find does that.

**What not to wish for.** A wand of wishing, a magic lamp (it is an oil lamp), the Amulet of Yendor (it is a fake), a stack of anything larger than two, and anything a few levels of digging will find: a pick-axe, a bag of holding, speed boots at a shop. Don't wish for an artifact once several exist: the refusal rate climbs with each, and the wish is lost.

### What the ascenders asked for

The cohort data can't say what was wished for, only how many wishes and how many were for artifacts. Of the 335 ascenders, 195 never wished for an artifact, 140 did at least once, and 45 did it twice or more. So most winning games used their wishes on plain armor, jewelry and tools, and the artifact wish is the minority play. I would read that as permission to skip it. An artifact weapon costs you a wish that could have been the cloak, and a role without a good artifact weapon gets more from armor.

### Spending them in order

The order matters more than the list, because each item protects you on the way to the next source.

1. **The first wish should cover your biggest gap, not your favorite item.** If you reach the Castle without magic resistance, you want it before you fight anything else, and the wand is the thing in the tower that gives it. Zap the wand in the tower, wish for the armor, and put it on at once.
2. **Recharge once and only once, with a scroll that isn't cursed.** The first recharge is always safe and the second always blows the wand up. A blessed scroll gives no more than an uncursed one. Use up the charges before you start wresting, since wresting works only on an empty wand.
3. **Save the wrest for last.** The wand turns to dust on that last charge. It is also the wish you wait longest for, so make the earlier ones count.
4. **Check Luck before every wish that you control.** Carry a blessed luckstone, or at least know your Luck isn't negative. Negative Luck can cost you the whole wand charge or turn a blessed item cursed.
5. **Don't skip the Amulet wish.** 32 of the 407 players who picked up the Amulet had made no wish at all. Take it, and ask for life saving or whatever Gehennom will demand that you lack.

### A few specific calls

- **Dragon scale mail beats dragon scales.** The mail is body armor and gives the resistance; the scales are a spare you'd have to enchant and wear separately. Say "mail".
- **Greased and fixed cost nothing to ask for.** They are words in the same wish, not extra wishes. A greased cloak is hard to grab or drain, and a fixed one doesn't rust, burn or corrode.
- **Ask for one of anything that matters.** Two works four times in six and three half the time, so a single blessed scroll of genocide is the reliable form of that wish.
- **Cursed is a word.** If you want a cursed item (rarely), say it; otherwise name "blessed" every time.

### The plans

**Three wishes (Castle wand, scroll of charging).** Wish 1: blessed gray dragon scale mail, +2, greased and fixed, unless you have reflection already. Wish 2: a blessed cloak of magic resistance if you chose silver instead, else a blessed amulet of life saving. Wish 3, the wrested one: whatever you lacked. Wrest last, because the wrest ends the wand.

**Two wishes.** Cloak plus dragon armor, or dragon armor plus life saving.

**One wish.** Gray dragon scale mail.

### Traps

- **Praying afterward.** Each wish adds up to 150 turns to the prayer timeout. If you use all three at the Castle, you are not safe to pray for several hundred turns.
- **Wishing with bad Luck.** A wand wish fails one time in five at Luck -1, and more often below that, and spends the charge. Wish with Luck of zero or better.
- **Naming the wrong thing.** "Dragon scale mail" gives a random color, so say which.
- **An unknown wand.** Engraving with a wand that turns out to be wishing asks for the wish on the spot and spends the charge. Have your list ready before you engrave anything in the Castle.
- **Wishing for stacks.** Five potions of gain level will most likely give you one.

## Skills, attributes and spells

<!-- audit
2026-12-25: verified against the 5.0 source (weapon.c, attrib.c, spell.c, u_init.c, objects.h, read.c, mkobj.c). Carried over and checked:
- practice_needed_to_advance(level) = level*level*20 (weapon.c): to Basic 20, Skilled 80, Expert 180, Master 320, Grand Master 500. Skills a role starts at Basic are credited with 20. Practice comes from a hit that does more than 1 damage (melee and thrown), 1 point per hit; bare hands and martial arts train on a share of hits; riding 1 per 100 squares; spell schools by spell level per successful cast. [Companion 2026-05-18 and 2026-12-03: confirmed; the "dmg > 1" requirement is new.]
- Slot cost (slots_required): weapons and two-weapon cost the current skill number (Unskilled to Basic 1, Basic to Skilled 2, Skilled to Expert 3); riding, bare hands, martial arts and the spell schools cost (skill+1)/2, i.e. 1,1,2,2,3. Slots: 2 at the start, +1 per experience level, +1 when crowned; losing a level takes a slot back.
- Weapon to-hit/damage: Unskilled -4/-2, Basic 0/0, Skilled +2/+1, Expert +3/+2. Two-weapon: Unskilled -9/-3, Basic -7/-1, Skilled -5/0, Expert -3/+1. Martial arts users (Monk, Samurai) get +3 to hit and +3 damage at Basic rising to +7/+9 at Grand Master; plain bare hands +1/+1 at Basic and +3/+2 at Master.
- Role caps from the Skill_* tables in u_init.c: see the section on each role below. Valkyrie two-weapon is capped at Skilled; Samurai martial arts at Master; Monk at Grand Master; Wizard has no long sword skill; Healer's healing spells are Expert.
- Attribute exercise (attrib.c): exerper() every 10 turns for hunger and encumbrance and every 5 for status; exerchk() every rn1(200,800) turns; per stat, changes when rn2(50) <= |ax|*2/3 (Wisdom |ax|), and afterwards the counter halves. Int and Cha never exercise. Exercise cannot take a stat above 18; abuse never takes it below the stat's minimum. Per event: not hungry exercises Con, Satiated abuses Dex (Monk also Wis), Weak abuses Str, Fainting Con; Stressed exercises Str, Strained exercises Str and abuses Dex, Overtaxed abuses Dex and Con; Burdened does nothing. Melee exercises Str on every attack and Dex on every hit. [Companion 2026-05-18, confirmed.]
- Spell failure (spell.c percent_success): splcaster = role base + 4 metal helmet + 6 metal gloves + 2 metal boots + role body-armor penalty for metal body armor (halved if you wear a robe over it; a robe without metal armor subtracts it) + role shield penalty - 3 if wielding a quarterstaff - 4 for the role's special spell, + the healing modifier for healing spells; capped at 20. chance = 11*stat/2; difficulty = (level-1)*4 - (skill*6 + XL/3 + 1) with skill 0 for Unskilled to 3 for Expert; if positive chance -= isqrt(900*difficulty+2000), else chance += min(20, 15*(-difficulty)/level); clamp 0..120; shield bigger than a small shield: /4 (/2 for the special spell); final = chance*(20-splcaster)/15 - splcaster clamped 0..100. All table values below were computed with that formula at XL 10, not copied.
- Casting cost: 5*level Pw; hunger 2*Pw, reduced for Wizards by Int (0 at 17+, 1/4 at 16, 1/2 at 15). Spell memory 20,000 turns. Spell levels in 5.0: sleep is level 3 (was 1); stone to flesh and extra healing 3; detect unseen 3; flame and freeze spheres level 1.
- Amnesia in 5.0: forget spells and skills, not the map (read.c forget).
- Not verified here, so left out: spell damage bonus table (Int/XL), Pw regeneration timings, exact book-reading failure effects. Pw regeneration depends on level, Wis and Int and I did not re-derive it.
-->

Skills and attributes are the part of the game where nothing shows up on the screen and everything adds up. Pick one weapon and put every slot you get into it. Keep your stats from being abused, because exercise only moves them slowly. Casting is worth it for exactly three kinds of character, and everyone else should leave the spellbooks alone.

### Skills: how they work

Every time you hit with a weapon for more than one point of damage, that skill gets one point of practice. Bare hands and martial arts train on a share of your hits, spell schools by the level of each spell you cast successfully, and riding by distance. When the total reaches the next threshold the game says "You feel more confident in your weapon skills" and you may `#enhance` it.

| Skill level | Practice needed (total) | Slots for a weapon | Slots for martial arts, spells, riding |
|---|---:|---:|---:|
| Basic | 20 | 1 | 1 |
| Skilled | 80 | 2 | 1 |
| Expert | 180 | 3 | 2 |
| Master | 320 | | 2 |
| Grand Master | 500 | | 3 |

You start with two slots, gain one for each experience level, and one more when you are crowned. If you lose a level you lose a slot, and the last skill you raised goes back down. Going from Unskilled to Expert in a weapon takes 6 slots, and from Basic 5. By XL 8 you have 9 slots: that is one weapon at Expert and some of a second.

What the levels buy you, as to-hit and damage:

| | Unskilled | Basic | Skilled | Expert |
|---|---|---|---|---|
| Weapon | -4 / -2 | 0 / 0 | +2 / +1 | +3 / +2 |
| Two weapons | -9 / -3 | -7 / -1 | -5 / 0 | -3 / +1 |

Martial arts are far stronger, starting at +3/+3 at Basic and climbing to +7/+9 at Grand Master. That is why a Monk can fight at XL 1.

### When to enhance

As soon as the game offers. A slot kept in reserve earns nothing, and the weapon you use all the time is the only one worth reserving for. The exception is the first levels: when you have two slots and your starting weapon is already at Basic, raise it to Skilled and keep fighting with it. Do not move to another weapon because it is a little better in the table. Starting an Unskilled weapon costs you four to hit and two damage until it reaches Basic, which takes 20 hits that do more than one point.

Three skills tempt you into a wrong buy:

- **Two-weapon fighting.** At Skilled it still costs 5 to hit. Valkyries can't get past Skilled anyway. Samurai, Rogues and Wizards can reach Expert and the cost for a good pair is not worth it before the main weapon is Expert.
- **Riding.** Skip it unless you are a Knight.
- **Spell schools** that you can't cast. Don't put slots into a school until a book from it is in your pack and the failure rate is below 30%.

### Weapon skills, by role

These are the caps from the role tables, and what I would train.

- **Archeologist.** Pick-axe Expert. Apply it to dig, wield it to fight, and it trains in both. Saber and whip are poorer choices.
- **Barbarian.** Two-handed sword Expert, but axe is also Expert and an axe lets you chop through the early game. Pick one.
- **Caveman.** Club, mace, quarterstaff, spear, sling Expert. Train what you start with, the club, and move to a mace when you find one.
- **Healer.** Poor at everything. Train the quarterstaff and let your pets fight; spend the rest on healing.
- **Knight.** Long sword Expert and lance Expert; riding Expert. Fight with the long sword and ride only when the pony is a reliable fighter.
- **Monk.** Martial arts to Grand Master. There is nothing else to decide.
- **Priest.** Mace Expert. You see BUC, so you can pick up any weapon safely, but a mace is the one to train.
- **Ranger.** Bow Expert. Wield the bow, fire stacks of arrows, and carry a dagger for the rest.
- **Rogue.** Dagger Expert. Throw them in volleys. Two-weapon Expert is available, but daggers thrown are the better use of the slots.
- **Samurai.** Long sword Expert, with martial arts to Master as a fallback. Bow Expert too: the yumi and ya do real damage. Start with the long sword.
- **Tourist.** Darts Expert. Throw them; they are your only decent offense.
- **Valkyrie.** Long sword Expert and dagger, axe, hammer, two-handed sword, spear Expert. Wield the long sword and put every slot there.
- **Wizard.** Quarterstaff Expert, dagger Expert, but the weapon barely matters. Force bolt is the weapon. Spend slots on attack spells.

### Attributes

Your stats move only when you exercise or abuse them. The game checks every 800 to 1,000 turns; each stat has a counter between -50 and +50 that rises when you do something good for it and falls on something bad, and at the check the stat changes by one with a chance that grows with the counter. Then the counter halves. You see "You must have been working on your reflexes" when it works.

- **Strength** rises from fighting in melee (every swing), carrying a heavy load (Stressed and Strained count, Burdened doesn't), and from regeneration. It falls from being Weak with hunger.
- **Dexterity** rises from every melee hit, from kicking and from throwing. It falls from being Satiated, from fumbling, wounded legs or stun, and from being Strained or Overtaxed.
- **Constitution** rises from not being hungry (most of the game, if you eat on time), and falls from fainting, illness and being Overtaxed.
- **Wisdom** rises from praying, sacrificing, casting, reading spellbooks and discovering things at fountains, and falls from confusion and hallucination. A Monk loses it for being Satiated.
- **Intelligence and Charisma** never exercise. Raise them with potions and wishes.

Exercise doesn't raise a stat above 18 and abuse won't drop it below its minimum. So a fighter drifts toward 18 in Strength and Dexterity just by playing, and the thing to avoid is staying Satiated or going Weak. Don't eat until you can't move: it costs Dexterity.

### Casting: who should

The failure rate comes from the role's base number, the armor you wear, your Intelligence or Wisdom, your level and your skill in the school. These are my computed rates at XL 10, with a spell of the stated level at Basic skill (Skilled for level 5):

| Role (typical stat) | Level 1 | Level 3 | Level 5 | Metal body armor, L1 | with small shield, L1 |
|---|---:|---:|---:|---:|---:|
| Wizard (Int 18) | 0 | 0 | 0 | 40 | 0 |
| Priest (Wis 18) | 0 | 0 | 0 | 58 | 0 |
| Healer (Wis 16) | 0 | 0 | 4 | 63 | 0 |
| Monk (Wis 16) | 22 | 30 | 38 | 100 | 38 |
| Archeologist (Int 14) | 8 | 18 | 28 | 83 | 23 |
| Knight (Wis 12) | 40 | 48 | 56 | 100 | 40 |
| Valkyrie (Wis 11) | 57 | 64 | 70 | 100 | 57 |
| Samurai (Int 10) | 60 | 67 | 74 | 100 | 60 |

The rule is plain: **Wizards, Priests and Healers cast; nobody else is reliable.** Even they pay for armor, and a Wizard in metal body armor fails 40% of the first-level spells, though a robe over it halves the penalty. A shield bigger than a small one wrecks casting for everyone: the Wizard's first-level failure goes from 0 to 74%, the Priest's to 76%. Metal helmets, gloves and boots add small penalties too, so a Wizard wears a leather helm and cloth.

Fighters shouldn't bother. A Valkyrie with Wisdom 11 fails 57% of first-level spells with no armor on, which means she is a worse caster than she is a fighter. Knights, at Wisdom 12, still fail 40%.

Casting costs 5 energy per spell level and hunger of twice that; a Wizard with Intelligence 17 pays no hunger at all, 16 a quarter, 15 half. Everyone else pays in full, ten nutrition per spell level. You can't cast when hungry enough, and the Amulet of Yendor drains your energy.

### The spells that matter

- **Force bolt** (attack, level 1). It does 2d12, breaks boulders and statues, and is the Wizard's main weapon early. It can miss, but it costs only 5 energy.
- **Sleep** (enchantment, level 3 in 5.0). A Wizard at Skilled will put most things to sleep and kill them in their bed. It is the best thing most Wizards have access to.
- **Magic missile** and **finger of death.** Finger of death is level 7, and a Wizard at XL 8 fails 62% of the time, at XL 14 43%, and at XL 20 never. Plan to reach it.
- **Healing, extra healing, cure sickness.** A Healer or Priest who has them doesn't need potions for ordinary damage, and cure sickness fixes a danger that kills often.
- **Remove curse** (cleric, level 3). Priests have it as their special spell. It is worth the book.
- **Identify** (divination, level 3). It saves you scrolls.
- **Haste self, levitation, teleport away.** Escape spells for roles that can cast them.
- **Dig** (matter, level 5) and **magic mapping** (divination, level 5). Strong, and slow to get to.

Everything else is a convenience. If you never see a book for a spell in the list, don't go looking.

### Spellbooks

Reading an unknown book can go wrong in ways that get worse with the book's level: paralysis, a teleport, a stat loss, and at the top of the range an explosion. The odds depend on your Intelligence and level against the book's level. A blessed book never fails. So never read a spellbook unless it is blessed or the price says it is low: a $100 book is level 1 and costs you little to try. The price tells you the level, and the level tells you how much you can lose.

A spell fades after about 20,000 turns, which is longer than most games last. A scroll of amnesia can still make you forget some or all of them at once, and it drains your skills with it. If you cast, don't read unidentified $200 scrolls.

# Part Four: The Deep

## Medusa, the Castle and the way down
<!-- audit
2026-12-25 (checked against the 5.0 source; Companion audit lines carried over where used):
- Dungeons of Doom has 25 to 29 levels (dungeon.lua); Castle is the last. Medusa is placed lmax-4 .. lmax-1 (base -5, range 4: dungeon.lua, level_range in dungeon.c), so 0 to 3 filler levels lie between Medusa and the Castle. Medusa is therefore on Dlvl 21-28.
- Filler levels deeper than Medusa are mazes 4 times in 5 (rn2(5) && depth > medusa: mklev.c:1287); populate_maze puts 0-2 minotaurs, 7-11 random monsters, 7-12 traps on each (mkmaze.c:1095-1120). Minotaur: LVL 15, speed 15, claw 3d10 x2, butt 2d8 (monsters.h:1786).
- Big Room: 40% chance, Dlvl 10-12, 13 variants (dungeon.lua bigrm base 10 range 3 chance 40 nlevels 13). (Companion 2026-07-30: Big Room 40%, DL 10-12.)
- 2026-05-18 (Companion): quest portal Dlvl 11-16: Oracle DL 5-9 + base=6 range=2 chained off Oracle (dungeon.lua). XL 14 required (quest.h MIN_QUEST_LEVEL); alignment record 20 (MIN_QUEST_ALIGN); changed alignment is refused for good (quest.c is_pure / chat_with_leader). Verified again 2026-12-25 in quest.c: below XL14 the leader sends you home each visit (expulsion(FALSE)); a converted hero is banished and the leader never speaks to you again (pissed_off), so the quest stays closed.
- nemesis starts with the Bell of Opening (makemon.c:1378-1379); the Bell is created with 3 charges (mkobj.c:1048). Return portal only on the first quest level (quest.c). "nemesis carries an amulet of life saving" is wiki belief, not source-guaranteed; left out.
- Fort Ludios portal: Dlvl 11 up to just above Medusa, 1/3 chance per qualifying level, always in a vault (mklev.c:2647-2651). Level is non-diggable and noteleport (knox.lua). Gold: 60 squares, 600-900 each (Companion 2026-05-18). Croesus is not covetous.
- 2026-12-25: 5.0 randomizes temple donations (priest.c:630-660; suggested amount scales with peak level), so the old '400 x XL' rule was not repeated.
- Drawbridge tune: you must be adjacent to the bridge or its portcullis wall; the right tune toggles the bridge and records the achievement; wrong tunes give feedback only when adjacent and not Deaf; 'gears' = right note in place, 'tumblers' = right note misplaced (music.c:810-890).
- Medusa (monsters.h:2836): level 20, speed 12, flies and swims, resists stoning and poison, M3_WAITFORU. All four layouts generate her asleep, standing on the down stairs (medusa-1..4.lua); layouts 3 and 4 put downstairs and Medusa in one of several walled rooms. Her gaze needs: she can see you, you can see her, you are not Unaware (mhitu.c gazemu). Reflection kills her only if she can see you (mhitu.c:1722-1744). Mirror: sleeping Medusa "is too tired to look" (apply.c use_mirror).
- Dig down on Medusa's up-stair island works: only walls/rock flagged non-diggable resist (dig.c:225-245); level is not hardfloor. Falling into the Castle puts you in the west bank region (castle.lua teleport_region dir="down").
- 2026-05-19 (Companion): Perseus loot per layout: shield 75% in layouts 1/3/4 and 25% in 2; boots 25% (75% in 2); scimitar blessed +2 50%, sack 50%; shield cursed.
- 2026-05-18 (Companion): eel drown check uses the eel's tile; levitation or water walking does not save you once grabbed; layout 2 has electric eels, layout 4 has a kraken.
- Medusa corpse petrifies: flesh_petrifies includes PM_MEDUSA (mondata.h:203).
- Castle (castle.lua): arrival from above lands on the west bank (x 1-10), arrival from below on the east bank (x 69-79); drawbridge at the west; five trap doors on row 8 at x 40/44/48/52/55; wand chest in one of four corner towers, locked, with a potion of gain level; burned Elbereth and a cursed scroll of scare monster on its square. The wand of wishing is created with 1 charge (mkobj.c:1116); wresting works 1 zap in 121 once at 0 (zap.c zappable). Castle: no digging down (Can_dig_down fails on the bottom level), trap doors work and always lead to the Valley (trap.c:669, dig.c:812).
- 2026-05-18 (Companion): drawbridge passtune is 5 notes A-G with Mastermind feedback (music.c); wand of striking and force bolt destroy the bridge, wand of opening/knock opens, locking/wizard lock closes it (zap.c).
- Scroll of scare monster scares everything except the Wizard, lawful minions, Angels, Riders, humans (@), uniques, and shopkeepers or priests at home; Elbereth additionally fails against minotaurs, and everywhere in Gehennom and the endgame (monmove.c:241-305, teleport.c:62-70).
-->

Below Dlvl 10 the game changes from a place you explore to a place you cross. This chapter covers the stretch from the Big Room to the trap doors of the Castle: the Quest, which most people should do before they are ready for it, Medusa, the maze levels nobody warns you about, and the Castle itself. The data at the end say what kills characters here. It is mostly not Medusa.

### The Big Room is a place to cross

About two dungeons in five have a Big Room on Dlvl 10 to 12: one huge lit chamber, in one of thirteen shapes, with the stairs somewhere in it. In the cohort 737 games, 4.2%, ever entered one. Anything awake can see you from across the room, so the danger is the crowd, not any one monster. Walk to the stairs along a wall, fight in a corner if you must, and go. Nothing in it is worth a long stay.

### The Quest: go at XL 14, not before

The portal to the Quest is on Dlvl 11 to 16, always the level six or seven below the Oracle. When you first arrive there you get a faint telepathic message about a "...ic transporter", and that tells you which level it is. The portal is an ordinary hidden magic trap: it stays invisible until you search next to it or step on it.

Your quest leader will not let you into the quest below experience level 14. Each time you show up too weak, the leader sends you home with no penalty, so a failed visit costs only the walk. You also need an alignment record of at least 20 and the alignment you started with. If you have converted, even by a helm of opposite alignment, the leader banishes you and will never speak to you again. Don't try on strange helmets before the Quest.

Doing the Quest is not optional if you want to ascend. The Bell of Opening is the quest nemesis's starting possession, and nowhere else in the game supplies one. Your role's artifact, which lies under the nemesis, is the reward most people think of, but the Bell is the item the game cannot be won without. Pick up both. Several of the artifacts give magic resistance, the one protection you will miss most below the Castle: the Orb of Detection, the Magic Mirror of Merlin and the Platinum Yendorian Express Card when carried, and the Sceptre of Might, the Eyes of the Overworld and the Eye of the Aethiopica when wielded or worn.

Experience level 14 is slow to get legitimately in the middle game. The usual ways are wraith corpses, a blessed potion of gain level, or simply fighting your way there. A wraith left on a graveyard level leaves a corpse only about a third of the time, so lead it out before you kill it.

When should you go? My advice: before Medusa if you are XL 14 and have a way to deal with your nemesis, and otherwise after the Castle, when you have a wish to spend. The Quest is on the way up, not down, so doing it late costs only walking.

The quest is where character mistakes become fatal fast. The cohort has 88 deaths inside quest dungeons, and 21 of the games that killed Medusa and never reached Gehennom ended there. The named killers are the role nemeses: Master Kaen seven times, Lord Surtur four, Ashikaga Takauji four. Ten of the 88 died in lava, more than any nemesis managed. If the quest map you land on has lava, you need fire resistance or levitation before you need courage.

### Fort Ludios: skip it

The portal to Fort Ludios is in a closed vault somewhere between Dlvl 11 and the level above Medusa, one level in three, and the vault has no door. You have to dig or teleport out of a normal vault to see it at all, and the guard arrives if you linger. Inside are sixteen soldiers and a lieutenant, four dragons, eels in the moat, and Croesus, who hits hard. The level forbids ordinary teleportation and cannot be dug. The treasury holds 36,000 to 54,000 zorkmids, and none of it is needed to win. Six of the 24 cohort deaths in the Fort were Croesus. Leave it unless you want the gold and gems for their own sake.

### Medusa

Medusa is the first real examination. Her level is a map of water with her island somewhere in it. Her stairs are the only way down except for digging. She sits asleep on them in every layout, and she is level 20: weapon, claw, a bite with poison, and the gaze that kills. She flies and swims, so she can cross the water to get to you. She resists stoning, so a cockatrice corpse does not work. And do not eat her corpse; it petrifies like any cockatrice's.

You arrive by the up stairs on a small island at one edge. There are four layouts. In two of them the arrival island is a strip on the west and Medusa's walled building stands in the middle or on the east. The other two start you at the top centre or the east edge, with several walled rooms ahead, and Medusa and the stairs are in one of them. A rough picture of the first kind:

```
  arrival island            open water            Medusa's island
  +--------+        ~~~~~~~~~~~~~~~~~~~~~~~~~    +------------------+
  |  <     |        ~~~ eels, jellyfish ~~~~~    | walls, doors     |
  |        |        ~~~~~~~~~~~~~~~~~~~~~~~~~    |   Medusa on >    |
  +--------+        ~~~~~~~~~~~~~~~~~~~~~~~~~    +------------------+
   (A) dig down here and skip all of it
```

#### Option A: don't cross

You can dig down from the arrival island with a pick-axe or a wand of digging. The floor there is ordinary floor, the level lets you dig, and you fall to the Castle's west bank, the same side as the drawbridge. You skip Medusa, the eels, the Perseus statue, and her kill, which the achievement list counts. You also skip the downstairs, so a later climb back from Gehennom has to cross the water in the other direction, with the Amulet in your pack and no digging allowed up. That argues for crossing once and killing her, if you can. The cheap version is to take what you came for, then dig.

#### Option B: cross and kill her

**Crossing the water.** In rough order of preference:

- **Levitation.** A ring, boots, potion or spell. The ring is the best, since you can take it off at will.
- **Water walking boots.**
- **A wand of cold.** Zap across the water to freeze a path. You may slip on the ice, and fire melts it again.
- **A scroll of earth.** The boulders drop into the water and fill it. An unconfused, uncursed scroll also drops one on you; a hard hat limits that to 2 damage.
- **Polymorph** into something that flies or swims, if you can control it.
- **Jumping**, for a narrow gap.

Levitation and water walking do not protect you from eels. A giant eel in the adjacent water can wrap you, and the drowning check uses the eel's square, not yours. Once it has you, being airborne does not help. Three things do: an oilskin cloak or greased armor (the eel slips off; grease wears away, oilskin doesn't), magical breathing, and killing the eel first. Kill them at range from solid ground. One layout has six electric eels in place of giant ones, and the fourth has a kraken. The cohort shows how often this goes wrong: of the 233 deaths in the main dungeon on Dlvl 21 and deeper, 26 were drownings.

**The gaze.** Your options:

- **Reflection**, from an amulet, a shield, or silver dragon scale mail. Her gaze bounces back and kills her if she can see you. If you are invisible and she cannot see you, it doesn't. This is the clean answer.
- **A blindfold or towel**, worn before she is in line of sight. You then need telepathy to fight her, which means you want the helm of telepathy or the intrinsic from a floating eye. Blind exploring of the island is miserable.
- **A mirror**, applied toward her when she is awake and in a straight line. A sleeping Medusa is "too tired to look" and nothing happens; wake her first.
- **A wand of death or a finger of death spell** while she is still asleep, so she never gets a turn.

The gaze only works if you can see her and are conscious. That is why a blindfold works.

**Perseus.** One statue on or near her island is named Perseus. Break it with force bolt, striking or a pick-axe. The contents are random: a cursed shield of reflection, a pair of levitation boots, a blessed +2 scimitar, a sack. The shield is 75% in three layouts and 25% in the other (where the boots are 75% instead). Uncurse the shield before you rely on it, and don't count on it. Carrying your own reflection from Sokoban is the plan; Perseus is the backup.

### The levels below Medusa are mazes

Between Medusa and the Castle there are anywhere from none to three more levels. Four out of five of them are mazes, not rooms and corridors. Each maze has up to two minotaurs, seven to eleven other random monsters, and traps in the passages. The minotaur is level 15 and fast, and it hits three times a turn for up to 30, 30 and 16.

Elbereth does not stop a minotaur. A scroll of scare monster does: it scares everything that isn't the Wizard, an Angel, a Rider, a lawful minion, a human or a unique, and it works in Gehennom and on every plane, where engraved Elbereth is ignored. Standing on one in a maze corridor is a proper refuge. Don't pick it up more than once: a scroll picked up a second time falls to dust. Otherwise, wands of sleep, digging down, and an escape item are your answers. The cohort agrees: minotaurs killed 29 of the 233 characters who died in the main dungeon on Dlvl 21 and deeper, the largest single cause, ahead of Medusa herself with 15.

If you dig down you skip all of this. A wand of digging has four to eight charges and a pick-axe is free. That is a good reason to carry both.

### The Castle

The last level of the Dungeons is a fortress inside a moat. You arrive on the west bank, outside the water, with the drawbridge ahead. Inside are barracks of soldiers, four dragon-guarded storerooms (armor, weapons, gems, food), a throne room full of court monsters, and the prize, a wand of wishing in a chest in one of the four corner towers. There is no way to dig down on this level and no down stair. The five trap doors in the hall beyond the throne room are the only exits, and every one of them drops you into the Valley of the Dead.

**Opening the drawbridge.** Four ways:

- **Play the passtune.** Any tonal instrument works: wooden or magic flute, tooled, frost or fire horn, bugle, harp. The tune is five notes from A to G, chosen per game. Each attempt tells you how many notes are right and how many are right but misplaced, like Mastermind. You must be next to the bridge or its gate for the tune to work or for the game to give hints, but not on the span or in the gateway. 251 cohort games opened the bridge with the tune, and 200 of those went on to Gehennom.
- **A wand of opening**, or the knock spell.
- **A wand of striking or force bolt** destroys the bridge. Then you need another way across, and the tune stops working.
- **Cross the moat** by levitation or water walking, and walk in through the back door.

Standing on the span when it moves can crush you. Twelve of the 233 deep main-dungeon deaths were drawbridges. Stand back and watch it.

**What is inside.** The soldiers are numerous; fight them in a corridor or let conflict do the work. Their equipment is decent. The throne room's court is random high-level monsters. Sitting on that throne is a gamble you can skip. The corner towers are the point.

**The wand of wishing.** The chest is locked, in one of the four corner towers, and sits on a square with a burned Elbereth and a cursed scroll of scare monster that stops food-eating monsters from disturbing it. Don't pick the scroll up; it turns to dust. Open the chest with a key, a wand of opening, or by force. Monsters cannot unlock chests, so you can leave it and come back. Inside are the wand and a potion of gain level. A potion of object detection shows which tower; otherwise look in all four.

The wand has one charge. After it reads 0:0 you can still wrest one more wish: each zap has a 1 in 121 chance of working, and you may zap as often as you like until it does. Write your wishlist before you go in. A short one: gray dragon scale mail or a cloak of magic resistance if you lack it, silver dragon scale mail or an amulet of reflection if you lack it, then speed boots, gauntlets of power, and charges for the escape items you are missing.

**Before you drop.** Check the list. Magic resistance, because Orcus and other spellcasters below can cast the touch of death. Reflection. Fire resistance. Poison resistance. Free action. A way to dig, a unicorn horn, a lot of food, holy water, scrolls of teleportation and remove curse. Your quest artifact. Gehennom has no prayer, and nothing you leave in the Castle will reach you below.

**Coming back.** Arriving from the Valley puts you on the east side of the fort, and the trap doors are in the corridor just inside its east door. Walk that corridor on the squares you know are clear.

### What kills you at these depths

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 234" role="img" aria-label="What kills you on Dlvl 13-24" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >What kills you on Dlvl 13-24</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">share of the 507 deaths on those levels</text><text x="122.0" y="67.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >rock troll</text><rect x="130" y="56" width="145.2" height="16" fill="#6b2c2c" rx="2"/><text x="281.2" y="67.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >4.5%</text><text x="122.0" y="88.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >cockatrice</text><rect x="130" y="77" width="126.2" height="16" fill="#6b2c2c" rx="2"/><text x="262.2" y="88.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.9%</text><text x="122.0" y="109.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >lieutenant</text><rect x="130" y="98" width="107.3" height="16" fill="#6b2c2c" rx="2"/><text x="243.3" y="109.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3.4%</text><text x="122.0" y="130.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >winged gargoyle</text><rect x="130" y="119" width="88.4" height="16" fill="#6b2c2c" rx="2"/><text x="224.4" y="130.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.8%</text><text x="122.0" y="151.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >displacer beast</text><rect x="130" y="140" width="82.1" height="16" fill="#6b2c2c" rx="2"/><text x="218.1" y="151.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.6%</text><text x="122.0" y="172.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >pool of water by a giant eel</text><rect x="130" y="161" width="75.7" height="16" fill="#6b2c2c" rx="2"/><text x="211.7" y="172.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.4%</text><text x="122.0" y="193.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >troll</text><rect x="130" y="182" width="69.4" height="16" fill="#6b2c2c" rx="2"/><text x="205.4" y="193.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.2%</text><text x="122.0" y="214.5" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >captain</text><rect x="130" y="203" width="63.1" height="16" fill="#6b2c2c" rx="2"/><text x="199.1" y="214.5" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >2.0%</text></svg>
```
*The top killers on Dlvl 13 to 24, as a share of 507 deaths in the cohort.*

The figure is spread thin: rock trolls, cockatrices, lieutenants, winged gargoyles, displacer beasts and eels, with no killer above 5%. Deeper than that the pattern sharpens. Of the 233 characters who died in the main dungeon on Dlvl 21 and deeper:

| Cause | Deaths |
|---|---|
| Minotaurs | 29 |
| Drowning (eels, kraken) | 26 |
| Petrification (cockatrices, soldiers' corpses, other) | 21 |
| Medusa | 15 |
| Drawbridge crushing | 12 |
| Mind flayers ("brainlessness") | 4 |
| Everything else, mostly winged gargoyles, Olog-hai, trolls, soldiers, displacer beasts, titans | 126 |

Each of these has a known answer. Drowning needs the oilskin or the ranged kill. Petrification needs a lizard or acidic corpse in the pack and no melee with a cockatrice without gloves. A mind flayer needs killing before it is adjacent.

Sixteen of the 233 are in "everything else" because they choked on a snack, a ration or a wraith corpse. Stop eating when the game says you are satiated.

Overall, the characters who make it past the Castle are the ones who did not need Medusa to be hard. Of the 696 who killed her, 565 went on to Gehennom, 81%. Of the 131 who did not, 108 died in the Dungeons of Doom and 21 in the Quest. Kill her carefully, then dig down past the mazes, and arrive at the Castle with full hit points, ready for [Gehennom](#gehennom).

## Gehennom
<!-- audit
2026-12-25 (checked against the 5.0 source; Companion audit lines carried over where used):
- Gehennom has 20 to 24 levels (dungeon.lua, base 20 range 5): Valley first, Sanctum last, the vibrating-square level second to last (Invocation_lev, dungeon.c:2017). Special level ranges within Gehennom: Asmodeus 2-7, Juiblex 4-7, Baalzebub 6-9, Orcus 10-15, wizard1 11-16 with wizard2 and wizard3 the next two levels, fakewiz1 and fakewiz2 in the four levels above the invocation level (base -6 range 4), Vlad's Tower branch on Gehennom level 9-13 (dungeon.lua).
- 2026-05-18 (Companion): Valley of the Dead has noteleport + nommap + non-diggable walls; 2026-12-25: it is also hardfloor (valley.lua:10): you cannot dig down there. wizard1/2/3, tower1-3 (Vlad), sanctum and the Elemental Planes are hardfloor too; the invocation level cannot be dug (Can_dig_down, dungeon.c:1649). Asmodeus, Baalzebub, Juiblex, Orcus and the fake wizard levels are not hardfloor.
- Valley layout (valley.lua): arrival region lower right (58-72, 9-18); temple of Moloch at far left (1-5, 6-14); down stairs top left (1,1); three graveyards.
- Elbereth is ignored in Gehennom and in the endgame; scare monster scroll still works (monmove.c:241-305, teleport.c:62-70). 2026-05-19 (Companion): onscary returns FALSE for Inhell || In_endgame.
- 2026-12-03 (Companion): Gehennom prayer: "can't help you" then angrygods unless rnl(record)==0 (pray.c:2307-2313); dropped potions on hot Gehennom floors boil 50% (30% blessed), oil immune (do.c:318-346); teleport blocked on any Gehennom level where a demon lord or prince is present, including a follower (teleport.c:21-35); fire trap without fire resistance lowers max HP (trap.c dofiretrap).
- 2026-07-30 (Companion): only Asmodeus/Baalzebub/Juiblex/Orcus have their own levels; Yeenoghu and Demogorgon are G_NOGEN (monsters.h:3130 for Demogorgon). Orcus speed 9 (monsters.h:3079). 2026-12-25: demons gate in other demons (minion.c msummon): an ordinary demon sometimes brings a demon lord (1 in 20) and a lord sometimes a prince (1 in 50); this is how Demogorgon and Yeenoghu show up.
- 2026-05-19 (Companion): Asmodeus carries wands of cold and fire (makemon.c:804-807); Baalzebub bites for poison Str drain and gazes to stun; his lair is beetle-shaped; Orcus drops a magic lamp or a magic marker 50/50 (orcus.lua:107-111); Orcus is created with a wand of death (makemon.c:506-507); his touch of death is a spell, stopped only by magic resistance. Juiblex: speed 3, engulf for disease 4d10, acid spit 3d6 (monsters.h:3055).
- Bribery (minion.c:demon_talk, makemon.c:1397-1401): only Geryon, Dispater, Baalzebub and Asmodeus (MS_BRIBE). They are created peaceful and invisible. Demand = cash x (20..100 + 20 if in own lair)% , halved for a hero of the same alignment sign (lawful princes); a paid prince vanishes from the game (mongone); an underpaid one may still leave if rnd(5*Cha) exceeds the shortfall; otherwise he turns hostile. Wielding Excalibur or Demonbane makes princes hostile (2026-12-03 Companion).
- Down stairs are inside the lairs of Asmodeus (13,7; walls 0-20 x 0-11 non-diggable), Baalzebub (44,6; walls 0-47 x 0-12 non-diggable) and under Orcus (33,15) (asmodeus.lua, baalz.lua, orcus.lua). Juiblex: stairs down on the west edge, up on the east (juiblex.lua:60-61). Asmodeus and Baalzebub lairs have sleeping-gas and anti-magic traps.
- Vlad's Tower (tower1-3.lua): hardfloor, noteleport, non-diggable; entered by the branch stairs at the bottom (tower3), Vlad at the top with 3 vampires and 3 vampire ladies in niches. Candelabrum is Vlad's starting item (makemon.c:1353). Two chests in the niches hold 4-8 wax candles and 4-8 tallow candles (tower1.lua:63-71). Vlad: level 28, speed 26, weapon 2d10 and a level-draining bite (monsters.h:2313).
- Vlad's throne (sit.c:236-353): one sit in three triggers (rnd(6) > 4), then 1 of 13: 1-4 wish (and the throne disintegrates), 5 level drain, 6 grease everything and glib hands 100-200 turns, 7 lose an intrinsic, 8 level-teleport to the vibrating-square level (not if you carry the Amulet), 9 three demons, 10 confused blessed remove curse, 11 polymorph, 12 acid rnd(80) (rnd(16) resistant), 13 attribute shuffle. 2026-05-19 (Companion): so about 4/39 per sit is a wish.
- Wizard's tower (wizard1-3.lua, fakewiz1/2.lua): the three tower levels are consecutive; wizard1 is the shallowest and holds the Wizard (asleep on the Book, with a hell hound and a vampire lord) on an island inside a moat of krakens, giant eels and piranhas; wizard3 is the deepest and holds the portal to fakewiz1. fakewiz1 has the portal in a closet at (4,4) with a lich, a vampire lord and a kraken; fakewiz2 has the same closet with a random amulet and no portal. Every wizard level is noteleport and hardfloor. The tower interior is non-diggable and non-passwall.
- 2026-12-05 (Companion): after the Wizard is first killed (or the invocation happens first), udemigod is set; intervene() fires every 50-249 turns: nervous (2 in 6), curse items, aggravate, nasty monsters, resurrect the Wizard (wizard.c:785-821, allmain.c:363-368); random generation rate doubles to 1/25 in Gehennom (allmain.c:160); prayer timeout grows. The invocation shortens the first wait to d(2,6) turns (spell.c:293-297).
- Bell: created with 3 charges (mkobj.c:1048); every ring spends one; a Bell with no charge "makes no sound" on the vibrating square (apply.c:1203-1217). Lighting the Candelabrum anywhere but the vibrating square halves each candle's remaining life (apply.c:1366-1371).
- 2026-05-19 (Companion): blessed scroll of genocide on L removes all four lich kinds; the Wizard is not an L.
-->

Gehennom is a very long maze with a few fixed rooms. You will not explore it. You need three things from it (the Candelabrum, the Book, and the way to the Amulet), plus enough survival kit to walk past everything else. This chapter is the routing: what is different, which levels need what, and in what order the objectives fall.

### What changes when you go down

**Prayer is gone.** Your god cannot help you in Gehennom, and praying is more likely to anger them than not. Hit points, hunger, and curses are now yours to deal with from your pack. This is what the Castle shopping list is for.

**Elbereth is gone.** Engraved Elbereth does nothing here, or on the Elemental Planes and Astral. A scroll of scare monster still works everywhere, against everything except the Wizard, Angels, Riders, lawful minions, humans, and uniques. If you have a spare one, standing on it in a maze corridor is the one rest-and-recover place Gehennom gives you. Pick it up once; the second time it turns to dust.

**Teleportation is unreliable.** The Valley, the Wizard's levels and the Sanctum forbid it outright. On the other levels it fails while a demon lord or prince is present, including one that followed you down the stairs.

**The floor is hot.** A potion you drop or throw onto Gehennom ground has about an even chance of boiling away (a blessed one about a one in three; oil doesn't). Keep potions in a bag.

**Fire and lava.** Fire traps are everywhere, and each one without fire resistance also lowers your maximum HP. Lava kills: molten lava was the single most common cause of death in the cohort among characters who died in Gehennom proper, 12 of 111. A wand of cold turns lava to ground. Levitation gets you across. Fire resistance alone only gives you a few turns to climb out.

**Mazes, and a map that won't help.** Nearly every level is a maze with a minotaur or two, and the walls are diggable except where noted. A pick-axe or wand of digging is how you move: dig sideways toward the stairs and dig down where the floor allows. It does not allow it in the Valley, in the three Wizard's Tower levels, in Vlad's Tower, on the level above the Sanctum, or in the Sanctum. Everywhere else in Gehennom you can dig down from the arrival stairs. That includes the lairs of Asmodeus, Baalzebub, Juiblex and Orcus, which are therefore skippable.

**Demons summon demons.** Any demon you fight may gate in another one. The gates sometimes bring a demon lord. Demogorgon and Yeenoghu never appear on their own, only this way; between them they killed 11 cohort characters below the Castle. If a marilith or horned devil is hitting you, don't stand and trade blows.

### Getting down quickly

You have three ways to go down a maze level without finding its stairs.

- **Dig down** with a wand of digging or a pick-axe, on any level except the ones listed above.
- **Level teleport**, if you can control it. Read a confused scroll of teleportation, or step on a level teleporter, while wearing a ring of teleport control, and name your depth. From the Castle, any depth below the bottom sends you to the Valley. In Gehennom you may name any level you like, but the game will not put you in the Sanctum before the invocation: it puts you on the level above, the one with the vibrating square. That is a good price for one scroll. Without control, a random level teleport sends you only a few levels from where you stand and is as likely to send you up.
- **A trap door or hole**, which you can't plan on but should not fear. Anything that moves you down is a gift here.

You cannot teleport at all on the Valley, the three Wizard levels, or the Sanctum, and not on any level where a demon lord or prince is awake and with you. Level teleport is a different matter, and none of those levels blocks it.

### The Valley

You arrive on the lower right of a level with three graveyards. The down stair is in the top left corner, and the permanent temple of Moloch sits on the left edge below it. You cross the whole map. You can't teleport, magic mapping fails, and you can't dig down. The walls resist digging too. So you walk, past the undead in the graveyards.

Don't enter the temple to pray or offer. It belongs to Moloch, not to your god. The priest is peaceful, and there is nothing here you need.

### Choose your order

The three objectives, and the dependencies:

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 368" role="img" aria-label="What the invocation needs, and where it comes from" style="display:block;margin:1.2em auto;max-width:900px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="450.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >What the invocation needs, and where it comes from</text><text x="450.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">the Bell, Candelabrum and Book can be fetched in any order</text><defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6b6358"/></marker></defs><path d="M133.0 85.0 C150.0 85.0 150.0 85.0 167.0 85.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M133.0 155.0 C150.0 155.0 150.0 155.0 167.0 155.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M133.0 225.0 C150.0 225.0 150.0 155.0 167.0 155.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M133.0 295.0 C150.0 295.0 150.0 295.0 167.0 295.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M283.0 85.0 C300.0 85.0 300.0 225.0 317.0 225.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M283.0 155.0 C300.0 155.0 300.0 225.0 317.0 225.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M283.0 295.0 C300.0 295.0 300.0 225.0 317.0 225.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M433.0 225.0 C450.0 225.0 450.0 225.0 467.0 225.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M583.0 225.0 C600.0 225.0 600.0 225.0 617.0 225.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M733.0 225.0 C750.0 225.0 750.0 225.0 767.0 225.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><rect x="17.0" y="62" width="116" height="46" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="75.0" y="82.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Quest</text><text x="75.0" y="96.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >nemesis</text><rect x="17.0" y="132" width="116" height="46" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="75.0" y="152.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Vlad the Impaler</text><text x="75.0" y="166.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(his tower)</text><rect x="17.0" y="202" width="116" height="46" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="75.0" y="222.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Seven candles</text><text x="75.0" y="236.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(chests in tower)</text><rect x="17.0" y="272" width="116" height="46" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="75.0" y="292.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Wizard of Yendor</text><text x="75.0" y="306.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >(his tower)</text><rect x="167.0" y="62" width="116" height="46" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="225.0" y="82.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Bell of</text><text x="225.0" y="96.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Opening</text><rect x="167.0" y="132" width="116" height="46" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="225.0" y="152.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Candelabrum</text><text x="225.0" y="166.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >of Invocation</text><rect x="167.0" y="272" width="116" height="46" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="225.0" y="292.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Book of</text><text x="225.0" y="306.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >the Dead</text><rect x="317.0" y="202" width="116" height="46" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="375.0" y="215.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Invocation</text><text x="375.0" y="229.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >on the</text><text x="375.0" y="243.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >vibrating square</text><rect x="467.0" y="202" width="116" height="46" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="525.0" y="222.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Moloch's</text><text x="525.0" y="236.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Sanctum</text><rect x="617.0" y="202" width="116" height="46" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="675.0" y="222.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Amulet of</text><text x="675.0" y="236.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Yendor</text><rect x="767.0" y="202" width="116" height="46" rx="5" fill="#6b2c2c" stroke="#6b2c2c" stroke-width="1.4"/><text x="825.0" y="222.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >Astral Plane</text><text x="825.0" y="236.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >altar</text><text x="450.0" y="362.0" font-size="12" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">The Bell is the only item that must be fetched before Gehennom (from the Quest).</text></svg>
```
*What the invocation needs. Only the Bell comes from the main dungeon.*

The Bell you already have from the Quest. In the cohort, 543 of the 575 who entered Gehennom had it. That left 32 who went down without it and would have had to climb back. Of those 575, 457 got the Candelabrum, 427 the Book, 420 performed the invocation, and 335 ascended.

**The order I recommend: Vlad, then the Wizard, then the square.** Vlad's Tower branches off a Gehennom level between the ninth and thirteenth, and the Wizard's three levels begin between the eleventh and sixteenth, so Vlad usually comes first on the way down. The reason to do them in this order is practical. Vlad's tower gives you the candles (see below) and, if you want it, a wish, and nothing in it chases you afterwards. The Wizard, once killed, starts a clock that harasses you for the rest of the game. Get the Book last. Don't go down without the Bell. Of the 155 characters who entered Gehennom and never invoked, 30 died back in the Dungeons of Doom and 8 in the Quest. Among entrants who never performed the invocation, 86 had only the Bell, 30 had the Candelabrum but not the Book, and 7 had the Book and still did not finish. The Wizard's levels are where many characters with the Candelabrum stop.

### Vlad's Tower

The tower is an upward branch: find a second up staircase on one Gehennom level and climb three floors. The tower forbids teleporting, cannot be dug into or out of, and its floors are solid. You fight up the stairs.

The bottom floor has a dragon and eight other monsters. The top floor holds Vlad the Impaler, a vampire lord with level 28, speed 26, a heavy weapon and a bite that drains levels, plus six more vampires in the surrounding niches. Vlad starts with the Candelabrum. Take it from his body. Bring something that stops level drain, or enough levels to spare, and kill him in the doorway of the room where he can only come at you one at a time. Eight cohort characters died in the tower.

The niche chests hold the seven candles: one has four to eight wax candles and another four to eight tallow, so the tower alone supplies enough. Take them all. The Candelabrum takes seven. Don't light it anywhere but on the vibrating square: each time you light it elsewhere the candles lose half their remaining life. (Izchak's shop in Minetown is the usual earlier source.)

**The throne.** The top room has a throne that disintegrates only after it grants a wish. One sit in three does anything; when it does, one of thirteen things happens. Four of the thirteen are a wish, after which the throne turns to rubble. The other nine are bad: a permanent level drain; grease on everything you carry and slippery hands for 100 to 200 turns; loss of an intrinsic; three demons; a confused remove curse; a forced polymorph; acid for up to 80 damage; a stat shuffle; or a level teleport to the vibrating-square level, which can be a free ride or a stranding. The odds work out to roughly one wish in ten sits. Sit at full HP, with acid resistance if you have it, and expect about two of the bad results before the wish. If you have no use for another wish, leave it; it will wait.

### The Wizard's Tower

Three consecutive Gehennom levels each carry a piece of the tower in the middle of a maze. All three forbid teleporting and digging down, so on each you walk through the maze to the stairs. You do not enter the tower by walking in. The entrance is a magic portal on one of the two "fake wizard" levels, which lie a few levels above the invocation level. Each is a small copy of the Wizard's island set in a maze: a ring of water with a kraken in it, and a walled cell in the middle holding a lich and a vampire lord. The portal is under the lich on one of them. The other has a random amulet in the same spot and no portal. Cross the water, kill the occupants, and step on the portal. You arrive at the bottom of the real tower, on the deepest of the three wizard levels, and climb inside to the top.

At the top the Wizard of Yendor sleeps on the Book of the Dead, with a hell hound and a vampire lord beside him, on an island in a moat holding krakens, giant eels and piranhas. You need a way across: levitation, water walking, or freezing the water. Kill him there. He regenerates, and he will come back. His spells include the touch of death, so you want magic resistance on, and his claw steals the Amulet if you are carrying it, which for now you are not.

Killing him the first time, or performing the invocation first, starts the clock. From then on every 50 to 250 turns something happens: he curses your gear, wakes the level, sends nasty monsters, or returns himself. Random monsters appear twice as often. Prayer, where you can use it, makes the next wait longer. You can't stop this. You can stop it from mattering by having the rest of the kit ready first, which is the reason for the order above.

### A route that works

Here is the sequence the order above produces, with the places that need stairs marked.

1. Step on a Castle trap door. You land in the Valley, lower right. Walk to the top-left stairs.
2. On each maze level below, dig down at once. A scroll of magic mapping works on every Gehennom level except the Valley and the Sanctum, and is the quick way to find the stairs on the levels where you can't dig.
3. Somewhere between the ninth and thirteenth levels of Gehennom one level has a second up staircase. That is Vlad. Go up, kill him, take the Candelabrum and candles, come back down.
4. Keep digging until you reach the three wizard levels, where the floor refuses you. Take the stairs through each. On the way, a fake wizard level appears a few levels above the invocation level. Cross its moat for the portal, and go through.
5. Climb the tower, cross the Wizard's moat, kill him, take the Book. The clock is now running. Go back to the portal and leave.
6. Dig or walk down to the level above the Sanctum, and find the square.

Anything that takes you down faster, such as a trap door, is welcome. Anything that makes you stop to fight is not.

### The four lairs

All four are skippable if you can dig down. If you need to go through (say you are mapping for the stairs), here is what each is.

**Juiblex's swamp.** He has speed 3 and engulfs you for disease damage of 4d10, plus an acid spit. A slow creature is easy to avoid. Use ranged attacks. The up stair is on the east edge and the down stair on the west, with the swamp between them. Giant mimics pose as fountains.

**Asmodeus.** Fire, cold and poison resistant, wands of cold and fire in his pack, and cold spells. His down stair is inside a walled lair that you cannot dig into, with sleeping gas and anti-magic traps. Dig down outside it instead.

**Baalzebub.** A poisonous bite that drains Strength and a stunning gaze, in a beetle-shaped maze, with the down stair in his chamber and the same traps. Dig down outside it.

**Orcus.** He carries a wand of death and his spells include the touch of death. Reflection answers the wand and magic resistance answers the touch, and you need both. The down stair sits under him. The abandoned town around him is full of random loot and an honour guard of liches, vampires and ghouls. One of a magic lamp or a magic marker is on the level, 50-50. A marker is a lot of wishes' worth of scrolls; a lamp can be wished on. It is worth a careful look if you are already there with the right resistances and a way to leave.

**Bribery.** Asmodeus and Baalzebub are two of four princes (with Geryon and Dispater) who can be paid. They come to you peaceful and invisible and ask for a share of the gold you carry in the open. Pay it and the prince vanishes for good. Pay too little and you may still get off; refuse or have nothing and he fights. Most of your gold should be in a bag with a little outside. Never have Excalibur or Demonbane wielded when a prince arrives; it makes them hostile on sight.

### What to bring

You packed it at the Castle: magic resistance, reflection, fire and poison resistance, free action, something to dig with, a unicorn horn, food for a long time (there is no prayer to fix hunger), holy water, remove curse, and a scroll or two of scare monster. Add one thing the Castle list lacks: a way to cross water and lava, because the Wizard's moat, the Valley and several mazes want it.

Where the cohort died in Gehennom proper (111 deaths) is a plain list. Lava 12. Cockatrice corpses 10, the same self-inflicted death as anywhere else in the game. Demogorgon 6 and Yeenoghu 5, both from gating. Jabberwocks 5, the Wizard 4, Orcus 4, Asmodeus 4, minotaurs 4. Seventeen of the 155 who entered and never invoked simply quit.

### The level above the Sanctum

The second-to-last level of Gehennom is the one you want to find. It has an up stair and no down stair. You can't dig down on it. Somewhere in its maze, at least 11 squares from the stairs and not in line with them, is the vibrating square. It is a hidden trap, and it shows as a trap once found: step on it and you "feel a strange vibration". If you have magic mapping, use it for the maze. Read gold detection while confused to reveal the square directly. Otherwise walk the maze; you will find it.

The Candelabrum, Bell and Book are used on that square. [The next chapter](#the-invocation-and-the-planes) picks it up there.

## The invocation and the Planes
<!-- audit
2026-12-25 (checked against the 5.0 source; Companion audit lines carried over where used):
- Invocation (spell.c:231-310 deadbook): you must stand on the vibrating square and not on stairs (invocation_pos); the Book must not be cursed; you must carry the Bell and the Candelabrum (u.uhave.bell, u.uhave.menorah); the Candelabrum must have exactly 7 candles and be lit; the Bell must have been rung within the last 4 turns, (moves - age) < 5; Bell and Candelabrum must be uncursed; any other situation: "a feeling that something is amiss" and the dead are raised (1 in 3 a master lich or nalfeshnee, plus undead around you; spell.c:296-318). Reading the Book has no delay (objects.h: oc_delay 0).
- Bell of Opening: 3 charges at creation (mkobj.c:1048); every ring spends one (apply.c:1203-1255), and with no charge on the square it "makes no sound"; a charged ring on the square: "unsettling shrill sound" and the age is set. A cursed Bell summons undead.
- Candelabrum: lighting it anywhere but the square halves each candle's remaining life (apply.c:1366-1371).
- On success: mkinvokearea (mklev.c:2410-2600): "The floor shakes violently under you!", walls within 6 squares crumble, ring 1 (the 8 squares around you) becomes room with fire traps, rings 2-3 room, rings 4-5 moat (two squares wide), ring 6 room; a down stair appears under you; u.uevent.invoked set, achievement recorded; udemigod set and the Wizard clock shortened to d(2,6) turns (spell.c:290-295).
- Sanctum (sanctum.lua): noteleport, hardfloor, nommap, non-diggable; nine hostile aligned clerics, five demons (horned devil, barbed devil, erinys, marilith, nalfeshnee), liches and vampires; a ring of fire traps around the temple building; invisible barrier between east and west halves. The high priest carries the Amulet (priest.c:260-263). Offering the Amulet on Moloch's own altar: Moloch "mercilessly snuffs out your life" (pray.c:1544-1555).
- 2026-05-21 (Companion): bones convert a real Amulet to a fake; a wished-for Amulet is a fake; only the real one is accepted on the Astral altar (end.c:1413-1414).
- Real Amulet needed to climb out the top: from Dlvl 1 the up stair takes the real-Amulet bearer to the Plane of Earth (do.c:1503-1510); without it climbing out is done(ESCAPED) (dungeon.c:1527-1531). "(with a fake Amulet)" is the death-reason suffix for that case (end.c:1413).
- 2026-05-19 (Companion): Amulet pickup wish fires on the next moveloop iteration once (allmain.c:446-451); Mysterious Force: Gehennom only, never on the bottom 4 levels, trigger 1 in (4 + times fired), odds 3 + alignment, same-level outcome 1/4 L, 1/3 N, 1/2 C (do.c:1541-1565); level teleport blocked while carrying the Amulet (teleport.c:1185-1189). Verified again 2026-12-25.
- 2026-12-05 (Companion): casters carrying the Amulet pay rnd(2*energy) extra Pw per cast attempt (spell.c:1299-1311).
- Planes (earth.lua, air.lua, fire.lua, water.lua): you arrive on Earth at (69,16) with an Elvenking and a minotaur; Earth exit portal anywhere but the arrival corner; Air: arrive x 1-24, portal x 57-78; Fire: arrive (71,16), portal anywhere outside the SE corner; Water: arrive x 0-25, portal x 51-75 inside an air bubble; Astral: arrive bottom centre x 29 or 45, y 15. The new plane has no portal back: only the exit portal is placed. Entering the endgame is one-way (do.c:1640 cant_go_back). All planes: noteleport, hardfloor; Earth, Fire, Water shortsighted.
- 2026-05-19 and 2026-05-31 (Companion): Plane of Water drowning honors life saving; Breathless prevents it; self-zapped teleportation prints "A mysterious force prevents you from teleporting!"; Plane of Earth arrival cavern holds an Elvenking and a minotaur (earth.lua:55-56); farlook on an Astral altar reveals alignment only when adjacent (pager.c:744-754). Companion 2026-12-03: Elvenking has a guaranteed pick-axe, the minotaur a wand of digging; air storms and clouds (timeout.c:1852-1888); the `;` class genocide needs a blessed scroll (read.c do_class_genocide).
- Astral (astral.lua): three temples (west 7,9; centre-top 37,5; east 67,9) with altars of random alignment; every temple has a priest of its alignment, peaceful until offended (priest.c:253); each court holds six aligned clerics and six Angels of mixed alignment, the cross-aligned ones hostile; the three Riders are placed hostile near the temples; the walls are non-diggable and non-passwall. Entering a temple prints "a sense of peace" if its priest is coaligned and you are in good standing, "a forbidding feeling" otherwise (priest.c:470-492).
- Wrong altar: adjalign(-99), "Fortunately, ... permits you to live", done(ESCAPED), recorded as "escaped (in celestial disgrace)" (pray.c:1566-1575, end.c:1411). The Amulet is consumed before the alignment test (pray.c:1535-1540).
- Riders: Death LVL 30 speed 12 MR 100, two touches 8d8 AD_DETH (monsters.h:3144); AD_DETH on the hero: rn2(20) 17-19 touch of death unless magic resistance (then it falls through to drain), 5-16 permanent HP drain, 0-4 nothing (uhitm.c:3837-3873). Scare monster and Elbereth do not affect Riders (monmove.c:249-253). Companion 2026-07-30: Famine/Pestilence downgrade the second attack to a stun if the first landed that turn; eating a Rider corpse is fatal; wand of death heals Death; prayer works on Astral (pray.c:2265, 2307).
- Priests/Angels on Astral killed 11 cohort characters carrying the Amulet; the three wrong-altar offerings are "escaped (in celestial disgrace)" in the xlogfile.
-->

Of the 407 cohort games that took the Amulet from the high priest, 335 ascended. That is 82%. The other 72 fell in four places: to a Rider on the Astral Plane, to something else on the Astral Plane, on the elemental planes, and on the climb out. This chapter is the ritual first, then those four, in the order you meet them.

### The invocation

You stand on the vibrating square with the Bell, the Candelabrum and the Book. For the invocation to work, all of the following must be true:

- You are on the vibrating square, and the square is not under a staircase.
- The Candelabrum has seven candles on it, and is lit.
- You have rung the Bell on the square within the last few turns (the game allows four).
- None of the three is cursed. A cursed Book reads as scrambled and does nothing; a cursed Bell or Candelabrum makes the invocation fail with a message and nothing else.
- You carry all three.

Do it in that order: light the Candelabrum, ring the Bell, read the Book. Reading the Book takes no time, so the four-turn window is wide. If one of the conditions is wrong, the game tells you something is amiss and you have **raised the dead**: sometimes a master lich or a nalfeshnee, plus undead around you. Do not practise.

Two limits are easy to forget. The Bell has three charges, and every ring uses one, anywhere, so don't ring it for fun. A Bell with no charge makes no sound on the square. A scroll of charging puts charges back, up to five. Light the Candelabrum on the square, not before: each time it is lit elsewhere the candles lose half their remaining life.

When it works, the floor shakes, the maze walls near you crumble, and a stair leading down appears under your feet. The area it clears is worth reading: the eight squares around you become fire traps, then two rings of clear floor, then **a moat two squares wide**, then more floor. You will cross all of that again on the way up, carrying the Amulet. Have a plan for the water before you read the Book, not after: levitation, water walking, or ice. Fire resistance covers the ring of traps.

The invocation also starts the Wizard's harassment clock if his death has not already, and shortens its first wait to a couple of dozen turns at most. Expect the first interruption soon after you descend.

### The Sanctum

You arrive on the east side of a level with no map and no teleportation. The temple of Moloch is on the west side of an invisible barrier, enclosed in a building ringed by fire traps, and the door into it is secret. The level holds nine hostile priests of Moloch, five named demon kinds (a horned devil, a barbed devil, an erinys, a marilith, a nalfeshnee), liches and vampires. It is the busiest level in the game, and nothing you have used so far makes it quiet: Elbereth is ignored, you can't dig, and you can't teleport. The cohort lost 13 characters who performed the invocation and never lifted the Amulet: three to priests of Moloch, one to the Wizard, two to cockatrice petrification, one to her own death ray, and the rest to one-off monsters.

The high priest carries the Amulet. He casts spells, summons, and hits hard in melee. Kill him at range if you can. A wand of death works on him. When he dies the Amulet is on the floor. Pick it up.

**Take the wish.** The moment the Amulet is in your pack, you are granted a wish before your next move. You get exactly one, and the game does not wait while you think about the list, so decide it before you enter the Sanctum. Spend it on what the climb will need: the missing resistance, or armor.

**Never offer this Amulet on Moloch's altar.** The altar in the Sanctum is the high altar of the enemy. Offering the Amulet there kills you. The offering belongs on the Astral Plane.

If the crowd at the Sanctum's stairs is more than you can handle, go back up. Monsters adjacent to you follow you on the stairs, and only those. A fight at the top of the stairs against three followers is easier than the fight in the room.

### The climb

Your goal is the top of the Dungeons of Doom, forty or more levels above you. Every staircase has to be walked, because you cannot level teleport while carrying the Amulet, and digging up only drops rocks. Four things work against you:

- **The Wizard of Yendor** teleports to you, summons monsters, and steals the Amulet with his claw. Kill him quickly each time; he comes back.
- **Covetous monsters** and demon lords can reach you the same way.
- **The Mysterious Force**, in Gehennom only. Each time you climb a staircase there is a chance (starting at one in four, and lower every time it fires) that a force grabs you. Then you stay on the level, moved to a random spot, or you are sent down one to three levels. Lawful characters are sent down most often and farthest; chaotic ones lose at most one level, and stay put half the time. It doesn't fire on the bottom four levels of Gehennom, and it stops when you leave Gehennom. Even so, it is the reason the climb takes longer than the descent.
- **No Elbereth below the Castle**, so rest where a scroll of scare monster lies, or not at all.

Casters should drop the Amulet to cast: carrying it costs an extra random amount, up to twice the spell's cost, on every attempt, whether or not the spell succeeds.

The first obstacle is the one you made: the island and its moat. After that, run. Dig through maze walls toward the up stairs. Don't fight what you can leave behind. Six of the 72 died on this stretch: to a captain on Dlvl 47, an Archon, two cockatrices, Demogorgon, and a captain who petrified a character on Dlvl 1. Two more reached Dlvl 1 and walked out of the top stairs without the real Amulet, one of them carrying a fake.

**Only the real Amulet counts.** A bones file turns a dead adventurer's Amulet into a fake, and a wish for the Amulet gives a fake. The only real one is on the high priest. If you have picked up any other, you will find out on Dlvl 1, or on the Astral altar, and not before.

### The planes

From Dlvl 1, the up stairs take you into the Plane of Earth if and only if you hold the real Amulet. There is no way back. On each plane you arrive in a region and have to find a magic portal to the next; the portal on the other side is not placed, so you can't return. Four planes, then Astral.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 269" role="img" aria-label="Where Amulet carriers fell short" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Where Amulet carriers fell short</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">72 of 407 games that held the Amulet did not ascend</text><text x="222.0" y="70.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Riders on Astral</text><rect x="230" y="56" width="313.5" height="20" fill="#6b2c2c" rx="2"/><text x="549.5" y="70.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >33</text><text x="222.0" y="97.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Priests and Angels, Astral</text><rect x="230" y="83" width="104.5" height="20" fill="#6b2c2c" rx="2"/><text x="340.5" y="97.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >11</text><text x="222.0" y="124.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Other monsters, Astral</text><rect x="230" y="110" width="57.0" height="20" fill="#6b2c2c" rx="2"/><text x="293.0" y="124.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >6</text><text x="222.0" y="151.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wrong altar, Astral</text><rect x="230" y="137" width="28.5" height="20" fill="#6b2c2c" rx="2"/><text x="264.5" y="151.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >3</text><text x="222.0" y="178.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Quit on Astral</text><rect x="230" y="164" width="9.5" height="20" fill="#6b2c2c" rx="2"/><text x="245.5" y="178.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >1</text><text x="222.0" y="205.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Air, Fire or Water</text><rect x="230" y="191" width="95.0" height="20" fill="#6b2c2c" rx="2"/><text x="331.0" y="205.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >10</text><text x="222.0" y="232.4" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Climbing out of the dungeon</text><rect x="230" y="218" width="76.0" height="20" fill="#6b2c2c" rx="2"/><text x="312.0" y="232.4" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >8</text><text x="230.0" y="263.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Earth: no deaths. "Climbing out" counts two exits without the real Amulet.</text></svg>
```
*Where the 72 Amulet carriers who did not ascend ended, from the cohort.*

**Earth.** You land in a small cavern in the south-east corner with an Elvenking and a minotaur, who carry a pick-axe and a wand of digging respectively. Take the tools. The rest of the plane is solid rock with caverns scattered in it, earth elementals, stone giants and rock trolls among them. The portal is in one of the other caverns; dig to it. No cohort character died here.

**Air.** An open sky of drifting clouds and air elementals that hit many times a turn. You arrive at the west end and the portal is at the east, so head east. Storms occasionally throw lightning bolts across the plane that can destroy wands and rings; being inside a cloud when thunder breaks leaves you helpless for three turns. Shock resistance or reflection helps; keep spare charged items in a bag. Seven of the ten elemental-plane deaths were here: an air elemental, a yellow dragon and a green dragon, a captain, a disintegration blast, a character caught in her own death field, and one who picked up an artifact that did not like him.

**Fire.** Lava and fire traps, fire elementals, hell hounds. Fire resistance is the entire price of admission. One cohort death.

**Water.** An open sea with air bubbles to stand in, and giant eels and krakens that drown you. You arrive in the west and the portal is in a bubble in the east. A blessed scroll of genocide on `;` takes them all. Two cohort deaths, to a kraken and a water elemental.

On every plane, self-teleportation fails and the game says a mysterious force prevents it. A wand of teleportation still moves monsters away from you. Confused gold detection shows the portal as a trap, in any plane.

### Astral

You arrive at the bottom of a large symmetric map, in front of three temples: one to the west, one in the middle at the top, one to the east. Each altar has a random alignment, so you can't tell which is yours from where you stand. The walls cannot be dug through or walked through, and some doors are locked. You are in a hurry.

**Which altar?** If you offer the Amulet at the wrong one, the other god takes it, your game ends with you alive, and it does not count as an ascension. The cohort has three of these, logged as "escaped, in celestial disgrace". Two ways to tell:

- Look at an altar with `;` when you are adjacent to it. From farther away you see only "aligned high altar".
- Walk into the temple. If its priest is of your alignment you feel a sense of peace; if not, a forbidding feeling. Temple priests start out peaceful, so the test costs nothing, though some of the doors are locked.

You must stand on the altar and offer the Amulet. Your god takes it, and you ascend.

**The Riders.** Death, Famine and Pestilence are on the level from the start, each near one temple, and they are hostile. They are level 30 and speed 12, they see invisible, they fly, they regenerate, and they hit twice a turn for 8d8. Elbereth and scare monster do not affect them. They cannot be killed for good. A corpse revives: Death after at least 6 turns, Famine and Pestilence after at least 12, and in every case within 67. Eating a Rider corpse kills you. Killing one is therefore useful only as a pause of a few turns, and a pause is enough to reach an altar from the next room. Reaching the altar is the plan.

What each does, and what protects you:

- **Death.** Each touch rolls: three times in twenty it is the touch of death, which kills outright unless you have magic resistance, and then it drains you instead. Twelve in twenty drain your maximum hit points for good whatever you wear, and five in twenty do nothing. Magic resistance is the single most useful thing to wear here. A wand of death does not kill him; it heals him.
- **Famine.** Each touch drains 40 to 79 turns of hunger on top of the damage. Eat before you arrive, and carry food.
- **Pestilence.** Each touch can start an illness with a short clock. Sickness resistance prevents it. Otherwise a unicorn horn or a prayer cures it, and prayer works here.

The data give a different order from the usual advice. Of 389 characters who reached Astral, 33 (8.5%) were killed by a Rider: Death 14, Famine 10, Pestilence 9. Famine is nearly as common as Pestilence, not much less. Another 11 of the 54 Astral deaths were clerics and Angels from the temple courts, 6 were ordinary monsters (a knight and a caveman player-monster, an orange dragon, a minotaur, a baluchitherium, an Olog-hai), 3 offered at the wrong altar, and one quit.

From that list, what matters on Astral, in order: **Magic resistance** against Death. **Speed**, because the Riders move at 12 and you can outpace them in speed boots. **A short route**: pick an altar before you go, via the peace test, and walk straight there along the wall. **Hit points and a way to heal**, because Famine and Death both lower what you have. **A last escape**, an amulet of life saving, which is the best thing on the level to have.

The horde is mixed. Moloch's own priests and Angels are hostile to everyone; the aligned ones are hostile only when their alignment is not yours. If you feel boxed in, a ring of conflict turns the crowd on itself.

Offer the Amulet at the right altar, and the game is over, with you the winner. In the cohort, 335 of the 389 who got this far did. By alignment it hardly matters: 111 of 132 lawful, 132 of 149 neutral, 92 of 108 chaotic.

### What to have on you

The failures above point at a short list. None of it is new, but this is the chapter where the lack of any one item is paid for.

- **Magic resistance, worn.** Death's touch, Orcus's and the Wizard's spells. It is the one item the Riders, the Sanctum and Gehennom all test.
- **Reflection** for dragon breath and wands. Dragons killed several Amulet carriers, on the Air plane, on Astral and in Gehennom.
- **Fire resistance** for the ring of traps after the invocation, the Sanctum's fire traps and the Plane of Fire.
- **Sickness resistance or a unicorn horn** for Pestilence, and **food** you have already eaten once, for Famine. Do not start the last climb hungry.
- **A way over water**, twice: the two-square moat around the invocation stairs on the way back, and the Plane of Water. Levitation does both; so does water walking, for the moat.
- **A digging tool**, for the maze climb and the Plane of Earth. Take the Elvenking's pick-axe if yours is gone.
- **A scroll of scare monster** to drop and stand on when you must rest on the climb. Pick it up only once.
- **A life-saving amulet**, if you have one. It saves you from the Death roll, from drowning on Water, and from the final mistakes.
- **The real Amulet,** not a wished-for one.

By role, the sample is small, but it is all we have: of those who reached Astral, 24 of 25 Priests ascended, 37 of 40 Tourists, 25 of 27 Rogues, 43 of 50 Valkyries, 54 of 66 Wizards, 30 of 39 Barbarians and 24 of 32 Samurai. The spread is within what a few dozen games produce, so don't read a role's name as a verdict; read the Rider tally above as the message, and bring magic resistance.

# Part Five: Judgment

## Mistakes that feel safe

Most characters do not die to a bad roll. They die to something they did on purpose, for a reason that sounded fine. This chapter is the catalogue, ordered roughly by when each one bites. The numbers are NAO deaths in games of 1,000 or more turns (16,256 deaths); a death text shows what ended the game, not who chose it, so read the counts as a ranking of hazards. The ones with the most deaths get the most room; a few rare ones are here because the first mistake is also the last.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 368" role="img" aria-label="Deaths that name a hazard, not a monster" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Deaths that name a hazard, not a monster</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">out of 16,256 deaths in games of 1,000+ turns; share of deaths after each count</text><text x="212.0" y="69.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Shopkeeper or Watch</text><rect x="220" y="56" width="335.2" height="18" fill="#6b2c2c" rx="2"/><text x="561.2" y="69.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >404  2.5%</text><text x="212.0" y="93.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Cockatrice (touch, eat, hiss)</text><rect x="220" y="80" width="175.1" height="18" fill="#6b2c2c" rx="2"/><text x="401.1" y="93.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >211  1.3%</text><text x="212.0" y="117.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Rotted corpse</text><rect x="220" y="104" width="160.1" height="18" fill="#6b2c2c" rx="2"/><text x="386.1" y="117.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >193  1.2%</text><text x="212.0" y="141.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Own ray bounced back</text><rect x="220" y="128" width="93.8" height="18" fill="#6b2c2c" rx="2"/><text x="319.8" y="141.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >113  0.7%</text><text x="212.0" y="165.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Gas spore explosion</text><rect x="220" y="152" width="89.6" height="18" fill="#6b2c2c" rx="2"/><text x="315.6" y="165.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >108  0.7%</text><text x="212.0" y="189.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Choked while eating</text><rect x="220" y="176" width="71.4" height="18" fill="#6b2c2c" rx="2"/><text x="297.4" y="189.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >86  0.5%</text><text x="212.0" y="213.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Starvation</text><rect x="220" y="200" width="61.4" height="18" fill="#6b2c2c" rx="2"/><text x="287.4" y="213.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >74  0.5%</text><text x="212.0" y="237.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Boulder or scroll of earth</text><rect x="220" y="224" width="51.4" height="18" fill="#6b2c2c" rx="2"/><text x="277.4" y="237.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >62  0.4%</text><text x="212.0" y="261.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Fell down a mine shaft</text><rect x="220" y="248" width="44.8" height="18" fill="#6b2c2c" rx="2"/><text x="270.8" y="261.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >54  0.3%</text><text x="212.0" y="285.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wrath of a god</text><rect x="220" y="272" width="37.3" height="18" fill="#6b2c2c" rx="2"/><text x="263.3" y="285.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >45  0.3%</text><text x="212.0" y="309.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Slipped mounting a steed</text><rect x="220" y="296" width="34.9" height="18" fill="#6b2c2c" rx="2"/><text x="260.9" y="309.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >42  0.3%</text><text x="212.0" y="333.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Contaminated potion, acid</text><rect x="220" y="320" width="33.2" height="18" fill="#6b2c2c" rx="2"/><text x="259.2" y="333.0" font-size="13" fill="#6b6358" text-anchor="start" font-weight="400" >40  0.2%</text><text x="220.0" y="362.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">From the death text alone: it shows what ended the game, not who chose it.</text></svg>
```
*Deaths whose killer text names a hazard rather than a monster; shopkeepers and the Watch lead, then cockatrices and old corpses.*

### Mounting your pony at experience level 1

<!-- audit
2026-12-25:
- slip test: Confusion/Fumbling/Glib/Wounded_legs, cursed or greased saddle, or u.ulevel + mtame < rnd(MAXULEV/2 + 5) = rnd(20) (steed.c:338-343); damage rn1(5,10) = 10-14 (steed.c:354)
- starting pet tameness 10 (Companion audit 2026-12-05), so XL1 fails on rolls 12-20, 9 in 20; XL5 5 in 20; XL10 never
- all 42 "slipped while mounting" deaths are Knights (xlogfile, cohort), median turn 1,168
-->
A Knight starts with a saddled pony, and riding feels like the point of the role. At level 1 the mount check fails 9 times in 20, at level 5 one time in 4, and from level 10 never. A failure costs 10 to 14 HP, which is most of a first-level Knight. All 42 slipped-mounting deaths in the data are Knights, at a median of turn 1,168. Mount at full HP, and never while confused or with wounded legs.

### Killing a gas spore next to you

<!-- audit
2026-12-25:
- gas spore: AT_BOOM 4d6 physical, gray `e`; floating eye is blue (monsters.h:325-340)
- 108 deaths, median Dlvl 3; Wizard 41, Archeologist 22
-->
A gray floating `e` that drifts toward you looks like a free kill. Its death explosion does 4d6 to everything next to it, and it does not matter who killed it: your pet can set it off. That is 108 deaths, 41 of them Wizards. Shoot it, or back off until it is two squares away. (A blue `e` is a floating eye: don't melee that either.)

### Eating the corpse you killed a while ago

<!-- audit
2026-12-25:
- rotted = (moves - age)/(10 + rn2(20)); cursed +2, blessed -2; rotted > 5 and not stone/slime/glob: "Ulch - that meat was tainted", Sick timer rn1(10,10) (eat.c:1880-1915); rotted > 5, or > 3 with 4 in 5, gives "You feel sick" rnd(8) damage (eat.c:1932-1938)
- Sick_resistance (Healer has none), not Poison_resistance, protects (Companion audit 2026-05-19)
- never rot: lizard, lichen, Riders, acid blob (eat.c:58-61); 5.0: globs never taint, they shrink away
- 193 deaths, median Dlvl 4; Valkyrie 57, Wizard 39
-->
Corpses are safe for about 30 turns. After that the age is divided by a random 10 to 29, and above 5 the meat is tainted: a fatal illness with 10 to 19 turns on the clock. The earliest this can happen is a corpse 60 turns old; by 175 it is certain. A corpse past 40 turns can still make you sick for a few HP. Poison resistance does nothing against it. Eat what you killed this minute, or carry a cure: prayer or a unicorn horn. Lizard and lichen corpses never rot. This was 193 deaths, the third-largest hazard in the figure.

### Quaffing and reading unknown items at low HP

<!-- audit
2026-12-25:
- potion of sickness: attribute loss -rn1(4,3) (-1 with poison res), losehp rnd(10), +5 if cursed; Healers immune (potion.c:975-1008)
- potion of acid: d(cursed ? 2 : 1, blessed ? 4 : 8) (potion.c:1308)
- scroll of earth: boulder on you and around you; a metallic helmet limits the damage to 2 (read.c:2307-2337)
- genocide naming own role or race kills (read.c:2905-2907); confused: "genocidal confusion" (read.c:2965-2975)
- 40 deaths by contaminated potion or acid, 62 by boulder or scroll of earth
-->
Testing things is how you identify them, and testing at 12 HP is how you die. A bad potion of sickness does up to 10 damage and costs 3 to 6 points of a random stat; acid does up to 8. A scroll of earth drops a boulder on your head for up to 20 unless you wear a metal helmet, which cuts it to 2. A scroll of genocide ends your game if you name your own role or race. Test at full HP with a helmet on, outside shops, never confused, one item at a time.

### Standing in line with a monster that holds a wand

<!-- audit
2026-12-25:
- monster wand of striking: hits if rnd(20) < 10 + u.uac, d(2,12); Antimagic: "Boing!" (muse.c:1612-1630)
- "killed by a wand": 207 deaths, median Dlvl 4; Valkyrie 43
- 6 beam wands give the player a visible warning shot (Companion audit 4183)
-->
"Killed by a wand" is 207 deaths, nearly all of them a monster's wand of striking: 2d12, ignored entirely with magic resistance. It hits when a d20 comes up under 10 plus your AC, so at AC 10 it almost always lands and at AC -10 never. A gnome that has picked up a wand turns a trivial fight into one that costs 13 HP a zap. A monster only zaps when it lines up with you, so close diagonally or around a corner, and kill the carrier first.

### Digging down in a shop

<!-- audit
2026-12-25:
- shopdig(1) when you fall through a hole you dug: the shopkeeper takes everything not worn or wielded only if you have a bill or debit and he is within 5 squares (shk.c:5061-5112); with nothing owed it does nothing
- a Knight loses alignment for digging in a shop (shk.c:5057-5060)
- 222 shopkeeper deaths (97 Wizards), 182 Watch deaths; xlogfile, cohort
-->
Shopkeepers and the Watch together killed 404 characters, the largest group in the figure. One shop trap you may not know: dig a hole in the floor while you owe anything and the shopkeeper takes your whole pack except what you wear and wield. In 5.0 he takes nothing if your bill is clear. Pay up first, or don't dig there. Shopkeepers also ignore Elbereth, so a fight that goes badly in a shop has no cheap exit.

### Praying twice in the same thousand turns

<!-- audit
2026-12-25:
- start timeout 300, minus 1 per turn (u_init.c:1005; allmain.c:276); after a good prayer rnz(350) (pray.c:1356) with a long tail
- can_pray: major trouble needs timeout <= 200, minor <= 100, none needs 0; Luck < 0, anger or negative alignment is "too naughty" (pray.c:2151-2156)
- too soon: Luck -3, timeout +rnz(250), gods_upset (pray.c:2316-2321); angrygods picks rn2(maxanger): 0-1 displeased, 2-3 lose a level, 4-6 curse items, 7-8 minion, 9+ lightning (pray.c:705-780)
- 5.0: low HP means <= 5, or under 1/5 of max at XL 1-5, 1/6 at XL 6-13, 1/7 at 14-21, 1/8 at 22-29, 1/9 at 30; max HP is capped at 15*XL for the test (pray.c:118-148)
- Luck baseline -1 on Friday the 13th (timeout.c:595-598)
- 45 deaths "killed by the wrath of", median Dlvl 5
-->
Prayer fixes low HP, hunger, stoning, sickness and strangulation, so people use it the moment HP looks bad. It works only if the timeout is under 200 for major trouble, your Luck is not negative, and you are in real trouble. The timeout starts at 300 and falls one a turn, so the first prayer is safe from about turn 100. A good prayer resets it to a random figure that averages about 350 and sometimes passes 1,000. Praying inside that window costs 3 Luck and angers the god: lost levels, cursed items, and as the anger builds, lightning. Wait about 1,000 turns between prayers. "Low HP" in 5.0 means under one fifth of your maximum at levels 1 to 5, shrinking to a ninth at level 30. On Friday the 13th Luck sits at -1 and prayer fails.

### Zapping an unknown ray down a short corridor

<!-- audit
2026-12-25:
- ray range rn1(7,7) = 7 to 13; each monster hit costs 2 range; rays bounce from walls (zap.c:4823-4830, 4951-4963)
- zap_hit() against your AC decides whether the ray hits you (zap.c:4960)
- 113 deaths from "zapped by himself/herself" or own fireball, median Dlvl 5; Wizard 41
-->
Fire, cold, lightning, sleep and death rays travel 7 to 13 squares and bounce. Kill the monster in front of you with a wall three squares behind it, and the ray comes back through you. Wizards, who zap the most, are 41 of 113 such deaths. Before zapping an unidentified wand, check that the open line behind the target is long, or aim along a long axis. The bounce rolls against your AC like any attack, so only resistance or reflection makes it safe.

### Digging down, or stepping into a trap door, at half HP

<!-- audit
2026-12-25:
- 5.0: falling through a hole or trap door does d(levels fallen, 6) damage, "falling down a mine shaft" (do.c:1989-1993, do_fall_dmg set at do.c:1809)
- hole_destination: 1 level, then each further level with probability 1/4 (trap.c:442-454)
- 54 deaths, median Dlvl 8; Wizard 15
-->
Older versions made holes free. In 5.0 a hole or trap door drops you one level, with a one in four chance for each level beyond that, and you take 1d6 per level fallen: usually about 4, up to 12 for a two-level drop. The death text says "mine shaft" wherever it happens. Dig down rested, and only to a level you could survive on arrival.

### The second use of Minetown's fountain

<!-- audit
2026-12-25:
- dryup(): in town the first drying is only a warning (FOUNTAIN_IS_WARNED); once warned, a dip or quaff that dries it calls angry_guards (fountain.c:201-222); the Excalibur branch also calls angry_guards in town (fountain.c:445-446)
- water demon 1/30 per quaff, wish only if rnd(100) > 80 + level_difficulty, so no wish from Dlvl 20 down (fountain.c:70-80, Companion audit)
- Excalibur dip: XL 5+, long sword quantity 1, 1/6 Knight else 1/30; a non-lawful hero's sword is cursed and may lose a point, the fountain vanishes (fountain.c:404-424)
- "killed by a water demon" 79, median Dlvl 4; watch captain 118
-->
Fountains look harmless in a safe town. The first time one dries up you get a warning. Use it again and the whole Watch turns hostile; a watch captain killed 118 characters in the data. Elsewhere a quaff or dip has one chance in thirty of a water demon, which grants a wish only on shallow levels and is otherwise a level-8 demon (79 deaths to water demons). A non-lawful hero who dips a long sword at level 5 or more has a 1 in 30 chance of cursing it and losing the fountain. Dip for Excalibur only if you are lawful, and not inside a town.

### Sacrificing at whichever altar you find

<!-- audit
2026-12-25:
- cross-aligned altar: if your god is already angry you convert (Luck -3, timeout +300); otherwise rn2(8+XL) > 5 gives Luck +1 and flips the altar, else Luck -1, and the temple priest turns hostile in the first case (pray.c:1638-1700)
- former pet's corpse: -3 alignment, permanent Aggravate_monster, then the negative offering (pray.c:1980-1990)
- same-race corpse for a non-chaotic: "You'll regret this infamous offense" (pray.c:1700-1716)
- 5.0: sacrifice cannot raise Luck above the corpse's value (pray.c:2098-2105)
-->
Sacrificing gets you Luck and gifts, so any altar seems worth using. At an altar of another alignment, the best you get is a gamble on flipping the altar, which also angers a temple priest; if your god is already angry, you are converted. A former pet's corpse permanently aggravates every monster. Your own race's corpse costs you alignment unless you are chaotic. In 5.0 an offering also cannot lift your Luck above the corpse's value, so a newt is wasted. Offer fresh, tough kills on your own altar.

### Killing peacefuls for the experience

<!-- audit
2026-12-25:
- killing a peaceful: -5 alignment, Luck -1 half the time (mon.c:3665, 3722); a pet: -15, always Luck -1, thunder (mon.c:3665, 3704)
- "You murderer!": killing an always-peaceful human or elf of one's own kind, lawful or neutral heroes only: lose intrinsic telepathy, Luck -2 (mon.c:3649-3660)
- Luck < 0 makes prayer fail (pray.c:2153)
-->
A peaceful dwarf asked for it, you think. Killing a peaceful costs 5 alignment and, half the time, a point of Luck. Luck below zero makes prayer fail, which is the thing you were relying on. Killing a peaceful human as a lawful or neutral costs 2 Luck and your telepathy as well, and killing your own pet costs 15 alignment and a point of Luck. Swap places with peacefuls and walk on.

### Squeezing through a Sokoban boulder

<!-- audit
2026-12-25:
- sokoban_guilt: change_luck(-1) and conduct counter (trap.c:7039-7045); triggers: squeezing past a boulder (hack.c:299, 307, 398, 403), dismounting onto one (steed.c:767), polymorphing one (zap.c:1711), breaking one with force bolt or striking (zap.c:5556), scroll of earth (read.c:1951)
- Luck times out one point per 600 turns, not at all with a luckstone (timeout.c:606-620)
-->
When a puzzle has gone wrong, a shortcut feels like patience saved. Squeezing past a boulder, breaking one with force bolt or striking, polymorphing one, or reading earth each cost 1 Luck. Luck comes back 600 turns per point, so a few shortcuts mean a thousand turns or more of failed prayers. Redo the puzzle as designed.

### Luck you never see

<!-- audit
2026-12-25:
- hero-caused mirror breakage Luck -2 (dothrow.c:2494-2496, dokick.c:444-446); an egg laid by you, -1 (dokick.c:448-450)
- Luck baseline: +1 full moon, -1 Friday the 13th, -4 after killing your Quest leader, +1 for an Archeologist wearing the fedora (timeout.c:595-604); Luck decays toward baseline one point per 600 turns, per 300 if you carry the Amulet or your god is angry (timeout.c:606-620)
- Archeologist taking off the fedora: Luck -1 (do_wear.c:523-525)
-->
You cannot read your Luck off the screen, and most of what lowers it is quiet. Breaking a mirror costs 2, however it happens. Archeologists lose a point each time they take off the fedora. Killing your Quest leader lowers the baseline by 4 for the rest of the game. A bad Luck score does not announce itself; the first sign is a prayer that goes wrong. After anything here that costs Luck, give it 600 turns per point before you pray. A luckstone that is cursed or uncursed keeps bad Luck from wearing off, so carry one only once your Luck is clean ([luck, prayer and altars](#luck-prayer-and-altars) has the rest).

### Engrave-testing in the middle of a fight

<!-- audit
2026-12-25:
- engraving with a wand of lightning blinds you for rnd(50) turns unless blind or resistant (engrave.c:718-732, 1248-1250)
- engraving with a wand of wishing is a zap: zapnodir gives the wish and uses a charge (engrave.c:594-596)
- cancellation and make invisible erase an existing engraving; the message is shared with teleportation (Companion audit 6819, 5789)
-->
Engraving is the safe way to find out what a wand does, and it is, in a quiet room. Lightning blinds you for up to 50 turns, and the flash comes with the message that identifies it. A wand of wishing engraved is a wand of wishing zapped: you get the wish, so be ready for it. Test wands when nothing hostile is on the level, standing on a square you can afford to leave. The details of reading the results are in [identification](#identification-without-scrolls-of-identify).

### Elbereth, then the attack

<!-- audit
2026-12-25:
- setmangry(via_attack): attacking while standing on Elbereth, when the monster respects it or is peaceful, gives alignment -5 (-rnd(5) at 5 or less) and erases the engraving (mon.c:4267-4285)
- Elbereth ignored by @ humans and elves, minotaurs, shopkeepers, guards, blind and peaceful monsters; no effect in Gehennom or the endgame (monmove.c:259-261, 282-302)
- dust scuffs when you fight or are hit (uhitm.c:553); the 5.0 source has no random erasure when a monster is scared
-->
Resting on Elbereth works, and hitting out from it does not: the first attack erases it and costs alignment ("You feel like a hypocrite"). Rest on it, heal, then step off and fight. It does nothing against humans, elves, minotaurs or shopkeepers, and nothing in Gehennom.

### Killing a unicorn of your own alignment

<!-- audit
2026-12-25:
- killing a co-aligned unicorn: Luck -5, "You feel guilty" (mon.c:3666-3669)
- sacrificing a co-aligned unicorn at a cross-aligned altar converts you (alignment record -1); at an altar of its own alignment, "an insult", Wis -1 (pray.c:1920-1940)
-->
A white unicorn next to a lawful character is not a threat but an offer: its horn is the best healing item in the game. Killing a unicorn of your own alignment costs 5 Luck, and prayer will not work for a long time. Leave it alone, or throw it gems for Luck from a distance, and take the horn from one of the other colors. You will find the horn more useful than the experience.

### Putting on an unknown amulet

<!-- audit
2026-12-25:
- amulet of strangulation: Strangled = 6 on wearing (do_wear.c:1036-1040); 90% generated cursed (mkobj.c:1063); prayer cures it as major trouble (pray.c TROUBLE_STRANGLED)
- pets avoid stepping on cursed objects (dogmove.c:145, 536)
- 7 deaths "killed by strangulation"
-->
An amulet might be life saving, so you try it on. Strangulation is another possibility: six turns to live, and nine times in ten it is cursed and will not come off. Only prayer fixes it. Put on unknown amulets only when your prayer is surely available. A pet will not step on a cursed item willingly, which is a free test.

### Reading a spellbook too hard for you

<!-- audit
2026-12-25:
- fail if rnd(20) > Int + 4 + XL/2 - 2*bookLevel (+2 lenses); blessed always succeeds, cursed always fails (spell.c:575-601)
- failure effect rn2(book level): 0 teleport, 1 aggravate, 2 blind, 3 gold stolen, 4 confusion, 5 contact poison, 6 explosion 2*rnd(10)+5; you are also helpless for the study time (spell.c:130-180, 605-612)
-->
The strong spells are in the high-level books. With Int 14 at level 5, a level-5 book fails half the time and a level-7 book 70%. A failure picks an effect below the book's level: a level-3 book can only teleport you, wake the level or blind you; at 5 or more it can poison you, and a level-7 book explodes for up to 25. You are helpless meanwhile. Blessed books always work and cursed ones always fail, so know which you hold (Priests see it); an uncursed book follows the formula, so read it only when the odds are good.

### Eating while Satiated

<!-- audit
2026-12-25:
- choke() only if canchoke = (u.uhs == SATIATED) when you start (eat.c:2746, 3077, 3138); warning at nutrition 1500 (eat.c:3310-3326); death at 2000, with 1/20 to vomit instead; Breathless never (eat.c:236-286)
- "Continue eating?" is asked only with paranoid_confirmation:eating (eat.c:3324)
- a food ration from under 700 stays below 1500 (eat.c:2125-2128)
- 86 deaths, median turn 10,279, Dlvl 10; Healer 23, Valkyrie 23
-->
Food is safe, and you will need it. Start a meal while the status line says Satiated and you can choke: the game warns at 1,500 nutrition and kills at 2,000, except one time in twenty you vomit instead. Eating a ration from under 700 never gets there, so eat when Hungry. Nothing asks you to stop, so watch the status line. Healers account for 23 of the 86 deaths.

### Handling a cockatrice

<!-- audit
2026-12-25:
- stoning timer 5 turns; a lizard corpse or any acidic corpse cures it (eat.c:829-877), as does prayer (timeout.c:128-165)
- hiss on 1/3 of landed hits, then !rn2(10) or new moon (uhitm.c:4215, 4245); 5.0 removed the lizard override on new moon (uhitm.c:4231-4243)
- Fumbling can trip you onto a corpse (timeout.c:1256-1261); falling down stairs while wielding one bare-handed stones you (do.c:1796)
- 211 deaths, median turn 12,022
-->
A cockatrice looks like an easy kill, and its corpse like a weapon. Hit one bare-handed, or pick up its corpse without gloves, and you turn to stone at once. The 211 petrified characters include many of the slow kind: a landed hit can hiss, and on a new moon every hiss starts the five-turn count; in 5.0 a lizard in your pack no longer prevents that. Wear gloves, wield a weapon, kill it from range, and when you start to stiffen eat a lizard or an acidic corpse, or pray.

### Putting a bag of tricks in a bag of holding

<!-- audit
2026-12-25:
- mbag_explodes: a wand of cancellation, bag of tricks or bag of holding inserted into a bag of holding goes off, always at the top level and with falling odds when nested; empty wands of cancellation and empty bags of tricks do not (pickup.c:2488-2505)
- explosion destroys the bag, each item vanishes 1/13 or scatters; d(6,6) damage (pickup.c:2510-2534, 2686-2692)
- a cursed bag of holding loses items 1/13 each opening (pickup.c:2536-2550)
-->
A bag of holding is the best container, and the old rule still holds: put a wand of cancellation, a charged bag of tricks or another bag of holding inside and the bag is gone. You take 6d6 and the contents scatter or vanish. Empty ones are safe. A cursed bag of holding loses items on each opening, so uncurse it before filling it.

### Polymorph traps and wands

<!-- audit
2026-12-25:
- polymorph trap: wearing iron shoes turns them into kicking boots instead; Antimagic or Unchanging blocks it (trap.c:2478-2490)
- system shock: without polymorph control, rn2(20) > Con gives rnd(30) damage (polyself.c:488-495)
- small forms drop body armor, large forms destroy it (polyself.c:1162-1228)
-->
A new form is often stronger, so a polymorph trap or a wand tempts you. Without control you can be shocked for up to 30 damage whenever a roll of 0 to 19 exceeds your Constitution: 7 times in 20 at Con 12, once in 20 at Con 18. Big forms burst your armor, small ones drop it, and you may land as something that cannot use your kit. Magic resistance blocks the trap. Take your best armor off before a polymorph you cannot stop.

### Falling down stairs with a full pack

<!-- audit
2026-12-25:
- going down stairs with any encumbrance, Punished or Fumbling: "You fall down the stairs", rnd(3) damage, then selftouch (do.c:1782-1796)
- 11 deaths "tumbling down a flight of stairs"
-->
Burdened seems harmless, but going downstairs Burdened or worse makes you fall for 1 to 3 HP, and if you are wielding a cockatrice corpse without gloves it stones you. Eleven characters died of the fall. Drop weight before stairs, particularly at low HP.

### Fighting beside water

<!-- audit
2026-12-25:
- eel: a wrap hit has a 1/10 chance to grab; the next wrap hit drowns you if the eel is in water and you are not Swimming, Amphibious or Breathless (uhitm.c:3376-3401)
- greased armor or oilskin cloak slips the grab (mhitu.c:1047-1077)
- 44 drowning deaths, median Dlvl 23
-->
Giant eels look slow and wet. Each landed wrap has a 1 in 10 chance of grabbing you, and the next one drowns you at any HP. Only magical breathing, swimming or a greased or oilskin cloak stops it. Keep two squares from water on Medusa's island and at the Castle moat, and kill eels from range.

## A plan for a first ascension

This is the plan I would follow, in order, with the reasons left to the chapters it points at. It is committed on purpose: where good players disagree I pick one. Read it as the book on one page, and as a checklist for the days you play.

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 258" role="img" aria-label="The route" style="display:block;margin:1.2em auto;max-width:900px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="450.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >The route</text><text x="450.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">in order; human ascenders spend the first 20,000 to 25,000 turns on Dlvl 1-8</text><defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6b6358"/></marker></defs><path d="M121.0 81.0 C126.0 81.0 126.0 143.0 131.0 143.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M229.0 143.0 C234.0 143.0 234.0 81.0 239.0 81.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M337.0 81.0 C342.0 81.0 342.0 143.0 347.0 143.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M445.0 143.0 C450.0 143.0 450.0 81.0 455.0 81.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M553.0 81.0 C558.0 81.0 558.0 143.0 563.0 143.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M661.0 143.0 C666.0 143.0 666.0 81.0 671.0 81.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M769.0 81.0 C774.0 81.0 774.0 143.0 779.0 143.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><path d="M828.0 162.0 L828.0 186.0" fill="none" stroke="#6b6358" stroke-width="1.3" marker-end="url(#ar)"/><rect x="23.0" y="62" width="98" height="38" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="72.0" y="78.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Dlvl 1-4</text><text x="72.0" y="92.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >XL 6, AC 4</text><rect x="131.0" y="124" width="98" height="38" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="180.0" y="140.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Sokoban</text><text x="180.0" y="154.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >prize</text><rect x="239.0" y="62" width="98" height="38" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="288.0" y="78.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Minetown</text><text x="288.0" y="92.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >protection</text><rect x="347.0" y="124" width="98" height="38" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="396.0" y="140.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Mines' End</text><text x="396.0" y="154.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >luckstone</text><rect x="455.0" y="62" width="98" height="38" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="504.0" y="78.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Dlvl 5-20</text><text x="504.0" y="92.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >resistances</text><rect x="563.0" y="124" width="98" height="38" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="612.0" y="140.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Medusa</text><text x="612.0" y="154.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >reflection</text><rect x="671.0" y="62" width="98" height="38" rx="5" fill="#f5f0e8" stroke="#6b2c2c" stroke-width="1.4"/><text x="720.0" y="78.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Castle</text><text x="720.0" y="92.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >wand</text><rect x="779.0" y="124" width="98" height="38" rx="5" fill="#fffff8" stroke="#c4a882" stroke-width="1.4"/><text x="828.0" y="140.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >Gehennom</text><text x="828.0" y="154.5" font-size="13" fill="#1a1a1a" text-anchor="middle" font-weight="400" >the Book</text><rect x="779.0" y="186" width="98" height="38" rx="5" fill="#6b2c2c" stroke="#6b2c2c" stroke-width="1.4"/><text x="828.0" y="202.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >Invocation</text><text x="828.0" y="216.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="600" >and Planes</text></svg>
```
*The route, in order; the tinted boxes are the gates where the plan wants something in hand before it goes on.*

### Step one: install the nethackrc

<!-- audit
2026-12-25:
- the book ships its own rc; options are discussed only in that chapter (editor note, 2026-12-25)
-->
Before the first move, put the book's file in place: [the nethackrc](#nethackrc). It does not make you stronger by itself, but a good one makes you see what kills strong players: what is on the floor, what a monster is, what has just changed.

### Be a human Samurai

<!-- audit
2026-12-25:
- Samurai kit: katana, short sword, yumi, 26-45 ya, splint mail (u_init.c:142-149); Fast intrinsic at XL 1, Stealth at 15 (attrib.c:73-75)
- skill caps: long sword, short sword, bow Expert; riding Skilled; martial arts Master (u_init.c:467-489)
- rates from data/analysis.json (games of 1,000+ turns, accounts with at most 100 such games): Samurai 24 of 792 ascended (3.0%, 95% interval 2.0-4.5), Medusa killed in 6.6% (second of 13 roles); Valkyrie 43 of 3,199 (1.3%) and 3.9%; Wizard 54 of 4,853 (1.1%); Caveman 16 of 317 (5.0%, interval 3.1-8.0); Tourist 37 of 995 (3.7%)
- Samurai are human and lawful only (role.c)
-->
```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 444" role="img" aria-label="Chance of ascending, by role" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Chance of ascending, by role</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">a typical player of the pool; line is a 95% interval, hollow circle is the raw rate</text><line x1="130.0" y1="66" x2="130.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="130.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >0%</text><line x1="221.1" y1="66" x2="221.1" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="221.1" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >1%</text><line x1="312.1" y1="66" x2="312.1" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="312.1" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >2%</text><line x1="403.2" y1="66" x2="403.2" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="403.2" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >3%</text><line x1="494.3" y1="66" x2="494.3" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="494.3" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >4%</text><line x1="585.4" y1="66" x2="585.4" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="585.4" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >5%</text><text x="120.0" y="90.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Tourist</text><line x1="310.4" y1="86" x2="436.3" y2="86" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="374.1" cy="86" r="4.6" fill="#6b2c2c"/><circle cx="468.7" cy="86" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="90.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=995</text><text x="120.0" y="116.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Samurai</text><line x1="290.3" y1="112" x2="467.5" y2="112" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="372.6" cy="112" r="4.6" fill="#6b2c2c"/><circle cx="406.0" cy="112" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="116.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=792</text><text x="120.0" y="142.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Rogue</text><line x1="272.2" y1="138" x2="452.1" y2="138" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="344.7" cy="138" r="4.6" fill="#6b2c2c"/><circle cx="348.7" cy="138" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="142.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,041</text><text x="120.0" y="168.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Barbarian</text><line x1="278.0" y1="164" x2="429.7" y2="164" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="340.8" cy="164" r="4.6" fill="#6b2c2c"/><circle cx="364.5" cy="164" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="168.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,165</text><text x="120.0" y="194.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Caveman</text><line x1="259.2" y1="190" x2="475.2" y2="190" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="339.9" cy="190" r="4.6" fill="#6b2c2c"/><circle cx="589.7" cy="190" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="194.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=317</text><text x="120.0" y="220.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Valkyrie</text><line x1="256.5" y1="216" x2="361.4" y2="216" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="302.1" cy="216" r="4.6" fill="#6b2c2c"/><circle cx="252.4" cy="216" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="220.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=3,199</text><text x="120.0" y="246.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Priest</text><line x1="235.8" y1="242" x2="374.2" y2="242" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="293.7" cy="242" r="4.6" fill="#6b2c2c"/><circle cx="367.6" cy="242" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="246.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=920</text><text x="120.0" y="272.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Knight</text><line x1="223.6" y1="268" x2="367.4" y2="268" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="282.0" cy="268" r="4.6" fill="#6b2c2c"/><circle cx="322.3" cy="268" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="272.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=900</text><text x="120.0" y="298.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Monk</text><line x1="218.5" y1="294" x2="339.6" y2="294" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="264.5" cy="294" r="4.6" fill="#6b2c2c"/><circle cx="338.1" cy="294" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="298.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=744</text><text x="120.0" y="324.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wizard</text><line x1="229.7" y1="320" x2="301.2" y2="320" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="259.1" cy="320" r="4.6" fill="#6b2c2c"/><circle cx="231.3" cy="320" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="324.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=4,853</text><text x="120.0" y="350.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Healer</text><line x1="203.3" y1="346" x2="342.6" y2="346" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="256.9" cy="346" r="4.6" fill="#6b2c2c"/><circle cx="321.6" cy="346" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="350.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=618</text><text x="120.0" y="376.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Ranger</text><line x1="202.9" y1="372" x2="347.0" y2="372" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="256.8" cy="372" r="4.6" fill="#6b2c2c"/><circle cx="365.5" cy="372" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="376.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=580</text><text x="120.0" y="402.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Archeologist</text><line x1="183.5" y1="398" x2="262.6" y2="398" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="215.2" cy="398" r="4.6" fill="#6b2c2c"/><circle cx="244.3" cy="398" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="402.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,434</text><text x="130.0" y="436.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Adjusted for who plays each role and for practice.</text></svg>
```
*Chance of ascending, by role, for a typical player of the pool. Hollow circles are the raw rates.*

```{=html}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 444" role="img" aria-label="Chance of killing Medusa, by role" style="display:block;margin:1.2em auto;max-width:700px;width:100%;height:auto;font-family:'EB Garamond','Garamond','Georgia',serif;"><text x="350.0" y="22.0" font-size="18" fill="#6b2c2c" text-anchor="middle" font-weight="700" >Chance of killing Medusa, by role</text><text x="350.0" y="40.0" font-size="12.5" fill="#6b6358" text-anchor="middle" font-weight="400" font-style="italic">a typical player of the pool; line is a 95% interval, hollow circle is the raw rate</text><line x1="130.0" y1="66" x2="130.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="130.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >0%</text><line x1="232.0" y1="66" x2="232.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="232.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >2%</text><line x1="334.0" y1="66" x2="334.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="334.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >4%</text><line x1="436.0" y1="66" x2="436.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="436.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >6%</text><line x1="538.0" y1="66" x2="538.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="538.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >8%</text><line x1="640.0" y1="66" x2="640.0" y2="410" stroke="#c4a882" stroke-width=".6"/><text x="640.0" y="62.0" font-size="11.5" fill="#6b6358" text-anchor="middle" font-weight="400" >10%</text><text x="120.0" y="90.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Samurai</text><line x1="414.6" y1="86" x2="590.3" y2="86" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="489.9" cy="86" r="4.6" fill="#6b2c2c"/><circle cx="465.1" cy="86" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="90.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=792</text><text x="120.0" y="116.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Barbarian</text><line x1="395.1" y1="112" x2="538.6" y2="112" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="459.2" cy="112" r="4.6" fill="#6b2c2c"/><circle cx="436.5" cy="112" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="116.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,165</text><text x="120.0" y="142.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Valkyrie</text><line x1="352.3" y1="138" x2="440.6" y2="138" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="394.2" cy="138" r="4.6" fill="#6b2c2c"/><circle cx="329.4" cy="138" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="142.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=3,199</text><text x="120.0" y="168.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Monk</text><line x1="328.1" y1="164" x2="460.3" y2="164" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="385.6" cy="164" r="4.6" fill="#6b2c2c"/><circle cx="479.4" cy="164" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="168.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=744</text><text x="120.0" y="194.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Knight</text><line x1="320.4" y1="190" x2="464.4" y2="190" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="385.2" cy="190" r="4.6" fill="#6b2c2c"/><circle cx="385.0" cy="190" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="194.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=900</text><text x="120.0" y="220.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Caveman</text><line x1="266.6" y1="216" x2="468.0" y2="216" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="353.6" cy="216" r="4.6" fill="#6b2c2c"/><circle cx="451.8" cy="216" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="220.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=317</text><text x="120.0" y="246.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Rogue</text><line x1="284.5" y1="242" x2="404.5" y2="242" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="338.4" cy="242" r="4.6" fill="#6b2c2c"/><circle cx="330.9" cy="242" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="246.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,041</text><text x="120.0" y="272.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Tourist</text><line x1="288.9" y1="268" x2="394.4" y2="268" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="337.8" cy="268" r="4.6" fill="#6b2c2c"/><circle cx="380.9" cy="268" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="272.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=995</text><text x="120.0" y="298.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Priest</text><line x1="267.1" y1="294" x2="380.3" y2="294" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="314.4" cy="294" r="4.6" fill="#6b2c2c"/><circle cx="335.0" cy="294" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="298.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=920</text><text x="120.0" y="324.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Ranger</text><line x1="241.6" y1="320" x2="365.6" y2="320" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="294.4" cy="320" r="4.6" fill="#6b2c2c"/><circle cx="349.8" cy="320" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="324.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=580</text><text x="120.0" y="350.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Healer</text><line x1="233.9" y1="346" x2="352.1" y2="346" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="276.7" cy="346" r="4.6" fill="#6b2c2c"/><circle cx="319.7" cy="346" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="350.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=618</text><text x="120.0" y="376.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Wizard</text><line x1="248.2" y1="372" x2="304.3" y2="372" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="273.8" cy="372" r="4.6" fill="#6b2c2c"/><circle cx="254.9" cy="372" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="376.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=4,853</text><text x="120.0" y="402.0" font-size="14" fill="#1a1a1a" text-anchor="end" font-weight="400" >Archeologist</text><line x1="224.6" y1="398" x2="299.5" y2="398" stroke="#6b2c2c" stroke-width="2" opacity=".55"/><circle cx="256.4" cy="398" r="4.6" fill="#6b2c2c"/><circle cx="268.7" cy="398" r="4" fill="none" stroke="#1a1a1a" stroke-width="1.5"/><text x="692.0" y="402.0" font-size="11.5" fill="#6b6358" text-anchor="end" font-weight="400" >n=1,434</text><text x="130.0" y="436.0" font-size="12" fill="#6b6358" text-anchor="start" font-weight="400" font-style="italic">Adjusted for who plays each role and for practice.</text></svg>
```
*Chance of killing Medusa, by role, for a typical player of the pool. Hollow circles are the raw rates.*

Take a human Samurai. You are fast from turn 1 (only Monks share that), you begin in splint mail, and the katana can be trained to Expert. The bow and a stack of ya let you kill floating eyes, cockatrices and gas spores from a distance, which is how you want to meet all three ([the opening turns](#the-opening-turns)). For a typical player Samurai reach Medusa more often than any other role (7.1%, against 5.2% for Valkyries and 2.8% for Wizards) and ascend in about 2.7% of games, against 1.9% for Valkyries and 1.4% for Wizards. The raw numbers make the Valkyrie look worse than she is, because she is the role beginners pick. I would still choose speed and a real weapon, and take a Valkyrie second.

Caveman's raw 5.0% ascension rate comes from 317 games and from players who had already ascended other roles; adjusted for the player, it is about the same as Samurai, Rogue and Barbarian. Wizards make up the most ascensions (54) because so many people play them, not because they win often.

### The first twenty thousand turns belong to Dlvl 1 through 8

<!-- audit
2026-12-25:
- human rows from ybc/ASCENSION_GAP_REVIEW.md section 1: NAO calibration corpus, 60,384 checkpoints from 8,839 games, 89 ascended games with depth rows; rows are sparse samples from ttyrecs and all roles, "shapes, not exact values"
- later human figures, same file: Medusa arrival XL 15-20, AC -20 to -35; invocation XL 25-30, 300-500 max HP, AC about -24
- NAO ascension turns: median 56,967, quartiles 46,178 and 69,138 (335 ascensions, data/analysis.json)
-->
Winning is slow at the start. These are human ascenders, sampled from recordings at several points of the game:

| Game turn | Depth | XL | AC |
|---|---|---|---|
| 5,000 to 10,000 | Dlvl 6 | 7 | 1 |
| 10,000 to 15,000 | Dlvl 6 | 9 | 1 |
| 15,000 to 20,000 | Dlvl 7 | 10 | -1 |
| 20,000 to 25,000 | Dlvl 7.5 | 9 | -8.5 |

These are medians over all roles, from sparse samples of about 89 ascended games, so they give the shape and not exact values. The shape: ascenders stay above Dlvl 8 for the first 20,000 to 25,000 turns, working through Sokoban, the Mines and the Oracle. Only then does their AC fall to -20 or below and their depth climb. They reach Medusa at level 15 to 20 and AC -20 to -35, and the invocation at level 25 to 30 with 300 to 500 HP. The median ascension in the NAO data takes 56,967 turns. Do not dive to get ahead of that schedule.

### Dlvl 1 to 4: clear them

Explore every room, fight at corridor mouths, and keep the pet beside you. Aim for experience level 5 before you leave the top of the dungeon, and note where the stairs are on each level, because you will come back. The method is in [the opening turns](#the-opening-turns), and the mistakes that cost the most this early, mounting, old corpses, gas spores, unknown potions, are in [mistakes that feel safe](#mistakes-that-feel-safe).

### Sokoban, then Minetown, then Mines' End

<!-- audit
2026-12-25:
- 335 ascensions in the cohort: 333 killed Medusa, 333 entered Sokoban, 297 (88.7%) got the Sokoban prize, 296 (88.4%) the Mines' End luckstone, 335 reached Minetown and entered a temple; all committed games: 6.3% and 6.8% (data/analysis.json funnel; xlogfile achieveX)
- priest.c, 5.0: the suggested donation is peak experience level times a random 150-250, shown at the prompt; protection comes from an offer of at least twice the suggested amount (and below three times), several points if the offer is much larger (priest.c:628-700)
- Sokoban prize is a bag of holding 75% or an amulet of reflection 25% (Companion audit 1855); entrance on the level below the Oracle (dungeon.lua)
-->
Nearly every ascender did both side branches: of the 335 ascensions, 297 took the Sokoban prize and 296 the Mines' End luckstone. Across all committed games the rates are 6.3% and 6.8%. I read that as a requirement. Do Sokoban first, from the level below the Oracle ([Mines, Sokoban and the order to do them](#mines-sokoban-and-the-order-to-do-them)). The prize is a bag of holding or an amulet of reflection, and the puzzle cannot be lost to a bad roll. Then go to Minetown with your gold. In 5.0 the temple priest names two donation amounts at the prompt, scaled to the highest level you have reached, and the larger one buys protection: give the larger one, and do it again whenever you have the gold. Finish with Mines' End and the luckstone.

### Dlvl 5 to 20: three things before Medusa

Back in the main dungeon, collect in this order: magic resistance ([resistances and what needs what](#resistances-and-what-needs-what)); armor that takes you to about AC -10 ([armor, AC and enchanting](#armor-ac-and-enchanting)); and a way past Medusa's gaze. Work out what your finds are by price and by testing ([identification without scrolls of identify](#identification-without-scrolls-of-identify)). Use an altar of your own alignment for BUC and for prayer, and keep the prayer routine strict: once per thousand turns and only when truly low ([luck, prayer and altars](#luck-prayer-and-altars)).

Put your skill slots into the katana until it is Expert, then the bow, and spend attribute gains where [skills, attributes and spells](#skills-attributes-and-spells) says. Keep the pet while it can keep up. It is worth more than a level on Dlvl 3 and worth little by Dlvl 15.

### Medusa and the Castle

<!-- audit
2026-12-25:
- Medusa's gaze: a reflecting hero turns her to stone (mhitu.c:1722-1747); if she cannot see, or you cannot see her, there is no gaze (mhitu.c:1705-1721)
- 333 of 335 ascenders killed Medusa; 119 learned the drawbridge tune (xlogfile achieveX); 3.96% of all committed games kill Medusa (funnel)
-->
Only 4.0% of games kill Medusa, and 333 of the 335 ascenders did. Cross with reflection, which in 5.0 turns her gaze back on her, or with a blindfold and telepathy, and cross the water by levitation or water walking, not by hoping ([Medusa, the Castle and the way down](#medusa-the-castle-and-the-way-down)). The Castle is the second gate and gives the wand of wishing. Spend the wishes from the list in [wishes](#wishes). The median ascender made 5 wishes and 26 of the 335 made none, so the wand matters but is not a requirement.

### Gehennom

<!-- audit
2026-12-25:
- funnel: 575 of 17,558 games entered Gehennom (3.3%), 420 performed the invocation (2.4%), 335 ascended
-->
Only 3.3% of games get this far, and of the 420 that performed the invocation, 335 ascended, so the people who reach it mostly finish. Go down with your escapes in hand and your prayer clear ([Gehennom](#gehennom)). Collect the Bell, the Candelabrum and the Book in whatever order the levels allow, and don't clear what you can cross.

### The invocation and the Planes

Rest first, then do the ritual, take the Amulet, and climb. The Planes come next and are covered in [the invocation and the planes](#the-invocation-and-the-planes). Bring everything you saved.

### What to skip

<!-- audit
2026-12-25:
- 152 of 335 ascenders entered the Big Room (xlogfile achieveX); it exists in only some dungeons
-->
Skip the Big Room unless you land in it: 152 of the 335 ascenders entered it, and it is not in every dungeon. Skip fountain quaffing and dipping for anything but Excalibur. Skip polymorph, and skip every shortcut that costs Luck. Skip raising pets for their own sake. None of these is on the route, and each is in [mistakes that feel safe](#mistakes-that-feel-safe).

### The one-page checklist

| When | Do this | Chapter |
|---|---|---|
| Before turn 1 | Install the nethackrc; start a human Samurai | [the nethackrc](#nethackrc) |
| Dlvl 1-4 | Explore every room; fight at corridors; reach XL 5 | [the opening turns](#the-opening-turns) |
| Dlvl 2-4 | Find the Mines branch, but do not go in yet | [Mines, Sokoban and the order](#mines-sokoban-and-the-order-to-do-them) |
| Below the Oracle | Climb Sokoban to the prize | [Mines, Sokoban and the order](#mines-sokoban-and-the-order-to-do-them) |
| Minetown | Donate the larger suggested amount; repeat | [armor, AC and enchanting](#armor-ac-and-enchanting) |
| Mines' End | Take the luckstone | [luck, prayer and altars](#luck-prayer-and-altars) |
| Dlvl 5-20 | Magic resistance, AC -10, an altar, identify by price | [resistances](#resistances-and-what-needs-what), [identification](#identification-without-scrolls-of-identify) |
| Always | Pray once per thousand turns, only when truly low | [luck, prayer and altars](#luck-prayer-and-altars) |
| Skill slots | Katana to Expert, then bow | [skills, attributes and spells](#skills-attributes-and-spells) |
| Medusa | Reflection or blindfold; levitation or water walking | [Medusa, the Castle and the way down](#medusa-the-castle-and-the-way-down) |
| Castle | Take the wand of wishing; spend the wishes in order | [wishes](#wishes) |
| Gehennom | Bell, Candelabrum, Book; keep escapes | [Gehennom](#gehennom) |
| Sanctum | Full health, invoke, take the Amulet, climb | [the invocation and the planes](#the-invocation-and-the-planes) |
