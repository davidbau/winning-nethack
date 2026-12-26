# Tricks catalog summary

Notes:
- Livelog = dumplog "Major events" lines ("<turn>: <text>"); 'livelog turn: yes' means a turn-stamped line exists for at least one signal of the trick. Only a subset of C livelog events reach NAO dumplogs (conduct-type events such as first pet, first polymorph, rejected atheism are NOT present in the 954 dumplogs).
- xlog conductX tokens are listed for conducts KEPT; absence of a token means the conduct was broken (e.g. no "polyless" = polymorphed an object).
- "signals" with verified:false are not confirmed against the C source.
- Dumplog "Final Attributes" lines are end-state; "Background" holds Basics (AC, autopickup).

129 entries; easy 77, partial 34, hard/none 18. Data: tricks.json.

| id | name | importance | detectability | livelog turn | main signal |
|---|---|---|---|---|---|
| pet_keep_starting_pet | Keep the starting pet alive and with you | 2 (useful) | hard/none | no | messages: You have a sad feeling for a moment, then it passes\. |
| pet_curse_test | Drop-and-watch pet curse test | 1 (minor) | partial | no | messages: reluctantly (onto/over)  |
| pet_magic_whistle | Use a magic whistle to pull the pet along | 1 (minor) | partial | no | messages: You produce a strange whistling sound\. |
| pet_feed_tripe | Feed the pet (tripe, meat) to keep it tame and grow it | 1 (minor) | hard/none | no | messages: (devours/eats)  |
| pet_shoplift | Pet-shoplifting | 1 (minor) | hard/none | no | (none) |
| pet_new_tame | Tame new pets (taming scroll/spell, thrown food) | 2 (useful) | partial | no | dumplog Spells: charm monster |
| pet_polymorph_upgrade | Polymorph the pet into a stronger form | 1 (minor) | hard/none | no | dumplog Inventory: wand of polymorph |
| pet_altar_revival | Revive a dead pet at a co-aligned altar by praying | 1 (minor) | hard/none | no | (none) |
| pet_riding | Ride a steed (Knight pony, saddled warhorse) | 1 (minor) | partial | no | dumplog Skills: riding +\[(Basic/Skilled/Expert)\] |
| mines_early_entry | Enter the Gnomish Mines | 2 (useful) | easy | yes | xlog: entered_the_gnomish_mines |
| minetown_visit | Reach Minetown (temple, shops, altar) | 2 (useful) | easy | yes | xlog: entered_mine_town |
| mines_end_luckstone | Get the Mines' End luckstone | 3 (essential) | easy | yes | xlog: obtained_the_luckstone_from_the_mines |
| sokoban_climb | Climb Sokoban | 3 (essential) | easy | yes | xlog: entered_sokoban/obtained_the_sokoban_prize |
| sokoban_prize_choice | Which Sokoban prize: bag of holding vs amulet of reflection | 1 (minor) | easy | yes | livelog: ^acquired the Sokoban (bag of holding/amulet of reflection)$ |
| sokoban_rules_clean | Solve Sokoban without breaking rules | 2 (useful) | easy | no | dumplog Voluntary challenges: You did not violate any of the special Sokoban rules\./You v |
| oracle_consult | Consult the Oracle | 1 (minor) | easy | yes | xlog: consulted_the_oracle |
| quest_early_entry | Do the Quest early (portal at XL 14, quest leader access) | 3 (essential) | easy | yes | livelog: ^entered Home (\d+), the Quest$ |
| fort_ludios | Visit Fort Ludios | 1 (minor) | partial | yes | dumplog dungeon overview: Fort Ludios |
| medusa_reflection | Kill Medusa with reflection (or by reflecting her gaze) | 3 (essential) | partial | yes | messages: Medusa's gaze is reflected by your  |
| medusa_blindfold | Cross to Medusa blindfolded (or with telepathy) | 2 (useful) | partial | no | dumplog Inventory: blindfold/towel |
| medusa_water_crossing | Cross Medusa's water (levitation, water walking, ice, earth) | 1 (minor) | hard/none | no | dumplog Inventory: levitation/water walking/wand of cold |
| perseus_statue | Break the Perseus statue for its gear | 2 (useful) | hard/none | no | dumplog Inventory: shield of reflection/levitation boots |
| castle_wand_of_wishing | Take the Castle wand of wishing (and wrest/recharge it) | 3 (essential) | easy | yes | livelog: ^wished for "(.*)", got "(.*)"$ |
| castle_tune | Learn the Castle drawbridge tune (Mastermind or prayer) | 1 (minor) | easy | no | xlog: learned_castle_drawbridge_tune |
| demon_prince_bribe | Bribe a demon prince for safe passage | 2 (useful) | easy | yes | livelog: ^bribed (.+) with (\d+) zorkmids? for safe passage$ |
| vlad_tower_candelabrum | Kill Vlad for the Candelabrum | 3 (essential) | easy | yes | livelog: ^destroyed Vlad the Impaler$ |
| amulet_pickup_wish | Take the free wish when picking up the Amulet of Yendor | 2 (useful) | easy | yes | livelog: ^acquired The Amulet of Yendor$ |
| invocation_ritual | Perform the invocation and reach the Sanctum | 3 (essential) | easy | yes | livelog: ^performed the invocation$ |
| ascension_run_planes | Ascend through the Elemental Planes to the Astral | 3 (essential) | easy | yes | livelog: ^entered (the Elemental Planes/Plane of (Earth/Air/Fire/Water)/the Astral Plane)$ |
| shop_price_identify | Price-identify items by shopkeeper quotes | 3 (essential) | partial | no | messages: \(for sale, \d+ zorkmids?\) |
| shop_sell_for_gold_big | Sell more than N zorkmids to shopkeepers (gold funding) | 2 (useful) | easy | no | messages: You sold .* for (\d+) gold pieces? |
| shop_buy_big | Buy expensive items (over N zorkmids) | 2 (useful) | easy | no | messages: You bought .* for (\d+) gold pieces? |
| shop_credit_bank | Use shop credit or sell to a broke shopkeeper | 1 (minor) | partial | no | messages: cannot pay you at present |
| shop_gem_sale_id | Identify gems by offering them to shopkeepers | 1 (minor) | hard/none | no | messages: offers( only)? \d+ gold pieces? for  |
| shop_steal_dig_out | Rob a shop (dig out / teleport out) | 1 (minor) | easy | yes | livelog: ^stole (\d+) zorkmids worth of merchandise from (.+)$ |
| shopkeeper_kill | Kill a shopkeeper | 1 (minor) | easy | yes | livelog: ^(.+), the (.+) (proprietor/proprietrix), has been killed$ |
| shop_pick_axe_entry | Digging in shops / pick-axe handling | 1 (minor) | hard/none | no | (none) |
| vault_gold_guard_out | Take vault gold and follow the guard out | 2 (useful) | easy | no | messages: Suddenly one of the Vault's (guards/guard) enters! |
| vault_dig_in | Dig into the vault with a pick-axe or wand of digging | 1 (minor) | hard/none | no | messages: You dig a (pit/hole) (in/through) the  |
| ad_aerarium_vault_teleporter | Use an "ad aerarium" closet (vault teleporter) | 1 (minor) | partial | no | messages: You read: "ad aerarium" |
| priest_donate_protection | Buy protection from a temple priest | 3 (essential) | easy | no | messages: Thou hast been rewarded for thy devotion\. |
| protection_donation_early_stacking | Donate repeatedly at Minetown each Mines trip | 2 (useful) | partial | no | messages: Thou hast been rewarded for thy devotion\. |
| pray_emergency | Pray when HP < 1/7 or other major trouble | 3 (essential) | partial | no | messages: You are surrounded by a shimmering light\. |
| pray_gehennom_failure | Praying in Gehennom (a mistake) | 1 (minor) | easy | no | messages: Since you are in Gehennom, .* can't help you\. |
| prayer_timeout_knowledge | Learn the prayer timeout from sacrifice messages | 2 (useful) | easy | no | messages: You have a hopeful feeling\. |
| sacrifice_for_artifact | Sacrifice fresh corpses for an artifact gift | 3 (essential) | easy | yes | livelog: ^was bestowed with (.+?) by (.+)$ |
| sacrifice_first_gift_time | First artifact gift by turn N | 2 (useful) | easy | yes | livelog: ^was bestowed with (.+?) by (.+)$ |
| altar_buc_test | BUC-test items on an altar | 3 (essential) | partial | no | messages: There is an? (amber/black) flash as .* hits the altar\. |
| holy_water_making | Make holy water at an altar (pray with water on it) | 3 (essential) | easy | no | messages: (The/One of the/Some of the) potions? on the altar glows? light blue for a momen |
| holy_water_dip_bless | Dip items into holy water (bless/uncurse) | 3 (essential) | easy | no | messages: (glows/glow) (with an? )?(amber/light blue) |
| altar_conversion | Convert an altar | 1 (minor) | hard/none | no | (none) |
| crowning | Get crowned by your god (alignment 20+, Luck 10+ prayer) | 3 (essential) | easy | yes | livelog: ^was crowned "?(.+?)"? by (.+)$ |
| excalibur_dip | Dip a long sword in a fountain for Excalibur (XL 5, lawful) | 3 (essential) | easy | yes | livelog: ^was given Excalibur by the Lady of the Lake$ |
| fountain_quaff_wish | Quaff from fountains hoping for a water demon wish | 1 (minor) | partial | no | messages: Grateful for (his/her/its) release, (he/she/it) grants you a wish! |
| throne_sit | Sit on thrones hoping for wishes/genocide | 1 (minor) | partial | no | messages: For what do you wish\? |
| vlad_throne_wish | Sit on Vlad's throne for a guaranteed wish | 2 (useful) | partial | yes | livelog: ^wished for "(.*)", got "(.*)"$ |
| magic_lamp_wish | Rub a blessed magic lamp for a wish | 2 (useful) | partial | no | messages: In a cloud of smoke, .* emerges! |
| wish_choices | What was wished for (dragon scale mail, speed boots, etc.) | 3 (essential) | easy | yes | livelog: ^wished for "(.*)", got "(.*)"$ |
| wish_magic_marker | Wish for a magic marker | 2 (useful) | easy | yes | livelog: ^wished for "[^"]*magic marker", got " |
| wish_artifact | Wish for an artifact (e.g. Grayswandir) | 2 (useful) | easy | yes | livelog: ^made (his/her/their) first artifact wish - "(.*)", got "(.*)"$ |
| wish_charging_recharge_wand | Scroll of charging used on the wand of wishing (once) | 2 (useful) | partial | no | messages: You feel charged up! |
| engrave_test_wands | Engrave-test unknown wands | 3 (essential) | easy | no | messages: The bugs on the .* (slow down/speed up/stop moving)! |
| sink_ring_test | Identify rings by dropping them down a sink | 2 (useful) | easy | no | messages: You drop .* down the drain\. |
| sink_potion_dip | Dip potions into a sink for hints | 1 (minor) | partial | no | messages: It leaves an oily film on the basin\. |
| sink_kick | Kick sinks for a ring or black pudding | 1 (minor) | partial | no | messages: Klunk! |
| gray_stone_tests | Test gray stones (kick, price, rub) before picking up | 2 (useful) | hard/none | no | dumplog Inventory: luckstone/touchstone/flint stone/loadstone |
| call_and_name_items | Name and call identified items (#name / call) | 1 (minor) | partial | no | dumplog Inventory: (called/named) [A-Za-z ]+ |
| level_annotate | Annotate levels with #annotate (stash, altar, etc.) | 1 (minor) | easy | no | dumplog dungeon overview: ^ +Level \d+: "[^"]+" |
| autopickup_options | Tune autopickup and options | 1 (minor) | easy | no | dumplog Background: Autopickup was (off/on)( for .*)?\. |
| genocide_liches | Genocide liches (class L) with blessed scroll | 3 (essential) | easy | yes | livelog: ^(performed (his/her/their) first genocide \(class L\)/genocided class L)$ |
| genocide_sea_monsters | Genocide ; (sea monsters) for the Plane of Water | 2 (useful) | easy | yes | livelog: ^genocided class ;$ |
| genocide_mind_flayers | Genocide mind flayers (and masters) | 2 (useful) | easy | yes | livelog: ^(genocided (class h/mind flayers/master mind flayers)/performed (his/her/their)  |
| genocide_disenchanters | Genocide disenchanters / class R | 2 (useful) | easy | yes | livelog: ^(genocided (class R/disenchanters)/performed (his/her/their) first genocide \((c |
| genocide_other_choices | Other genocide targets (green slimes, nagas, vortices, etc.) | 1 (minor) | easy | yes | livelog: ^genocided (.+)$ |
| genocide_first_time | Time of first genocide | 1 (minor) | easy | yes | livelog: ^performed (his/her/their) first genocide \((.+)\)$ |
| genocide_blessed_vs_cursed_reverse | Reverse genocide (cursed scroll) for wraiths/pets | 1 (minor) | hard/none | no | dumplog Inventory: cursed scrolls? of genocide |
| wraith_farming | Farm wraiths for experience levels | 1 (minor) | partial | yes | messages: You feel more experienced\. |
| scroll_scare_monster | Stand on a scroll of scare monster (never pick it up twice) | 2 (useful) | partial | no | messages: The scroll turns to dust as you pick it up\. |
| elbereth_engrave | Engrave Elbereth in the dust | 3 (essential) | partial | no | messages: You write in the dust with your fingertip\. |
| cockatrice_weapon | Use a cockatrice corpse as a weapon (with gloves) | 1 (minor) | partial | yes | messages: turns to stone! |
| stoning_cure_lizard | Carry a lizard corpse for stoning | 3 (essential) | easy | yes | messages: You are slowing down\. |
| amulet_life_saving | Wear an amulet of life saving | 3 (essential) | easy | yes | dumplog Final Attributes: Your life would have been saved\. |
| gather_reflection | Have reflection | 3 (essential) | easy | yes | dumplog Final Attributes: You had reflection\. |
| gather_magic_resistance | Have magic resistance | 3 (essential) | easy | no | dumplog Final Attributes: You were magic-protected\. |
| gather_core_resistances | Complete resistance set (fire, cold, shock, sleep, poison, disintegration) | 2 (useful) | easy | no | dumplog Final Attributes: You were (fire/cold/sleep/shock/poison/disintegration) resistant |
| gather_speed | Be very fast (speed boots, potion, DSM) | 3 (essential) | easy | no | dumplog Final Attributes: You were (very )?fast\. |
| gather_free_action | Have free action | 3 (essential) | easy | no | dumplog Final Attributes: You had free action\. |
| gather_telepathy | Eat a floating eye corpse for telepathy | 3 (essential) | partial | no | messages: You feel a strange mental acuity\. |
| ring_of_conflict | Wear a ring of conflict in tough fights | 2 (useful) | partial | no | dumplog Final Attributes: You caused conflict\. |
| bag_of_holding_use | Use a bag of holding (and avoid blowing it up) | 3 (essential) | easy | yes | dumplog Inventory: bag of holding containing (\d+) items? |
| magic_marker_writing | Write scrolls with a magic marker | 3 (essential) | partial | yes | dumplog Inventory: magic marker |
| unicorn_horn_blessed | Carry and bless a unicorn horn | 3 (essential) | easy | no | dumplog Inventory: unicorn horn |
| unicorn_gem_luck | Throw gems to co-aligned unicorns for Luck | 3 (essential) | easy | no | messages: (gratefully/graciously/hesitatingly) accepts your gift\. |
| luckstone_carry_and_bless | Carry a (blessed) luckstone out of containers | 3 (essential) | easy | yes | dumplog Inventory: (blessed/uncursed/cursed) ?luckstone |
| luck_calendar | Play on full moon / avoid Friday the 13th | 1 (minor) | easy | no | messages: You are lucky!  Full moon tonight\. |
| scroll_charging_use | Read scroll of charging for wands/tools | 2 (useful) | partial | no | messages: You feel charged up! |
| wand_wresting | Wrest a last charge from an empty wand | 2 (useful) | easy | no | messages: You wrest one last charge from the worn-out wand\. |
| wand_of_digging_descend | Dig down with a wand of digging or pick-axe | 3 (essential) | partial | no | messages: You dig a hole through the (floor/ground)\. |
| trapdoor_hole_descend | Use trap doors and holes to descend | 2 (useful) | partial | no | messages: A trap door opens up under you! |
| level_teleport_trick | Use cursed or confused scrolls of teleportation for level teleport | 2 (useful) | partial | no | messages: To what level do you want to teleport\? |
| teleport_control_use | Have teleport control | 2 (useful) | easy | no | dumplog Final Attributes: You had teleport control\. |
| polypile_items | Polymorph objects (polypiling) with wand/trap | 2 (useful) | easy | no | dumplog Voluntary challenges: You polymorphed (\d+) items?\. |
| self_polymorph | Polymorph yourself (control / traps / wand) | 2 (useful) | easy | no | dumplog Voluntary challenges: You changed form (\d+/once/twice) times?\. |
| pudding_farming | Farm puddings for XP and items | 1 (minor) | partial | no | messages: divides as you hit it |
| two_weapon_combat | Two-weapon combat | 2 (useful) | easy | no | dumplog Final Status: You were wielding two weapons at once\. |
| skill_enhancement_choices | Enhance skills to Expert/Skilled | 2 (useful) | easy | no | dumplog Skills: \[(Basic/Skilled/Expert/Master/Grand Master)\] |
| spellcasting_attack | Learn and use attack spells (force bolt, finger of death, chain lightning) | 2 (useful) | easy | no | dumplog Spells: ^ +[a-z ]+ +\d +[a-z]+ +\d+% + |
| armor_proofing | Grease, rustproof or fireproof armor and weapons | 2 (useful) | easy | no | dumplog Inventory: greased/rustproof/fireproof/rotproof/corrodeproof |
| armor_ac_stacking | Stack AC (low AC build) | 2 (useful) | easy | no | dumplog Background: Your armor class was (-?\d+)\. |
| dragon_scale_mail | Wear dragon scale mail (gray, silver) | 3 (essential) | easy | yes | dumplog Inventory: dragon scale mail \(being worn\) |
| weapon_artifact_use | Wield a strong artifact (Excalibur, Mjollnir, etc.) | 3 (essential) | easy | yes | dumplog Inventory: the (blessed/uncursed/cursed)? ?(rustproof )?(\+\d+ )?[A-Z][A-Za-z' ]+  |
| name_sting_orcrist | Name an elven dagger/broadsword Sting/Orcrist | 2 (useful) | easy | yes | livelog: ^chose (an/a) (.+) to be named "(.+)"$ |
| read_discworld_novel | Read a Discworld novel (tribute achievement) | 1 (minor) | easy | yes | xlog: read_a_discworld_novel |
| enter_big_room | Enter the Big Room | 1 (minor) | easy | yes | xlog: entered_bigroom |
| conduct_atheist | Never pray (atheist) vs praying | 3 (essential) | easy | no | dumplog Voluntary challenges: You were an atheist\. |
| conduct_weaponless_pacifist | Weaponless / pacifist styles | 1 (minor) | easy | no | dumplog Voluntary challenges: You never hit with a wielded weapon\./You were a pacifist\. |
| conduct_vegetarian | Vegetarian/vegan eating | 1 (minor) | easy | no | dumplog Voluntary challenges: You followed a strict vegan diet\./You were a vegetarian\. |
| conduct_illiterate_wishless_genocideless | Other restrictive conducts (illiterate, wishless, genocideless, petless, pauper) | 1 (minor) | easy | no | xlog: illiterate/wishless/artiwishless/genocideless/polyless/polyselfless/petless/pauper/n |
| bones_levels | Visit (and loot) bones levels | 1 (minor) | easy | no | dumplog Miscellaneous: You encountered (\d+) bones? levels?\. |
| turn_undead | Use #turn undead (Knights, Priests) | 1 (minor) | hard/none | no | dumplog Voluntary challenges: atheist |
| potion_of_speed_and_gain_ability | Save potions of gain ability/speed; bless them first | 1 (minor) | hard/none | no | dumplog Inventory: potions? of (gain ability/speed/gain level/full healing/extra healing) |
| healing_potion_hoarding | Hoard extra/full healing for Gehennom | 1 (minor) | easy | no | dumplog Inventory: potions? of (extra/full) healing |
| alchemy_potion_chain | Alchemy by dipping (potions to holy water / healing chain) | 1 (minor) | hard/none | no | dumplog Inventory: alchemy smock |
| stinking_cloud_use | Read stinking cloud for crowd control | 1 (minor) | partial | no | messages: You have found a scroll of stinking cloud! |
| magic_mapping_use | Read magic mapping in mazes | 1 (minor) | easy | no | dumplog Inventory: scrolls? of magic mapping |
| enchant_armor_weapon_cap | Enchant armor/weapon up to safe caps (+3 armor, +5 weapon) | 2 (useful) | easy | no | dumplog Inventory: \+(\d+)  |
| remove_curse_stock | Carry remove curse/holy water | 1 (minor) | easy | no | dumplog Inventory: scrolls? of remove curse |
| use_of_boulder_fort | Boulder fort (surround with boulders using scroll of earth) | 1 (minor) | hard/none | no | dumplog Inventory: scrolls? of earth |
| use_travel_and_shortcuts | Use travel, counts and shortcuts | 1 (minor) | hard/none | no | (none) |
