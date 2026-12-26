#!/usr/bin/env python3
"""Coverage scan: count many message/prompt signatures in raw ttyrec text, per piece, per Dlvl band.
usage: coverage_scan.py OUT.jsonl file.ttyrec ...   (one json line per file). Same T/Dlvl tracking as cmds_scan.py.
Signatures with a capture group count 'key:<capture>' subkeys (food types, room types, shop types, sounds)."""
import re, sys, json, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from v2_cmds_scan import read, band
SIG = collections.OrderedDict([
 # verb prompts (what the hero chooses to do)
 ('p_eat', rb'What do you want to eat\?'), ('p_drink', rb'What do you want to drink\?'), ('p_read', rb'What do you want to read\?'),
 ('p_zap', rb'What do you want to zap\?'), ('p_wield', rb'What do you want to wield\?'), ('p_wear', rb'What do you want to wear\?'),
 ('p_puton', rb'What do you want to put on\?'), ('p_takeoff', rb'What do you want to take off\?'), ('p_remove', rb'What do you want to remove\?'),
 ('p_throw', rb'What do you want to throw\?'), ('p_dip', rb'What do you want to dip\?'), ('p_engrave', rb'What do you want to (?:write|engrave|burn) (?:with|into)'),
 ('p_marker_write', rb'What do you want to write on\?'), ('p_cast', rb'Choose which spell to cast'), ('p_enhance', rb'Pick a skill to advance'),
 ('p_drop_multi', rb'Drop what type of items\?'), ('p_drop', rb'What do you want to drop\?'), ('p_charge', rb'What do you want to charge\?'),
 ('p_name', rb'What do you want to (?:name|call)'), ('p_offer', rb'sacrifice it\?'), ('p_sit', rb'(?:You sit|sit on|sit down)'),
 ('p_unlock', rb'Unlock it with|Lock it with|picking the lock|You succeed in (?:unlocking|picking)'),
 ('p_force', rb'There is [a-z ]+ here; force its lock'),
 ('p_untrap', rb'You (?:find|disarm|are unable to disarm)[^|]{0,30}trap'),
 # places and features
 ('oracle', rb'Wilt thou settle for a minor consultation|major consultation'),
 ('throne', rb'You sit (?:down )?on the throne'),
 ('trapdoor', rb'(?:trap door (?:in the ceiling|opens)|gaping hole under you|You fall through)'),
 ('dig_down', rb'You dig a (?:pit in the floor|hole through)'),
 ('dig_wall', rb'You succeed in cutting away some rock|You dig through'),
 ('room', rb'You enter an? [a-z ]{4,30}!'),
 ('zoo', rb'Welcome to [^!|]{3,40}treasure zoo'),
 ('beehive', rb'look at all the honey in the beehive'),
 ('shop', rb"Welcome to [^!|]{2,45}? [a-z ]{4,25}!"),
 ('temple_enter', rb'(?:you enter a (?:sacred|holy) place|forbidding feeling|sudden sense of peace|hopeful feeling)'),
 ('hear', rb'You hear (?:the )?[a-z ]{4,32}'),
 ('statue', rb'You see here an? [a-z ]*statue of'),
 ('boulder', rb'With great effort you move the boulder|You try to move the boulder'),
 ('sink_kick', rb'Klunk!'),
 # items and tools
 ('rub_lamp', rb'djinni emerges|You see a puff of smoke'),
 ('crystal', rb'Do you want to look into the crystal ball|You peer into the crystal ball'),
 ('camera_flash', rb'The flash of light|blinded by the flash'),
 ('stethoscope', rb'Status of [^|]{3,40}\('),
 ('tin_open', rb'You succeed in opening the tin'),
 ('whistle', rb'strange whistling sound|You produce a high whistling sound'),
 ('horn_unicorn_fix', rb'You feel (?:much )?(?:less|better)[^|]{0,20}|Your (?:vision|head|mind|nose) (?:clears|feels|returns)'),
 ('scare_dust', rb'scroll of scare monster|The scroll turns to dust as you pick it up'),
 ('remove_curse', rb'You feel like someone is helping you|You feel as if you need some help'),
 ('genocide_prompt', rb'What (?:monster|class of monsters) do you wish to genocide'),
 ('taming', rb'(?:is|are) (?:now )?tame\b|You feel charismatic'),
 ('polyself', rb'You turn into an? |You return to [a-z]+ form'),
 ('level_tele', rb'You feel very disoriented|You materialize|Beam me up|To what level do you want to teleport'),
 ('wish_prompt', rb'For what do you wish\?'),
 ('cockatrice', rb'cockatrice corpse'),
 ('lizard', rb'lizard corpse'),
 ('blessed_water', rb'water glows light blue|You feel a feeling of hopefulness'),
 ('hunger_hungry', rb'You are beginning to feel hungry'), ('hunger_weak', rb'You are beginning to feel weak'), ('hunger_faint', rb'You faint from lack of food'),
 ('satiated', rb'You are having a hard time getting all of it down|You are (?:getting )?(?:too )?full'),
 ('eat_done', rb'You finish eating (?:the |an? |your )[a-z ]{3,30}?[.!]'),
 ('eat_cannibal', rb'You cannibal'),
 ('eat_bad', rb'Blecch!  Rotten food|Ecch - that must have been poisonous|Yak - dog food|Yuk|This [a-z ]+ is (?:awful|rotten|disgusting)'),
 # pets
 ('pet_kill', rb'Your [a-z ]{3,30}? (?:kills|destroys) '),
 ('pet_fight', rb'Your [a-z ]{3,30}? (?:bites|hits|butts|kicks|claws|stings) the '),
 ('pet_eat', rb'Your [a-z ]{3,30}? (?:devours|eats|swallows)'),
 ('pet_hungry', rb'confused from hunger|You feel worried about'),
 ('pet_swap', rb'You swap places with'),
 ('pet_grow', rb'Your [a-z ]{3,30}? (?:grows up into|turns into)'),
 ('pet_lost', rb'You have a sad feeling for a moment'),
 ('pet_steal', rb'Your [a-z ]{3,30}? (?:picks up|steals)'),
 ('pet_stop', rb'You stop\.  Your [a-z ]{3,30}? is in the way'),
 ('ride', rb'You mount |You are now riding'),
 ('turn_undead', rb'You chant an arcane formula|Calling upon'),
 ('wished_item', rb'(?:You (?:have|get) a wish|Thou may wish for an object)'),
 ('trap_fall', rb'A trap door|You fall into a pit|There is a [a-z ]+ here\. {1,3}You step'),
 ('vault_guard', rb'Hello stranger, who are you|Most likely all your gold was stolen'),
 ('gold_pile', rb'You see here \d+ gold pieces'),
 ('sokoban_rule_break', rb'You (?:hear a (?:loud )?rumbling|violate)|Perhaps that\'s why you cannot move past it'),
])
SIGRX = {k: re.compile(v) for k, v in SIG.items()}
TD = re.compile(rb' T:(\d+)|Dlvl:(\d+)')
import bisect
CAPRX = {'room': re.compile(rb'You enter an? ([a-z ]{4,30})!'), 'shop': re.compile(rb"Welcome to [^!|]{2,45}? ([a-z ]{4,25})!"),
         'hear': re.compile(rb'You hear (?:the )?([a-z ]{4,32})'), 'eat_done': re.compile(rb'You finish eating (?:the |an? |your )([a-z ]{3,30}?)[.!]')}
def scan(path):
    t = read(path)
    Tpos = []; Tval = []; Dpos = []; Dval = []; T = None; firstT = None; turns_at = []  # turns_at: (pos, delta turns)
    D = None; turns = collections.defaultdict(int)
    for m in TD.finditer(t):
        if m.group(1):
            n = int(m.group(1))
            if T is None or (T <= n <= T + 3000):
                if T is not None and n > T: turns[band(D)] += n - T
                T = n
                if firstT is None: firstT = n
                Tpos.append(m.start()); Tval.append(n)
        else:
            n = int(m.group(2))
            if 1 <= n <= 60: D = n; Dpos.append(m.start()); Dval.append(n)
    cnt = collections.defaultdict(lambda: collections.defaultdict(int)); first = {}
    for k, rx in SIGRX.items():
        for m in rx.finditer(t):
            i = bisect.bisect_right(Dpos, m.start()) - 1; d = Dval[i] if i >= 0 else None; b = band(d)
            cnt[k][b] += 1
            if k not in first:
                j = bisect.bisect_right(Tpos, m.start()) - 1
                if j >= 0: first[k] = [Tval[j], d]
            if k in CAPRX:
                mm = CAPRX[k].search(m.group(0))
                if mm: cnt[k + ':' + re.sub(rb'\s+', b' ', mm.group(1)).decode('latin1').strip().lower()][b] += 1
    return {'file': path.split('/')[-1].replace('.jsonl', ''), 'firstT': firstT, 'lastT': T, 'cnt': cnt, 'turns': turns, 'first': first}
if __name__ == '__main__':
    with open(sys.argv[1], 'a') as o:
        for p in sys.argv[2:]:
            try: o.write(json.dumps(scan(p)) + '\n'); o.flush()
            except Exception as e: sys.stderr.write('ERR %s %r\n' % (p, e))
