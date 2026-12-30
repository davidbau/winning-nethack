#!/usr/bin/env python3
"""What the in-combat actions are: the item, tool, wand, scroll, potion, missile or spell behind each "apply", "zap",
"read", "quaff", "throw", "fire", "wield", "cast" and the other verbs in combat episodes, strong players against
ordinary ones (and a ybc panel).  Recordings have no keys; every item is read from the screens.

usage (quadro, from a directory holding the briefing's tools):
  combat_actions_scan.py scan LIST OUTDIR SHARD NSHARDS       replay ttyrecs (combat_scan.py: messages, samples, menus)
  combat_actions_scan.py extract SCANDIR ROWS.jsonl [YBC_SCANDIR]   one row per in-combat action, with item and context
  combat_actions_scan.py tabulate ROWS.jsonl OUT.json         tables with account-resampled 90% intervals
  combat_actions_scan.py report OUT.json OUT.md               markdown
  combat_actions_scan.py unresolved ROWS.jsonl [verb]         the most common unresolved first messages (for new rules)

How an item is read (the "how" field of a row):
  msg    the messages the game printed after the prompt ("Do what with your bag of holding?", "You are now wearing a
         blindfold", "The dagger hits the jackal", "You feel better", a spell ray, ...)
  inv    the letters the prompt offered ("[hks-uzU-WZ or ?*]") looked up in the per-game letter map (inventory menus,
         the "?" lists at item prompts, pickup and wield messages); used when exactly one offered item can do it
  quiver the item shown as "(in quiver)" or "(at the ready)" in the letter map, for a fire command with no message
  pw     for a spell, the Pw the status line lost across the cast (5 per spell level) matched to the spell menu
  none   no message and no single candidate: the row is "unresolved"
"""
import bisect, collections, json, math, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl

PROMPT_KINDS = ('throw', 'fire_q', 'zap', 'read', 'quaff', 'apply', 'eat', 'wield', 'xswap', 'pray', 'elbereth', 'engrave_q')
CL_KINDS = {'throw': {'throw'}, 'fire': {'fire_q', 'direction', 'shoot'}, 'zap': {'zap'}, 'read': {'read'}, 'quaff': {'quaff'},
            'apply': {'apply'}, 'eat': {'eat'}, 'wield': {'wield'}, 'xswap': {'xswap'}, 'pray': {'pray'},
            'elbereth': {'elbereth'}, 'kick': {'direction'}}
EXTRA_PROMPT = re.compile(r'^What do you want to (wear|put on|take off|remove|drop|rub|dip|ready|tip)\b')
EXT_CMD = re.compile(r'^# (\w[\w\- ]*)$')
INV_LINE = re.compile(r'^([a-zA-Z$#]) - (.+?)\.?$')
OFFER = re.compile(r'\[([^\]]*?) or \?\*\]')
STAGES, XLS = ca_stages = None, None
DLVL_BANDS = [(1, 4, 'Dlvl 1-4'), (5, 9, 'Dlvl 5-9'), (10, 14, 'Dlvl 10-14'), (15, 24, 'Dlvl 15-24'), (25, 999, 'Dlvl 25+')]
XL_BANDS = [(1, 5, 'XL 1-5'), (6, 9, 'XL 6-9'), (10, 13, 'XL 10-13'), (14, 99, 'XL 14+')]


def band(v, bands):
    if v is None: return None
    for lo, hi, n in bands:
        if lo <= v <= hi: return n
    return None


# ------------------------------------------------------------------------------------------------ item rules
# (regex on one top-line message, family, label).  The first message (in order) that matches any rule, taking
# the rules in order for that message, decides.  family groups labels for the tables.
def R(rx, fam, lab, flags=0):
    return (re.compile(rx, flags), fam, lab)


APPLY_RULES = [
    R(r'^Do what with (?:your |the )?(?:.*bag of tricks)', 'bag of tricks', 'bag of tricks'),
    R(r'^Do what with (?:your |the )?(.+?)\?$', 'bag/sack/chest', 'bag, sack or chest'),
    R(r'^(?:Put in|Take out) what', 'bag/sack/chest', 'bag, sack or chest'),
    R(r'^In what direction do you want to (?:dig|chop)', 'digging tool', 'pick-axe, mattock or axe'),
    R(r'^You now wield .*(?:pick-axe|mattock|\baxe)\b', 'digging tool', 'pick-axe, mattock or axe'),
    R(r'^You (?:start|continue) (?:digging|chipping)|^You dig (?:a pit|a hole|through)|^You loosen a rock|You cannot reach the floor', 'digging tool', 'pick-axe, mattock or axe'),
    R(r'^You (?:are|were) now wearing a blindfold|^You (?:are now|were) wearing an? .*blindfold|^You were wearing an? .*(?:blindfold|towel)|^You are now wearing an? .*(?:blindfold|towel)', 'blindfold/towel', 'blindfold or towel (put on, take off)'),
    R(r'^You wipe|^Your (?:hands|face) (?:are|is)|^You have (?:got )?no (?:cream|slime)', 'blindfold/towel', 'towel'),
    R(r'^You can see again\.$|^You feel less confused now|^You feel a bit steadier now|^Everything looks SO boring now|^You feel (?:better|cured)\.$|^You are no longer (?:sick|ill)|^You feel (?:much )?less (?:sick|ill)|^You feel your (?:mind|head) clear', 'unicorn horn', 'unicorn horn (cure)'),
    R(r'^Nothing seems to happen\.$', 'unicorn horn', 'unicorn horn (nothing to cure)'),
    R(r'^Your .*(?:lamp|lantern|candle|candelabrum).* (?:is|are) now (?:on|off|lit)|^(?:You light|You snuff|You extinguish)|^Your (?:lamp|lantern) (?:is now|flickers|has run)|^This .* has no oil|^You see no reason|^Your .*candle', 'lamp/candle', 'lamp or candle'),
    R(r'^You produce a high whistling sound', 'whistle', 'tin whistle'),
    R(r'^You produce a strange whistling sound|^Two creatures shift locations|^You (?:also )?summon', 'whistle', 'magic whistle'),
    R(r'^Improvise\?|^You start playing your|^You pound on the drum|^Play the passtune|^You (?:extract|produce|beat|blow|strum|pluck)\b.*(?:sound|noise|row|melody|tune)|^You (?:play|toot|bang)|^You (?:extract|produce) (?:a|an) .*(?:sound|noise)', 'instrument', 'musical instrument'),
    R(r'^Status of |^You hear your heart beat|^You hear nothing special|^You hear (?:the )?(?:heart|faint|a heart)|^You (?:hear|listen).*(?:heartbeat|stethoscope)|^You determine that', 'stethoscope', 'stethoscope'),
    R(r'(?i:lock it\?)|(?i:unlock it\?)|You succeed in (?:un)?locking|You succeed in picking|You (?:start|begin) (?:un)?locking|You (?:start|begin) picking|picking? the lock|You (?:lock|unlock)', 'key/lock pick', 'key, lock pick or credit card'),
    R(r'^Where do you want to hit\?', 'polearm', 'polearm, lance or grappling hook'),
    R(r'^You (?:begin|start) (?:tinning|to tin)|^You succeed in tinning|^There is .* corpse here; tin it|^You tin ', 'tinning kit', 'tinning kit'),
    R(r'admires|reflection|your mirror|You reflect|You look as|^The .* (?:is|are) (?:frightened|scared)', 'mirror', 'mirror'),
    R(r'camera|take a picture|flash of light|is blinded by the flash|The flash', 'camera', 'expensive camera'),
    R(r'leash|You (?:slip|remove) (?:a|the) leash|You cannot (?:leash|reach)', 'leash', 'leash'),
    R(r'bullwhip|You (?:flick|wrap|crack)|You lash|your whip', 'whip', 'bullwhip'),
    R(r'^What do you want to write on|^What type of (?:scroll|spellbook) do you want to write|marker', 'marker', 'magic marker'),
    R(r'tin opener|opening the tin|^You (?:ring|jingle)|bell', 'bell', 'bell'),
    R(r'crystal ball|^You peer|^You (?:gaze|look) into', 'crystal ball', 'crystal ball'),
    R(r'figurine|^You (?:set|place|put) .* (?:down|figurine)', 'figurine', 'figurine'),
    R(r'Are you really sure you want to break|You break the wand|You are caught in the (?:blast|explosion)|The wand (?:explodes|is too worn)|^You apply the wand', 'wand (broken)', 'wand broken or applied'),
    R(r'^You (?:cover|smear|grease)|grease', 'grease', 'can of grease'),
    R(r'^You are wielding|You now wield|^Never mind\.$|^You don\'t have that object|Sorry, I don\'t know how to use that', 'cancelled', 'cancelled or no such item'),
    R(r'^In what direction\?$', 'directional tool', 'directional tool, effect not shown'),
    R(r'^Nothing happens\.$', 'nothing happens', 'tool or wand with no visible effect'),
]

ZAP_RULES = [
    R(r'^(?:That is a silly thing to zap|You don\'t have that object|Never mind)', 'cancelled', 'cancelled or no such item'),
    R(r'^Nothing (?:else )?happens\.$|^You wrest|^The wand is too worn out|^You feel a tingling', 'nothing', 'no effect (empty or wand of nothing)'),
    R(r'^The (?:magic missile|sleep ray|death ray|bolt of (?:fire|cold|lightning)|blast of (?:fire|frost|lightning|sleep|disintegration|poison)|ray|poison gas|lightning|fireball|frost|spell|wand) (?:hits|misses|whizzes by|bounces|is reflected|zaps)', None, None),
    R(r'^You (?:are|get) (?:blinded|dazzled) by the (?:flash|lightning)|^You are blinded by the flash', 'lightning', 'wand of lightning'),
    R(r'^The bugs on the (?:ground|floor) stop moving|^You (?:hear|feel) .*(?:sleepy)|^The .* (?:falls|fell) asleep', 'sleep or death', 'wand of sleep or death (bugs stop moving)'),
    R(r'^A lit field surrounds you|^The (?:room|area) is lit|^You (?:are|feel) .*(?:lit)', 'light', 'wand of light'),
    R(r'^You feel self-knowledgeable|attributes:|^The feeling subsides', 'enlightenment', 'wand of enlightenment'),
    R(r'suddenly appears?(?: next to you| close by)?|appears next to you|^You (?:hear|see) .* appear', 'create monster', 'wand of create monster'),
    R(r'^Your legs get new energy|^You speed up|^You (?:are|feel) (?:suddenly )?moving (?:much )?faster|is suddenly moving faster|seems to be moving faster', 'speed monster', 'wand of speed monster'),
    R(r'seems to be moving slower|moves? (?:much )?slower|^You slow down|^You (?:are|feel) (?:suddenly )?slow', 'slow monster', 'wand of slow monster'),
    R(r'^The wand hits|^The wand misses|^Boing!|^The statue shatters|^The (?:boulder|door) (?:shatters|crashes)|^You (?:break|crush)|^The (?:door|wall) .* (?:crash|shatter)', 'striking', 'wand of striking (or force bolt)'),
    R(r'turns into|changes? into|^You feel a little strange|^You turn into|polymorph', 'polymorph', 'wand of polymorph'),
    R(r'^You dig a hole through the floor|^You loosen a rock from the ceiling|^You dig (?:through|a pit)|^The (?:wall|rock|door) .* (?:dissolves|disappears)|^You fall through|shuddering vibrations', 'digging', 'wand of digging'),
    R(r'^You are (?:wrapped|enveloped)|^The .* (?:vanishes|disappears)!?$|^You teleport|^You (?:feel|are) disoriented|wrenching|materialize|^Where do you want to be teleported|^The .* is gone|^You feel a wrenching|^Your .* (?:vanishes|disappears)', 'teleportation', 'wand of teleportation (or teleport effect)'),
    R(r'^You (?:probe|are probed)|^Probing|^.* (?:is|are) probed|You probe beneath|inventory', 'probing', 'wand of probing'),
    R(r'^The .* (?:shudders|writhes)|^You (?:feel|see) .* undead|Undead turn', 'undead turning', 'wand of undead turning'),
    R(r'^(?:Gee|Suddenly) .* (?:can\'t|cannot) see yourself|^All of a sudden, you can see right through yourself|^Suddenly you cannot see|^The .* turns? (?:invisible)|^You can\'t see yourself', 'make invisible', 'wand of make invisible'),
    R(r'^The wall glows then fades|^You (?:feel|hear) .*(?:glows|cancel)|^The .* (?:is|are) (?:cancelled|covered)|^You are covered in a|^The wand of cancellation|^Your .* (?:glows|is covered)', 'cancellation', 'wand of cancellation or similar'),
    R(r'^The water freezes|^The (?:water|puddle) (?:freezes|boils)|cold ray|^The (?:ice|water) (?:thaws|melts)', 'cold or fire', 'wand of cold (water freezes)'),
    R(r'^The (?:door|lock)|^You hear a (?:click|loud) |^Klick|^Klunk|^The (?:door|chest|box) (?:unlocks|locks|opens)', 'opening/locking', 'wand of opening or locking'),
    R(r'^You (?:may|can) wish|^For what do you wish|^What do you want to (?:wish for|zap)\?', 'wishing', 'wand of wishing'),
    R(r'^You (?:hear|detect|see|sense)|^You feel (?:a|an) .*(?:presence)', 'detection', 'a detecting wand or secret-door wand'),
    R(r'^In what direction\?$', 'directional', 'directional wand, effect not shown'),
]

QUAFF_RULES = [
    R(r'^(?:That is a silly thing to drink|You don\'t have that object|Never mind)', 'cancelled', 'cancelled or no such item'),
    R(r'^You feel completely healed', 'healing', 'full healing'),
    R(r'^You feel much better', 'healing', 'extra healing'),
    R(r'^You feel better\.?$', 'healing', 'healing'),
    R(r'^You rise up, through the ceiling|^You feel more experienced|^You feel (?:a |much )?(?:higher|more powerful)', 'gain level', 'gain level'),
    R(r'^Magical energies course through your body|^Magical energies', 'gain energy', 'gain energy'),
    R(r'^You feel (?:strong|smart|wise|agile|tough|charismatic|healthy)!|Your innate|^(?:Wow|Whoa)!|^You feel .* (?:stronger|smarter|wiser|tougher|healthier)', 'gain ability / restore', 'gain ability or restore ability'),
    R(r'^You (?:detect|sense) the presence of objects|^You sense the presence of objects', 'detection', 'object detection'),
    R(r'^You sense the presence of monsters|^You (?:feel|sense) (?:a|the) (?:presence|surge)|^You detect', 'detection', 'monster detection'),
    R(r'^Huh, What\?  Where am I|^Huh, What\?$|^You feel somewhat dizzy|^You (?:are|feel) (?:confused|dizzy)', 'confusion', 'confusion'),
    R(r'^You start to float in the air|^You float|^You (?:rise|are no longer) .*float', 'levitation', 'levitation'),
    R(r'^You are suddenly moving much faster|^Your quickness|^You speed up|You are moving faster', 'speed', 'speed'),
    R(r'^Oh wow!  Everything (?:looks )?so cosmic|^Oh wow!|^You (?:are|feel) .*hallucin', 'hallucination', 'hallucination'),
    R(r'^This burns|^This burns (?:a little|!)', 'acid', 'acid'),
    R(r'^Yecch! This stuff tastes like poison|^Yecch|^(?:Ulch|Blech)|^You (?:are|feel) (?:sick|ill)', 'sickness', 'sickness'),
    R(r'^A cloud of darkness falls|^It suddenly (?:gets|is) dark|^(?:Everything|It) .* (?:dark|goes black)|You can\'t see', 'blindness', 'blindness'),
    R(r'^Gee!  All of a sudden|^Gee!|^(?:Gee|Suddenly) .*(?:can\'t see yourself|cannot see yourself)|^All of a sudden, you can see right through', 'invisibility', 'invisibility'),
    R(r'^You fall asleep|^You (?:are|feel) (?:suddenly )?(?:sleepy|tired)', 'sleeping', 'sleeping'),
    R(r'^You feel (?:a little strange|dizzy)|^You (?:feel|are) (?:suddenly )?(?:strange)|^Your .* (?:itch|tingle)|^You turn into', 'polymorph', 'polymorph'),
    R(r'^That was smooth|^Ooph!|^(?:This|It) (?:tastes?|tasted) .*(?:liquid fire|slime mold|juice|water|orange|see)|^This tastes like|^This (?:potion )?(?:tastes|is) (?:like|just|really)|^That was delicious', 'booze/juice/water', 'booze, fruit juice, see invisible or water'),
    R(r'^(?:You|Your) (?:feel|are) (?:a )?(?:better|healthy|fine)', 'healing', 'healing'),
    R(r'^Wow!  This makes you feel great|^You feel (?:much )?(?:stronger|hardy|renewed)', 'gain ability / restore', 'restore ability'),
    R(r'^You (?:are|have been) (?:enlightened|shown)|^You feel self-knowledgeable', 'enlightenment', 'enlightenment'),
    R(r'^You seem to have (?:vanished|disappeared)|^You have an uneasy feeling|^You (?:are|feel) very (?:itchy|thirsty)|^Your (?:eyes|vision)', 'other potion', 'other potion (eyes, see invisible, ...)'),
]

READ_RULES = [
    R(r'^(?:That is a silly thing to read|You don\'t have that object|Never mind)', 'cancelled', 'cancelled or no such item'),
    R(r'^This spellbook is difficult to comprehend|^You begin to memorize the runes|^You continue your efforts to memorize|^You (?:are|were) (?:already )?(?:studying|interrupted)|^You stop studying|^You (?:know|have) .*(?:spell|spellbook) .*well|^You feel a wrenching sensation|spell(?:book)? .* (?:too much|backfires)|^The spellbook crumbles', 'spellbook', 'spellbook (studying)'),
    R(r'^You feel disoriented for a moment|^Where do you want to be teleported|^You (?:feel|are) very disoriented|^You materialize', 'teleportation', 'teleportation'),
    R(r'^The scroll erupts in a tower of flame|^You (?:burn|scorch)|^The scroll catches fire', 'fire', 'fire'),
    R(r'^You hear maniacal laughter|^You hear sad wailing|^You have a (?:strange )?feeling for a moment|maniacal laughter in the distance|sad wailing', 'scare monster', 'scare monster'),
    R(r'^The ceiling rumbles|^You hear (?:a )?(?:rumble|thud)|boulders? (?:fall|drop)|^Wham!', 'earth', 'earth'),
    R(r'^Your .* (?:glows|glow) (?:blue|silver|black|a )|^Your .* (?:softly )?(?:glows|shimmers|vibrates)|^Your hands begin to glow (?:red|purple)|^Your .*(?:violently )?(?:glows|vibrates)', 'enchant / confuse', 'enchant weapon or armor, confuse monster'),
    R(r'^You feel like someone is helping you|^You feel as if you need some help|^You feel .* (?:an|a) .*(?:uncursed|cleansed)', 'remove curse', 'remove curse'),
    R(r'^What monster do you want to (?:genocide|stop)|^Wiped out all|^You (?:feel|hear) a .* (?:chill|swirl)|^Sent in some', 'genocide', 'genocide'),
    R(r'^A lit field surrounds you', 'light', 'light'),
    R(r'^Thinking of .*you forget|^Who was that|^You forget|^Your mind is (?:filled|clouded)|^Your head spins', 'amnesia', 'amnesia'),
    R(r'^This is an? (?:identify|charging|remove curse|enchant) scroll|^What would you like to identify|^You (?:have|can) identif|^You identify|^Identify what', 'identify', 'identify'),
    R(r'^A map coalesces|^You (?:feel|sense) .* (?:map|mapped)|^Your mind is filled with|^This (?:is|seems) .*map', 'magic mapping', 'magic mapping'),
    R(r'^Your nose twitches|^You (?:smell|sense) (?:food)|^You (?:feel|have) .*(?:hunger|food)|^Your .* (?:itches|twitches)', 'food detection', 'food detection'),
    R(r'^You (?:feel|are) (?:materially )?(?:poor|rich)|^You feel (?:materially|a (?:strange )?sense)|^You (?:detect|notice) .* gold|gold detection', 'gold detection', 'gold detection'),
    R(r'^(?:The scroll disappears|You are being punished)|^You (?:are|feel) (?:being )?punished|^Your .* (?:burns|weighs)', 'punishment', 'punishment'),
    R(r'suddenly appears?|^You (?:hear|see) .* appear|^(?:The )?.* (?:appears?) next to you', 'create monster', 'create monster'),
    R(r'^Your .* (?:crumbles|vibrates|turns? to dust)|^You (?:see|hear) .* (?:crumble)|armor .* crumbles', 'destroy armor', 'destroy armor'),
    R(r'^Where do you want to center the cloud|^You (?:smell|see) .* cloud', 'stinking cloud', 'stinking cloud'),
    R(r'^Your (?:armor|[a-z ]+) (?:is|are) (?:covered|surrounded) by a|^You (?:feel|are) (?:very )?(?:calm|harmonious)|^The .* (?:calms|becomes) (?:down|peaceful|tame)|^The .* (?:looks|gazes) .* (?:adoringly|friendly)', 'taming', 'taming'),
    R(r'^This scroll seems to be blank|^You (?:don\'t|do not) (?:see|know) .* (?:written|read)|^The scroll is blank|^You can\'t (?:read|see)', 'blank / cannot read', 'blank scroll or cannot read'),
    R(r'^As you read the scroll, it disappears\.?$|^As you read the scroll', 'scroll (effect not shown)', 'scroll, effect not shown'),
    R(r'^You (?:read|can read)\b|^"|^You (?:see|read) (?:a|the) ', 'other read', 'T-shirt, engraving or other text'),
]

# a ray, breath or spell message "The <thing> hits the X": thing -> (family, label) for missiles, zaps and spells
RAY_WORDS = [
    ('magic missile', ('magic missile', 'magic missile')), ('sleep ray', ('sleep', 'sleep ray')),
    ('death ray', ('death', 'death ray')), ('bolt of fire', ('fire', 'fire')), ('bolt of cold', ('cold', 'cold')),
    ('bolt of lightning', ('lightning', 'lightning')), ('fireball', ('fire', 'fire')), ('lightning', ('lightning', 'lightning')),
    ('blast of fire', ('fire', 'fire (breath)')), ('blast of frost', ('cold', 'cold (breath)')), ('poison gas', ('poison', 'poison gas')),
    ('spell', ('force bolt', 'force bolt')), ('wand', ('striking', 'striking')),
]

MISSILE_FAMILY = [
    (r'dagger|knife|stiletto|athame|scalpel|crysknife', 'dagger / knife'), (r'\bdart\b|darts', 'dart'),
    (r'arrow|\bya\b', 'arrow'), (r'bolt|quarrel', 'crossbow bolt'), (r'shuriken', 'shuriken'),
    (r'spear|javelin|trident', 'spear / javelin'), (r'boomerang|aklys|thonged club|Mjollnir', 'returning (boomerang, aklys)'),
    (r'\brock\b|stone|gem|gray stone|sling|bullet', 'rock / gem / stone'), (r'\baxe\b|hammer|mace|club|sword|katana|saber|flail|pick-axe', 'thrown melee weapon'),
    (r'potion|flask|vial', 'potion thrown'), (r'\bpie\b|egg|corpse|tin|meatball|tripe|food|ration|apple|cake|bone', 'food or corpse thrown'),
    (r'ball of|iron ball', 'iron ball'), (r'wand|scroll|ring|amulet', 'wand, scroll or ring thrown'), (r'cockatrice', 'cockatrice corpse'),
]


GENERIC = ('directional tool', 'directional', 'nothing happens', 'scroll (effect not shown)')
CLASS_HEADER = re.compile(r"^\('.'\)$|^(?:Weapons|Armor|Comestibles|Scrolls|Spellbooks|Potions|Rings|Wands|Tools|Gems/Stones|Gems|Amulets|Coins|Iron balls|Chains|Miscellaneous)$|^\(For instructions type a '\?'\)$|^Things that are here:?$|^Choose which spell to cast$")


def first_match(rules, lines):
    """The first message (in order) matching a specific rule; failing that the first matching generic rule."""
    for generic in (False, True):
        for ln in lines:
            for rx, fam, lab in rules:
                if (fam in GENERIC) == generic and rx.search(ln):
                    return rx, fam, lab, ln
    return None


def ray_label(text):
    for w, fl in RAY_WORDS:
        if text.startswith('The ' + w + ' ') or ('The ' + w) in text[:30]:
            return fl
    return None


def missile_family(obj):
    o = obj.lower()
    for rx, fam in MISSILE_FAMILY:
        if re.search(rx, o): return fam
    return 'other missile'


def parse_offer(prompt):
    """Letters a prompt offers: "[hks-uzU-WZ or ?*]" -> set of letters ('-' alone is bare hands, not a letter)."""
    m = OFFER.search(prompt)
    if not m: return set()
    s = m.group(1).replace(' ', '')
    out = set(); i = 0
    while i < len(s):
        if i + 2 < len(s) and s[i + 1] == '-' and s[i].isalpha() and s[i + 2].isalpha():
            a, b = s[i], s[i + 2]
            order = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
            ia, ib = order.index(a), order.index(b)
            out.update(order[ia:ib + 1]); i += 3
        else:
            if s[i].isalpha() or s[i] in '$#': out.add(s[i])
            i += 1
    return out


CLASS_HEAD = re.compile(r"^(?:Weapons|Armor|Comestibles|Scrolls|Spellbooks|Potions|Rings|Wands|Tools|Gems/Stones|Gems|Amulets|Coins|Iron balls|Chains|Boulders|Miscellaneous)\b")
SKIP_TITLES = re.compile(r'^(?:Pick up what|Take out what|Put in what|Do what with|Drop what type|Put in what type|Take out what type|Items here|Things that are here|Choose which spell|Currently known)')


class Inventory:
    """Per-game letter -> name, from inventory menus, the "?" list at an item prompt, and "x - name." messages."""
    def __init__(self):
        self.names = {}
        self.spells = {}        # name -> level
        self.spell_rows = []
        self.quiver = None
        self.wielded = None

    def set(self, letter, name):
        self.names[letter] = name
        low = name.lower()
        if '(in quiver)' in low or '(at the ready)' in low: self.quiver = letter
        elif self.quiver == letter: self.quiver = None
        if 'weapon in' in low or '(wielded' in low or low.endswith('(wielded)'): self.wielded = letter
        elif self.wielded == letter: self.wielded = None

    def menu(self, rec):
        title = rec.get('title', '')
        if 'Choose which spell' in title or 'Currently known' in title or re.search(r'\bLevel\b.*\bCategory\b', title):
            self.spell_rows = rec['items']
            self.spells = {}
            for l, txt in rec['items']:
                m = re.match(r'^(.*?)\s{2,}(\d+)\s', txt + ' ')
                if m: self.spells[m.group(1).strip().lower()] = int(m.group(2))
            return
        if SKIP_TITLES.search(title): return
        if title and not CLASS_HEAD.search(title) and not title.startswith('What would you like'): return
        for l, txt in rec['items']:
            if re.match(r'^(?:Auto-select|All types|Items known|Items not|Unknown|Uncursed|Blessed|Cursed)', txt): continue
            self.set(l, txt)

    def message(self, text):
        m = INV_LINE.match(text)
        if m and len(text) > 6 and not text.startswith(('You ', 'The ')):
            self.set(m.group(1), m.group(2))

    def name(self, letter):
        return self.names.get(letter)


def item_class(name):
    n = name.lower()
    for cls, rx in (('scroll', r'\bscrolls?\b'), ('spellbook', r'spellbook'), ('potion', r'\bpotions?\b'), ('wand', r'\bwands?\b'),
                    ('ring', r'\brings?\b'), ('amulet', r'amulet'), ('tool', r'unicorn horn|pick-axe|mattock|bag|sack|lamp|candle|whistle|horn|flute|drum|harp|bugle|bell|mirror|camera|stethoscope|towel|blindfold|key|lock pick|credit card|leash|saddle|tinning|marker|figurine|crystal ball|lantern|tin opener|grease|beartrap|land mine|chest|box|lyre')):
        if re.search(rx, n): return cls
    return None


def cands_for(inv, offered, want_cls=None):
    out = []
    for l in sorted(offered):
        nm = inv.name(l)
        if nm is None: continue
        if want_cls and item_class(nm) != want_cls: continue
        out.append((l, nm))
    return out


def label_from_name(nm):
    """Family and label for an item known by its inventory name."""
    n = re.sub(r'^(?:an?|the|\d+)\s+', '', nm.lower())
    n = re.sub(r'\((?:[^)]*)\)', '', n)
    n = re.sub(r'\b(?:blessed|uncursed|cursed|greased|rustproof|fireproof|corroded|rusty|burnt|rotted|very|thoroughly|poisoned|\+\d+|-\d+)\b', '', n)
    n = re.sub(r'\bnamed .*|\bcalled .*', '', n).strip()
    return n


def pw_levels(inv):
    return inv.spells


def resolve(kind, out_lines, offered, inv, a_ctx):
    """-> (family, label, sub, how).  out_lines: messages after the prompt; offered: letters the prompt offered."""
    sub = ''
    if kind in ('apply', 'zap', 'quaff', 'read'):
        rules = {'apply': APPLY_RULES, 'zap': ZAP_RULES, 'quaff': QUAFF_RULES, 'read': READ_RULES}[kind]
        mt = first_match(rules, out_lines)
        if kind == 'zap':
            for ln in out_lines:
                rl = ray_label(ln)
                if rl and not first_match(rules[:2], [ln]):
                    return rl[0], 'wand of ' + rl[1], '', 'msg'
        if kind == 'apply':
            if first_match([APPLY_RULES[3], APPLY_RULES[4], APPLY_RULES[5]], out_lines) and mt and mt[1] == 'digging tool':
                down = any(re.search(r'dig a pit|dig a hole|downward|hole through the floor|fall through|dig down', ln) for ln in out_lines)
                sub = 'down' if down else 'sideways'
        if mt is not None:
            rx, fam, lab, ln = mt
            if fam is None:
                rl = ray_label(ln)
                return (rl[0], 'wand of ' + rl[1], '', 'msg') if rl else ('ray', 'ray or breath', '', 'msg')
            if kind == 'apply' and fam == 'instrument':
                w = re.search(r'bugle|horn|flute|drum|harp|lyre', ' '.join(out_lines))
                lab = 'musical instrument (' + (w.group(0) if w else 'kind not shown') + ')'
            if kind == 'apply' and fam == 'bag/sack/chest':
                m2 = re.match(r'^Do what with (?:your |the )?(.+?)\?$', ln)
                if m2:
                    nm = m2.group(1).lower()
                    lab = 'bag of holding' if 'holding' in nm else 'oilskin sack' if 'oilskin' in nm else 'chest or box' if re.search(r'chest|box', nm) else 'sack or bag'
            if kind == 'apply' and fam == 'unicorn horn' and ln == 'You can see again.' and any('blindfold' in x for x in out_lines):
                return 'blindfold/towel', 'blindfold or towel (put on, take off)', '', 'msg'
            return fam, lab, sub, 'msg'
        # no message told: try the letter map, restricted to what the prompt offered
        want = {'zap': 'wand', 'read': None, 'quaff': 'potion', 'apply': 'tool'}[kind]
        cs = cands_for(inv, offered, want)
        if kind == 'read':
            cs = [c for c in cands_for(inv, offered) if item_class(c[1]) in ('scroll', 'spellbook')]
        if kind == 'zap' and len(cs) > 1:
            cs = [c for c in cs if not re.search(r'wand of (?:light|create monster|enlightenment|secret door detection|wishing|opening|locking|probing|nothing)', c[1].lower())] or cs
        if len(cs) == 1:
            nm = cs[0][1]
            return 'by inventory: ' + label_from_name(nm), label_from_name(nm), '', 'inv'
        if kind == 'zap': return 'zap, effect not shown', 'wand, effect not shown', '', 'none'
        if kind == 'apply': return 'unresolved apply', 'unresolved', '', 'none'
        return 'unresolved ' + kind, 'unresolved', '', 'none'
    if kind in ('throw', 'fire'):
        for ln in out_lines:
            m = cl.RX[6][1].search(ln)   # missile
            if m:
                o = m.group('o')
                rl = ray_label(ln)
                if rl: return rl[0], rl[1], '', 'msg'
                return missile_family(o), re.sub(r'^(?:the |an? )', '', o.lower()), '', 'msg'
            m = re.match(r'^You (?:shoot|throw) (\d+) (.+?)\.?$', ln)
            if m: return missile_family(m.group(2)), m.group(2).lower(), '', 'msg'
            m = re.match(r'^(?:The |An? )?(.+?) (?:hits|misses|bounces|whizzes by|sails|lands|vanishes|breaks|shatters)\b', ln)
            if m and not re.match(r'(?:You|It|The .* (?:bites|hits you))', ln) and re.search(r'dagger|dart|arrow|spear|rock|gem|stone|knife|axe|hammer|bolt|club|boomerang|potion|egg|pie|corpse|meatball|tripe|apple|ration|ball', ln):
                return missile_family(m.group(1)), m.group(1).lower(), '', 'msg'
            if re.search(r'catches the|eats an? ', ln): return 'food or corpse thrown', 'food thrown to a pet', '', 'msg'
            if re.match(r'^You (?:throw|shoot|fire)\b', ln): pass
        if kind == 'fire' and inv.quiver and inv.name(inv.quiver):
            fam = missile_family(inv.name(inv.quiver))
            return fam, label_from_name(inv.name(inv.quiver)), '', 'quiver'
        if kind == 'throw':
            cs = cands_for(inv, offered)
            if len(cs) == 1: return missile_family(cs[0][1]), label_from_name(cs[0][1]), '', 'inv'
        return 'unresolved missile', 'unresolved', '', 'none'
    if kind in ('wield', 'xswap'):
        for ln in out_lines:
            if re.search(r'^You are already (?:bare|empty)[- ]handed', ln): return 'cancelled', 'already bare handed', '', 'msg'
            m = re.match(r'^([a-zA-Z]) - (.+?)(?: \((?:weapon in [a-z ]+|wielded[a-z ]*|alternate weapon[^)]*|tethered[^)]*)\))+\.?$', ln)
            if m: return 'wield', label_from_name(m.group(2)), '', 'msg'
            m = re.match(r'^([a-zA-Z]) - (.+?)\.$', ln)
            if m and kind == 'wield': return 'wield', label_from_name(m.group(2)), '', 'msg'
            if re.search(r'^You (?:are|now) (?:bare|empty)[- ]handed|^You are bare handed', ln): return 'bare hands', 'bare hands', '', 'msg'
            if 'already wielding' in ln: return 'cancelled', 'already wielded', '', 'msg'
            if re.search(r'^You are already (?:bare|empty)[- ]handed', ln): return 'cancelled', 'already bare handed', '', 'msg'
            if re.search(r'^(?:Never mind|You don\'t have that object)', ln): return 'cancelled', 'cancelled', '', 'msg'
            m = re.match(r'^You (?:begin|start) two-weapon', ln)
            if m: return 'wield', 'two-weapon combat', '', 'msg'
            if re.search(r'two-weapon', ln): return 'wield', 'two-weapon combat', '', 'msg'
            m = re.match(r'^You now wield (.+?)\.$', ln)
            if m: return 'wield', label_from_name(m.group(1)), '', 'msg'
            if ln.startswith('You are empty handed') or ln.startswith('You are now empty'): return 'bare hands', 'bare hands', '', 'msg'
        if kind == 'xswap' and any(re.search(r'two-weapon', ln) for ln in out_lines): return 'wield', 'two-weapon combat', '', 'msg'
        return 'unresolved wield', 'unresolved', '', 'none'
    return 'other', kind, '', 'msg'


# ------------------------------------------------------------------------------------------------ extraction
def adj_info(P, live_letters):
    """(adjacent non-pet letters that belong to live episodes, letters within 7)."""
    if P is None: return 0, 0
    adj = n7 = 0
    for m in P['mon']:
        if ('u' in m[2] or 'r' in m[2]): continue
        if m[0] in live_letters or m[0] == 'I':
            n7 += 1
            if max(abs(m[3]), abs(m[4])) == 1: adj += 1
    return adj, n7


ATTACK_WAND = re.compile(r'wand of (?:striking|sleep|fire|cold|lightning|magic missile|death|slow monster|polymorph|cancellation|teleportation|digging)')
THROWABLE = re.compile(r'dagger|dart|javelin|shuriken|knife|spear|arrow|bolt')


def line_state(P, live):
    """(adjacent hostiles, in line, distance to the nearest in-line hostile, distance to the nearest hostile).
    Hostile = a letter of a live episode (or I) not drawn as a pet, within the sample radius.  In line = same row,
    column or diagonal as the hero with no other letter on the squares between (walls are not known)."""
    if P is None: return 0, False, None, None
    occ = {(m[3], m[4]) for m in P['mon']}
    adj = 0; inl = False; dline = dmin = None
    for m in P['mon']:
        if 'u' in m[2] or 'r' in m[2]: continue
        if not (m[0] in live or m[0] == 'I'): continue
        dx, dy = m[3], m[4]
        d = max(abs(dx), abs(dy))
        dmin = d if dmin is None else min(dmin, d)
        if d == 1: adj += 1
        if dx == 0 or dy == 0 or abs(dx) == abs(dy):
            sx = (dx > 0) - (dx < 0); sy = (dy > 0) - (dy < 0)
            if all((sx * k, sy * k) not in occ for k in range(1, d)):
                inl = True; dline = d if dline is None else min(dline, d)
    return adj, inl, dline, dmin


def ranged_option(inv):
    """The hero holds a ranged option as far as the letter map shows: a quiver, throwables, an attack wand, an attack spell."""
    if inv.quiver is not None: return True
    for nm in inv.names.values():
        n = nm.lower()
        if ATTACK_WAND.search(n) or THROWABLE.search(n): return True
    return any(sp in inv.spells for sp in ('force bolt', 'sleep', 'magic missile', 'fireball', 'cone of cold'))


def piece_rows(args):
    path, letters, meta = args
    recs = cl.load(path)
    eps, tot = cl.piece_episodes(recs, letters)
    msgs = [(i, r) for i, r in enumerate(recs) if r['k'] == 'm' and r.get('t') is not None]
    inv = Inventory()
    letters_l = {k.lower(): v for k, v in letters.items()}
    ep_by_start = sorted(eps, key=lambda e: e['start_t'])
    max_len = max([e['end_t'] - e['start_t'] for e in eps] + [0])
    starts = [e['start_t'] for e in ep_by_start]
    # hp series for outcomes
    hp_t = [r['t'] for _, r in msgs if r.get('hp') is not None]
    hp_v = [(r['hp'], r['mhp']) for _, r in msgs if r.get('hp') is not None]
    pw_t = [r['t'] for _, r in msgs if r.get('pw') is not None]
    pw_v = [r['pw'] for _, r in msgs if r.get('pw') is not None]
    # candidate action records in file order
    cand = []                 # (ri, t, clkind)
    for ri, r in enumerate(recs):
        if r['k'] == 'm' and r.get('t') is not None:
            k, g = cl.classify(r['x'])
            if k in PROMPT_KINDS or k in ('direction', 'shoot'):
                cand.append((ri, r['t'], k))
            elif EXTRA_PROMPT.match(r['x']):
                cand.append((ri, r['t'], 'x:' + EXTRA_PROMPT.match(r['x']).group(1)))
            elif EXT_CMD.match(r['x']):
                cand.append((ri, r['t'], 'e:' + EXT_CMD.match(r['x']).group(1)))
        elif r['k'] == 'W' and r.get('w') == 'cast' and r.get('t') is not None:
            cand.append((ri, r['t'], 'cast'))
    cand_by_t = collections.defaultdict(list)
    for c in cand: cand_by_t[c[1]].append(c)
    used = set()
    acts = []                 # (ri, t, verb, hp, mhp, xl, d)
    for a in tot['actions']:
        t, kind = a[0], a[1]
        want = CL_KINDS.get(kind, {'cast'}) if kind != 'cast' else {'cast'}
        ri = next((c[0] for c in cand_by_t.get(t, ()) if c[2] in want and c[0] not in used), None)
        if ri is None: ri = next((c[0] for c in cand_by_t.get(t, ()) if c[0] not in used), None)
        if ri is None: continue
        used.add(ri)
        ctx = a[2:6]
        if kind == 'cast':
            nxt_m = next((recs[j] for j in range(ri, min(ri + 4, len(recs))) if recs[j]['k'] == 'm' and recs[j].get('hp') is not None), None)
            if nxt_m: ctx = (nxt_m['hp'], nxt_m['mhp'], nxt_m['xl'], nxt_m['d'])
        acts.append((ri, t, kind) + tuple(ctx))
    # extra verbs: wear, drop, rub, dip, ready, extended commands; engrave_q (not Elbereth)
    for ri, t, ck in cand:
        if ck.startswith('x:') or ck.startswith('e:'):
            r = recs[ri]
            acts.append((ri, t, ck, r.get('hp'), r.get('mhp'), r.get('xl'), r.get('d')))
        elif ck == 'engrave_q':
            r = recs[ri]
            acts.append((ri, t, 'engrave', r.get('hp'), r.get('mhp'), r.get('xl'), r.get('d')))
    acts.sort(key=lambda a: (a[1], a[0]))
    # walk the records in order keeping the letter map and the last sample
    ai = 0
    rows = []
    last_P = None
    psamples = []
    prompt_ris = {c[0] for c in cand if not c[2].startswith('e:') and c[2] not in ('direction', 'shoot', 'cast')}
    for ri, r in enumerate(recs):
        while ai < len(acts) and acts[ai][0] == ri:
            a = acts[ai]; ai += 1
            _, t, verb, hp, mhp, xl, d = a
            if verb == 'elbereth':
                # the tool: the engrave prompt before the text prompt, else fingertip
                tool = 'fingertip'
                for rj in range(ri - 1, max(ri - 10, 0), -1):
                    rr = recs[rj]
                    if rr['k'] == 'm' and rr['t'] is not None and rr['t'] >= t - 1:
                        mt = re.search(r'You (?:write|engrave|burn|etch|scribble|add to the writing) .*? (?:with|in the dust with|into the floor with|in the floor with) (.+?)[.!]?$', rr['x'])
                        if mt: tool = mt.group(1).lower()
                        if re.search(r'^You (?:write|engrave|burn|etch|scribble)', rr['x']): break
                row_fam, row_lab, sub, how = 'elbereth', 'Elbereth (' + re.sub(r'^(?:an?|the|your) ', '', tool) + ')', '', 'msg'
                if tool != 'fingertip': row_fam = 'elbereth'
                if tool == 'your fingertip' or tool == 'fingertip': row_lab = 'Elbereth (fingertip)'
                out_lines = []
            else:
                # outcome messages: after the prompt, same or next turn, until the next prompt
                out_lines = []
                offered = parse_offer(r['x']) if r['k'] == 'm' else set()
                for rj in range(ri + 1, min(ri + 14, len(recs))):
                    rr = recs[rj]
                    if rr['k'] != 'm' or rr.get('t') is None:
                        continue
                    if rr['t'] - t > 1: break
                    if rj in prompt_ris: break
                    if CLASS_HEADER.match(rr['x']): continue
                    if cl.classify(rr['x'])[0] in ('hero_hit', 'hero_miss', 'hero_kill') and verb not in ('throw', 'fire', 'cast', 'zap'): break
                    out_lines.append(rr['x'])
                if verb in ('throw', 'fire', 'zap', 'cast', 'apply', 'read', 'quaff', 'wield', 'xswap'):
                    if verb == 'cast':
                        row_fam, row_lab, sub, how = resolve_cast(inv, out_lines, recs, ri, t)
                    else:
                        row_fam, row_lab, sub, how = resolve(verb, out_lines, offered, inv, None)
                        if verb in ('wield', 'xswap') and row_fam == 'wield':
                            old = inv.name(inv.wielded) if inv.wielded else None
                            sub = 'replaces ' + (label_from_name(old) if old else 'unknown (bare hands or not seen)')
                elif verb == 'pray':
                    row_fam, row_lab, sub, how = 'pray', 'prayer', '', 'msg'
                elif verb == 'kick':
                    row_fam, row_lab, sub, how = 'kick', 'kick', '', 'msg'
                elif verb == 'eat':
                    row_fam, row_lab, sub, how = 'eat', 'eat', '', 'msg'
                elif verb == 'engrave':
                    tool = None
                    for ln in out_lines:
                        mt = re.search(r'You (?:write|engrave|burn|etch|scribble|add to the writing) .*? (?:with|in the dust with|into the floor with|in the floor with) (.+?)[.!]?$', ln)
                        if mt: tool = re.sub(r'^(?:an?|the|your) ', '', mt.group(1).lower()); break
                    elb = any(re.search(r'elbereth\s*$', x, re.I) for x in out_lines)
                    if elb:
                        continue              # counted as the Elbereth action
                    row_fam, row_lab, sub, how = 'engrave', 'engrave other text (' + (tool or 'tool not shown') + ')', '', 'msg'
                elif verb.startswith('x:'):
                    row_fam, row_lab, sub, how = 'equipment: ' + verb[2:], verb[2:], '', 'msg'
                elif verb.startswith('e:'):
                    row_fam, row_lab, sub, how = 'extended command', '#' + verb[2:], '', 'msg'
                else:
                    row_fam, row_lab, sub, how = verb, verb, '', 'msg'
            vb = verb if not verb.startswith(('x:', 'e:')) else ('equip' if verb.startswith('x:') else 'ext')
            if verb.startswith('e:') and verb[2:] in ('pray', 'kick'): vb = verb[2:]
            rows.append(build_row(meta, a, vb, row_fam, row_lab, sub, how, out_lines, last_P, ep_by_start, starts, max_len,
                                  letters_l, hp_t, hp_v, tot, recs, ri))
        if r['k'] == 'P':
            last_P = r
            psamples.append((r, ranged_option(inv)))
        elif r['k'] == 'I':
            inv.menu(r)
        elif r['k'] == 'm' and r.get('t') is not None:
            inv.message(r['x'])
    rows = [x for x in rows if x is not None]
    lines = line_decisions(psamples, rows, eps, letters_l, msgs)
    return {'lines': lines, 'rows': rows, 'meta': meta, 'episodes': len(eps), 'turns': sum(ca_observed(recs).values()),
            'decisions': dec_counts(eps), 'lines': lines, 'died': tot['hero_died'] is not None}


RANGED_V = ('throw', 'fire', 'zap', 'cast')


def line_decisions(psamples, rows, eps, letters_l, msgs):
    """Counts of (state, ranged option, next action) over the samples inside an episode window with a hostile in
    view, and of what followed a wait or step while no hostile was in line.  State: adj (a hostile adjacent), inline
    (not adjacent, one in line), noline (none in line)."""
    ranged = sorted((r['t'], r['inl']) for r in rows if r['v'] in RANGED_V)
    rt = [x[0] for x in ranged]
    other_t = {r['t'] for r in rows if r['v'] not in RANGED_V}
    melee_t = {r['t'] for _, r in msgs if cl.classify(r['x'])[0] in ('hero_hit', 'hero_miss', 'hero_kill')}
    starts = sorted(eps, key=lambda e: e['start_t'])
    st = [e['start_t'] for e in starts]
    max_len = max([e['end_t'] - e['start_t'] for e in eps] + [0])
    out = collections.Counter()
    for i in range(len(psamples) - 1):
        (s1, opt), (s2, _) = psamples[i], psamples[i + 1]
        t, t2 = s1['t'], s2['t']
        if t2 - t > 2 or s1.get('d') != s2.get('d'): continue
        lo = bisect.bisect_left(st, t - max_len - 2); hi = bisect.bisect_right(st, t + 1)
        inside = [e for e in starts[lo:hi] if e['start_t'] - 1 <= t <= e['end_t']]
        if not inside: continue
        live = {letters_l.get(e['sp']) for e in inside}
        adj, inl, dl, dm = line_state(s1, live)
        if dm is None: continue
        state = 'adj' if adj else 'inline' if inl else 'noline'
        rng = range(t, max(t2, t + 1))
        if any(x in rng for x in rt) and any(ranged[j][0] in rng for j in range(bisect.bisect_left(rt, t), min(len(rt), bisect.bisect_left(rt, max(t2, t + 1))))):
            nxt = 'ranged'
        elif any(x in melee_t for x in range(t, t2 + 1)): nxt = 'melee'
        elif any(x in other_t for x in rng): nxt = 'other_action'
        elif s1['h'] != s2['h'] and cl.cheb(s1['h'], s2['h']) <= 2:
            nxt = 'step_line' if (state == 'noline' and line_state(s2, live)[1]) else 'step_other'
        else: nxt = 'wait_other'
        out[(state, int(opt), nxt, 0, 0)] += 1
        if state == 'noline' and nxt in ('wait_other', 'step_line', 'step_other'):
            j = bisect.bisect_right(rt, t)
            if j < len(rt) and rt[j] <= t + 3:
                out[(state, int(opt), nxt, 1, ranged[j][1] + 1)] += 1      # 1 = a ranged attack came within 3 turns, 2 = in line, 1 = not
            else:
                out[(state, int(opt), nxt, 2, 0)] += 1
    return [list(k) + [v] for k, v in out.items()]


def ca_observed(recs):
    import combat_analyze as ca
    return ca.observed_turns(recs)


def dec_counts(eps):
    c = collections.Counter()
    for e in eps:
        for t, hp, mhp, act in e['decisions']:
            c[act] += 1
    return dict(c)


SPELL_CUES = [
    (r'^You sense the presence of monsters|^You feel .* monsters', 'detect monsters'), (r'^A lit field surrounds you', 'light'),
    (r'^You feel better|^You feel much better', 'healing'), (r'^You speed up|^Your legs get new energy', 'haste self'),
    (r'^You (?:feel|are) (?:a )?(?:surrounded|protected)|^A (?:golden|shimmering) ', 'protection'), (r'suddenly appears', 'create monster'),
    (r'^You feel like someone is helping you', 'remove curse'), (r'^You can see again|^Your vision', 'cure blindness'),
    (r'^You feel (?:self-knowledgeable|enlightened)', 'enlightenment'), (r'^You (?:see|sense) .* (?:map|objects)|^A map coalesces', 'clairvoyance or magic mapping'),
    (r'^The .* (?:falls asleep|is hit by the sleep)|sleep ray', 'sleep'), (r'^You turn into|^You feel a little strange', 'polymorph'),
]


def resolve_cast(inv, out_lines, recs, ri, t):
    """Spell from the ray or effect message, else from the Pw it cost: 5 per spell level, matched to the spell menu."""
    before = None
    cost = None
    j0 = ri
    for j in range(ri, min(ri + 4, len(recs))):
        if recs[j]['k'] == 'm' and recs[j].get('pw') is not None:
            before = recs[j]['pw']; j0 = j; break
    if before is not None:
        for j in range(j0 + 1, min(j0 + 14, len(recs))):
            q = recs[j]
            if q['k'] != 'm' or q.get('t') is None or q.get('pw') is None: continue
            if q['t'] > t + 2: break
            if q['pw'] < before:
                cost = before - q['pw']; break
    for ln in out_lines:
        if re.search(r"^You (?:fail to cast|don't have enough energy|are too hungry|cannot cast|can't cast|do not know)|^Your knowledge of this spell is twisted|^You feel the amulet draining", ln):
            return 'cast failed or refused', 'spell failed, forgotten or not castable', '', 'msg'
    for ln in out_lines:
        rl = ray_label(ln)
        if rl:
            nm = {'striking': 'force bolt'}.get(rl[0], rl[1])
            return 'spell: ' + nm, nm, '', 'msg'
    for ln in out_lines:
        for rx, nm in SPELL_CUES:
            if re.search(rx, ln): return 'spell: ' + nm, nm, '', 'msg'
    if cost is not None and inv.spells:
        cs = [n for n, l in inv.spells.items() if l * 5 == cost]
        if len(cs) == 1: return 'spell: ' + cs[0], cs[0], '', 'pw'
        if len(cs) > 1:
            return 'spell: level %d, not told apart' % (cost // 5), 'level %d spell (%s)' % (cost // 5, ', '.join(sorted(cs))), '', 'pw'
        half = [n for n, l in inv.spells.items() if abs(l * 5 / 2.0 - cost) < 1.0]
        if len(half) == 1: return 'spell: ' + half[0], half[0] + ' (failed cast)', '', 'pw'
    if cost is not None:
        return 'cast, spell not identified', 'cost %d Pw, spell list not seen' % cost, '', 'none'
    return 'cast menu, no cast seen', 'menu opened, no spell cast seen', '', 'none'


def build_row(meta, a, vb, fam, lab, sub, how, out_lines, P, ep_by_start, starts, max_len, letters_l, hp_t, hp_v, tot, recs, ri):
    _, t, verb, hp, mhp, xl, d = a
    lo = bisect.bisect_left(starts, t - max_len - 2)
    hi = bisect.bisect_right(starts, t + 1)
    inside = [e for e in ep_by_start[lo:hi] if e['start_t'] - 1 <= t <= e['end_t']]
    if not inside:
        return None
    prim = max(inside, key=lambda e: e['start_t'])
    live = {letters_l.get(e['sp']) for e in inside}
    if P is not None and not (t - 1 <= P['t'] <= t): P = None
    adj, n7 = adj_info(P, live)
    _, inl, dline, dmin = line_state(P, live)
    # outcomes in the next 5 turns
    k = bisect.bisect_left(hp_t, t + 5)
    hp5 = hp_v[k][0] / hp_v[k][1] if k < len(hp_t) and hp_t[k] <= t + 9 and hp_v[k][1] else None
    hp0 = hp / mhp if hp is not None and mhp else None
    killed = prim['end'] == 'killed' and prim['end_t'] <= t + 5
    left = (not killed) and ((prim['end'] in ('gap', 'level') and prim['end_t'] <= t + 5) or
                             any(x[3] in ('step_away', 'stairs') and t < x[0] <= t + 5 for x in prim['decisions']))
    died = tot['hero_died'] is not None and t <= tot['hero_died'] <= t + 5
    return {'p': meta['id'], 'g': meta['group'], 'acct': meta['account'], 'role': meta.get('role'), 't': t, 'v': vb,
            'fam': fam, 'lab': lab, 'sub': sub, 'how': how, 'hp': hp, 'mhp': mhp, 'xl': xl, 'd': d,
            'neps': len(inside), 'adj': adj, 'n7': n7, 'inl': int(inl), 'dist': dline if inl else dmin, 'eps': prim['start_t'],
            'psp': prim['sp'], 'hasP': int(P is not None), 'ept': t - prim['start_t'], 'ncrowd': len({e['sp'] for e in inside}),
            'k5': int(killed), 'l5': int(left), 'x5': int(died),
            'dhp': round(hp5 - hp0, 3) if hp5 is not None and hp0 is not None else None,
            'msg': ' | '.join(out_lines[:2])[:110]}


def cohort(scandirs):
    import combat_analyze as ca
    pieces = []
    for p in ca.cohort_pieces():
        f = os.path.join(scandirs[0], p['id'] + '.jsonl')
        if os.path.exists(f): pieces.append(dict(p, path=f))
    if len(scandirs) > 1:
        import glob
        gj = os.path.join(os.path.dirname(os.path.abspath(scandirs[1])), 'games.jsonl')
        for f in sorted(glob.glob(os.path.join(scandirs[1], '*.jsonl'))):
            seed = os.path.basename(f).split('.')[0]
            pieces.append({'id': os.path.basename(f), 'group': 'ybc', 'role': 'Val', 'account': 'ybc-' + seed, 'path': f})
    return pieces


def cmd_extract(scandir, out, ybc=None):
    import multiprocessing as mp
    letters = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
    pieces = cohort([scandir] + ([ybc] if ybc else []))
    jobs = [(p['path'], letters, {k: p[k] for k in ('id', 'group', 'role', 'account')}) for p in pieces]
    with mp.Pool(int(os.environ.get('JOBS', '14'))) as pool:
        res = pool.map(piece_rows, jobs, chunksize=2)
    with open(out, 'w') as fh:
        for r in res:
            fh.write(json.dumps({'piece': r['meta'], 'episodes': r['episodes'], 'turns': r['turns'], 'decisions': r['decisions'], 'lines': r['lines'], 'died': r['died']}) + '\n')
            for row in r['rows']:
                fh.write(json.dumps(row, separators=(',', ':')) + '\n')
    print(len(res), 'pieces', sum(len(r['rows']) for r in res), 'rows')


def cmd_unresolved(rows_path, verb=None):
    c = collections.Counter()
    for l in open(rows_path):
        r = json.loads(l)
        if 'v' not in r: continue
        if verb and r['v'] != verb: continue
        if r['how'] == 'none' or r['fam'].startswith('unresolved') or r['fam'] in ('directional', 'directional tool', 'nothing happens', 'scroll (effect not shown)', 'zap, effect not shown'):
            c[(r['v'], r['fam'], r['msg'][:90])] += 1
    for k, n in c.most_common(80): print(n, k)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    if a[0] == 'scan':
        import combat_scan
        combat_scan.main(['--list'] + a[1:])
    elif a[0] == 'extract':
        cmd_extract(a[1], a[2], a[3] if len(a) > 3 else None)
    elif a[0] == 'unresolved':
        cmd_unresolved(a[1], a[2] if len(a) > 2 else None)
    elif a[0] in ('tabulate', 'report'):
        import combat_actions_tab as tab
        (tab.tabulate if a[0] == 'tabulate' else tab.report)(*a[1:])
