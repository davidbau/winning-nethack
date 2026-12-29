"""Short identification clues shown under each item in the "Read prices" widget.

Keyed by 'class:name' with the names used in data/price-id-data.json (NetHack 5.0 objects.h).  Wand clues are the
engraving messages from src/engrave.c doengrave(); the rest are the plain effects of reading, quaffing or wearing.
Spellbooks get a computed clue (level and school) in tools/price_id_build.py.
"""
H = {}
def add(cls, d):
    for k, v in d.items():
        H[cls + ':' + k] = v

add('scroll', {
    'enchant armor': 'Read: a worn piece of armor glows silver.',
    'destroy armor': 'Read: a piece of your armor crumbles to dust.',
    'confuse monster': 'Read: your hands begin to glow red.',
    'scare monster': 'Monsters flee if you stand on it. It can turn to dust when picked up. Read: you hear maniacal laughter, in the distance or close by, and monsters you can see flee.',
    'remove curse': 'Read: you feel like someone is helping you.',
    'enchant weapon': 'Read: your wielded weapon glows blue.',
    'create monster': 'Read: a monster appears next to you.',
    'taming': 'Read: monsters next to you become pets.',
    'genocide': 'Read: asks which kind of monster to wipe out.',
    'light': 'Read: the area around you lights up.',
    'teleportation': 'Read: you jump to a random spot on the level.',
    'gold detection': 'Read: gold on the level is shown.',
    'food detection': 'Read: food on the level is shown.',
    'identify': 'Read: asks what to identify. The most common scroll.',
    'magic mapping': 'Read: the map of the level appears.',
    'amnesia': 'Read: you forget part of the map and some identifications.',
    'fire': 'Read: it bursts into flame.',
    'earth': 'Read: boulders fall around you.',
    'punishment': 'Read: a ball and chain are fastened to you.',
    'charging': 'Read: asks what to charge.',
    'stinking cloud': 'Read: asks where to put the cloud.',
    'blank paper': 'Unlabeled. Always looks the same.',
})
add('potion', {
    'gain ability': 'Quaff: one attribute rises.',
    'restore ability': 'Quaff: lowered attributes come back.',
    'confusion': 'Quaff: you feel somewhat dizzy.',
    'blindness': 'Quaff: everything goes dark.',
    'paralysis': 'Quaff: you cannot move for a while.',
    'speed': 'Quaff: you speed up for a while.',
    'levitation': 'Quaff: you float up. A cursed one bumps your head.',
    'hallucination': 'Quaff: you see strange colors and monsters look wrong.',
    'invisibility': 'Quaff: you cannot see yourself any more.',
    'see invisible': 'Quaff: tastes like fruit juice.',
    'healing': 'Dip: washes the poison off a weapon. Quaff: you feel better. Cures blindness.',
    'extra healing': 'Dip: washes the poison off a weapon. Quaff: you feel much better.',
    'gain level': 'Quaff: you feel more experienced. Cursed: you rise through the ceiling.',
    'enlightenment': 'Quaff: shows your attributes.',
    'monster detection': 'Quaff: monsters on the level are shown.',
    'object detection': 'Quaff: objects on the level are shown.',
    'gain energy': 'Quaff: your magic energy rises.',
    'sleeping': 'Quaff: you fall asleep.',
    'full healing': 'Dip: washes the poison off a weapon. Quaff: you feel completely healed.',
    'polymorph': 'Dip: changes the item into another of its kind. Quaff: you change shape.',
    'booze': 'Quaff: tastes like liquid fire and confuses you.',
    'sickness': 'Dip: poisons a weapon or ammunition. Quaff: tastes like poison.',
    'fruit juice': 'Quaff: tastes like fruit juice.',
    'acid': 'Dip: corrodes copper and iron items. Quaff: "This burns!" It also cures stoning.',
    'oil': 'Dip: a weapon loses one level of rust or corrosion; a cursed one makes your fingers slippery. Apply to light it. Throw it lit as a fire bomb, or use it to refill a lamp.',
    'water': 'Dip: holy water makes an item one step more blessed, unholy water one step more cursed. Uncursed water wets it: scrolls and spellbooks go blank, potions dilute, iron may rust. Quaffing uncursed water does nothing.',
})
add('wand', {
    'opening': 'Zap: unlocks doors and boxes, and frees you if you are held or stuck.',
    'locking': 'Zap: locks doors and boxes.',
    'probing': 'Zap: shows what a monster carries (zap yourself to see your inventory).',
    'undead turning': 'Zap: undead flee or take damage, and corpses come back to life.',
    'nothing': 'Zap: nothing happens.',
    'light': 'Engrave: the room lights up and the wand is identified.',
    'secret door detection': 'Engrave: hidden doors are revealed.',
    'enlightenment': 'Engrave: you are enlightened and the wand is identified.',
    'create monster': 'Engrave: a monster appears and the wand is identified.',
    'wishing': 'Engrave: asks for a wish.',
    'striking': 'Engrave: "The wand unsuccessfully fights your attempt to write."',
    'make invisible': 'Engrave over writing: "The engraving vanishes!"',
    'slow monster': 'Engrave: "The bugs on the floor slow down!"',
    'speed monster': 'Engrave: "The bugs on the floor speed up!"',
    'polymorph': 'Engrave over writing: the engraving changes.',
    'cancellation': 'Engrave over writing: "The engraving vanishes!"',
    'teleportation': 'Engrave over writing: "The engraving vanishes!"',
    'digging': 'Engrave: "Gravel flies up from the floor." It engraves, and the wand is identified.',
    'magic missile': 'Engrave: "The floor is riddled by bullet holes!"',
    'fire': 'Engrave: "Flames fly from the wand." It burns, and the wand is identified.',
    'cold': 'Engrave: "A few ice cubes drop from the wand."',
    'sleep': 'Engrave: "The bugs on the floor stop moving!" (death does the same).',
    'death': 'Engrave: "The bugs on the floor stop moving!" (sleep does the same).',
    'lightning': 'Engrave: "Lightning arcs from the wand." It blinds you and burns, and the wand is identified.',
})
add('ring', {
    'adornment': 'Put on: Charisma changes by its enchantment.',
    'gain strength': 'Put on: Strength changes by its enchantment.',
    'gain constitution': 'Put on: Constitution changes by its enchantment.',
    'protection': 'Put on: armor class changes by its enchantment.',
    'levitation': 'Put on: you float up. A cursed one will not come off.',
    'invisibility': 'Put on: you cannot see yourself (unless you see invisible).',
    'see invisible': 'Put on: if you are invisible, you see yourself.',
    'conflict': 'Put on: nearby monsters and pets attack each other. Drains Power.',
    'hunger': 'Hunger rises quickly.',
    'aggravate monster': 'Wakes monsters.',
    'teleportation': 'You teleport at random.',
    'polymorph': 'You change shape at random.',
    'warning': 'Put on: numbers appear for unseen monsters.',
    'regeneration': 'Hit points come back each turn, and hunger rises.',
})
add('amulet', {
    'amulet of ESP': 'Blind, you sense monsters.',
    'amulet of life saving': 'Shows only when you die.',
    'amulet of strangulation': 'Put on: "It constricts your throat!" Remove it within six turns.',
    'amulet of restful sleep': 'You fall asleep at random.',
    'amulet of change': 'Put on: you change sex and the amulet crumbles.',
    'amulet of reflection': 'Shows only when a ray bounces off you.',
    'amulet of magical breathing': 'Shows only when you enter water.',
    'amulet of guarding': 'Put on: armor class improves by 2.',
    'amulet of flying': 'Put on: you can fly.',
})
add('armor', {
    'cornuthaum': 'Helps a Wizard see further; others lose Charisma.',
    'dunce cap': 'It sticks to your head and sets Intelligence and Wisdom to 6.',
    'helm of brilliance': 'Worn: Intelligence and Wisdom change by its enchantment.',
    'helm of opposite alignment': 'Worn: "Your mind oscillates briefly." It flips your alignment, and the curse keeps it on.',
    'helm of telepathy': 'Blind, you sense monsters.',
    'cloak of protection': 'Worn: armor class improves by 3 plus enchantment, more than any other cloak.',
    'cloak of invisibility': 'Worn: you cannot see yourself (unless you see invisible).',
    'cloak of magic resistance': 'Armor class improves by 1.',
    'cloak of displacement': 'Monsters sometimes attack where they think you are.',
    'gauntlets of fumbling': 'Worn: you trip now and then.',
    'gauntlets of power': 'Worn: Strength becomes 25.',
    'gauntlets of dexterity': 'Worn: Dexterity changes by its enchantment.',
    'speed boots': 'Worn: "You feel yourself speed up."',
    'water walking boots': 'You can walk on water.',
    'jumping boots': 'Worn: the #jump command works.',
    'elven boots': 'Worn: "You walk very quietly."',
    'kicking boots': 'Kicks hit hard.',
    'fumble boots': 'Worn: you trip now and then.',
    'levitation boots': 'Worn: you float up, and a cursed pair will not come off.',
    'shield of reflection': 'Rays bounce off you.',
})
add('tool', {
    'sack': 'A plain container.',
    'oilskin sack': 'A container that keeps its contents dry.',
    'bag of holding': 'Its contents weigh far less than they should.',
    'bag of tricks': 'Apply it: a monster comes out. Looting it: it bites you.',
    'oil lamp': 'Apply to light it. It burns out.',
    'magic lamp': 'Apply to light it. It never burns out. Rubbing it may free a djinni.',
    'crystal ball': 'Apply it to gaze (risky unless you are clever).',
    'tin whistle': 'Apply it: a high whistling sound.',
    'magic whistle': 'Apply it: a strange whistling sound, and your pets come to you.',
    'wooden flute': 'Apply it: gentle music.',
    'magic flute': 'Apply it: music that puts nearby monsters to sleep.',
    'tooled horn': 'Apply it: a frightful blast that wakes and scares monsters.',
    'frost horn': 'Apply it: a ray of cold.',
    'fire horn': 'Apply it: a ray of fire.',
    'horn of plenty': 'Apply it: food falls out.',
    'wooden harp': 'Apply it: a lovely tune.',
    'magic harp': 'Apply it: tames nearby monsters.',
    'leather drum': 'Apply it: a loud noise that scares monsters.',
    'drum of earthquake': 'Apply it: the ground shakes.',
})
add('gem', {
    'luckstone': 'Carrying it keeps your luck from fading.',
    'loadstone': 'Very heavy, and being cursed it cannot be dropped. Kick it: "Thump!" and it does not move.',
    'touchstone': 'Rub gems on it to tell real ones from glass.',
    'flint': 'Light, and good sling ammunition.',
})
SCHOOLS = {}  # filled by the build from the C constants

# Chance an item is generated cursed, where it is high (src/mkobj.c mksobj): 90% for the types the code curses unless a
# 1-in-10 roll spares them (rings, amulets, armor), always for the loadstone, 43% for the six rings with plusses (a simulation
# of the blessorcurse(3), enchantment and negative-ring rules), 25% for blessorcurse(2) on magic lamps and crystal balls.
CURSED = {}
for k in ('ring:teleportation', 'ring:polymorph', 'ring:aggravate monster', 'ring:hunger', 'amulet:amulet of strangulation',
          'amulet:amulet of change', 'amulet:amulet of restful sleep', 'armor:fumble boots', 'armor:levitation boots',
          'armor:helm of opposite alignment', 'armor:gauntlets of fumbling'):
    CURSED[k] = '(90% cursed)'
for k in ('adornment', 'gain strength', 'gain constitution', 'increase accuracy', 'increase damage', 'protection'):
    CURSED['ring:' + k] = '(43% cursed)'
CURSED['gem:loadstone'] = '(always cursed)'
CURSED['tool:magic lamp'] = '(25% cursed)'
CURSED['tool:crystal ball'] = '(25% cursed)'

# What a ring does when dropped into a sink (src/do.c dosinkring); the clue most rings give.
SINK = {
    'searching': 'The ring comes back out: "You thought the ring got lost in the sink, but there it is!"',
    'slow digestion': 'The ring comes back out: "The ring is regurgitated!"',
    'levitation': 'The sink quivers upward for a moment.',
    'poison resistance': 'You smell rotten fruit.',
    'aggravate monster': 'Several flies buzz angrily around the sink.',
    'shock resistance': 'Static electricity surrounds the sink.',
    'conflict': 'You hear loud noises coming from the drain.',
    'sustain ability': 'The water flow seems fixed.',
    'gain strength': 'The water flow seems stronger now (weaker if the ring is negative).',
    'gain constitution': 'The water flow seems greater now (less if negative).',
    'increase accuracy': 'The water flow hits the drain (misses if negative).',
    'increase damage': "The water's force seems greater now (smaller if negative).",
    'hunger': 'Objects lying in the sink vanish.',
    'teleportation': 'The sink momentarily vanishes.',
    'polymorph': 'The sink transforms into something else.',
    'adornment': 'The faucets flash brightly for a moment.',
    'regeneration': 'The sink looks as good as new.',
    'invisibility': "You don't see anything happen to the sink.",
    'free action': 'The ring slides right down the drain.',
    'see invisible': 'You see some air in the sink.',
    'stealth': 'The sink seems to blend into the floor for a moment.',
    'fire resistance': 'The hot water faucet flashes brightly for a moment.',
    'cold resistance': 'The cold water faucet flashes brightly for a moment.',
    'protection from shape changers': 'The sink looks nothing like a fountain.',
    'protection': 'The sink glows silver for a moment (black if negative).',
    'warning': 'The sink glows white for a moment.',
    'teleport control': 'The sink looks like it is being beamed aboard somewhere.',
    'polymorph control': 'The sink momentarily looks like a regularly erupting geyser.',
}

# Smell or breath of a potion that breaks next to you (src/potion.c potionbreathe)
VAPOR = {
    'hallucination': 'You have a momentary vision.',
    'confusion': 'You feel somewhat dizzy.',
    'booze': 'You feel somewhat dizzy.',
    'invisibility': "For an instant you couldn't see yourself!",
    'paralysis': 'You stiffen momentarily, or something seems to be holding you.',
    'sleeping': 'You yawn, or feel rather tired.',
    'speed': 'Your knees seem more flexible now.',
    'blindness': 'It suddenly gets dark.',
    'gain ability': 'A cursed one: "Ulch! That potion smells terrible!"',
    'restore ability': 'A cursed one: "Ulch! That potion smells terrible!"',
}
# What reading a scroll does while you are confused (src/read.c)
CONFUSED = {
    'enchant armor': 'your armor is covered by a shimmering golden shield and cannot rust.',
    'destroy armor': 'your armor glows purple and loses any rustproofing.',
    'enchant weapon': 'your weapon is covered by a shimmering golden shield and cannot rust.',
    'confuse monster': 'your hands glow purple and you grow more confused.',
    'remove curse': 'you feel in touch with the Universal Oneness; items change between cursed and uncursed at random.',
    'create monster': 'acid blobs appear.',
    'earth': 'rocks fall instead of boulders.',
    'light': 'a yellow light appears and explodes, blinding you (a black light if cursed).',
    'charging': 'you feel charged up: your magic energy is restored.',
    'fire': 'a little water around you vaporizes, or you burn your hands.',
    'genocide': 'you create monsters instead of wiping them out.',
    'gold detection': 'traps are shown instead of gold.',
    'identify': 'it identifies only itself.',
    'magic mapping': '"Unfortunately, you can\'t grasp the details": the map is scrambled.',
    'scare monster': 'you hear sad wailing instead, and monsters you can see wake up and lose their fear.',
    'taming': 'the effect reaches five squares around you.',
    'teleportation': 'you are teleported to another level.',
    'punishment': 'you feel guilty, and no ball and chain appear.',
}
