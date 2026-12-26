#!/usr/bin/env python3
"""Which of the 129 catalogued tricks does the current brief mention? Keyword check against visible prose of brief/chapters/*.md."""
import re, glob, json, os, sys
KW = {
 'pet_keep_starting_pet': r'starting pet|keep(?:s|ing)? the pet|pet (?:is )?kept', 'pet_curse_test': r'reluctantly', 'pet_magic_whistle': r'magic whistle',
 'pet_feed_tripe': r'tripe|feed(?:s|ing)? the pet|feeds? (?:a |the )?pet', 'pet_shoplift': r'pet (?:theft|steal)|pets? (?:steal|stole)', 'pet_new_tame': r'taming|tame (?:a|new)',
 'pet_polymorph_upgrade': r'polymorph(?:ed|ing)? (?:the |your )?pet', 'pet_altar_revival': r'revive (?:a |the )?(?:dead )?pet', 'pet_riding': r'\bride\b|riding|steed',
 'mines_early_entry': r'Gnomish Mines|the Mines', 'minetown_visit': r'Minetown', 'mines_end_luckstone': r'luckstone', 'sokoban_climb': r'Sokoban', 'sokoban_prize_choice': r'bag of holding.{0,40}amulet of reflection|prize',
 'sokoban_rules_clean': r'Sokoban rules|break(?:ing)? (?:a )?rule', 'oracle_consult': r'Oracle', 'quest_early_entry': r'Quest', 'fort_ludios': r'Ludios',
 'medusa_reflection': r'reflection.{0,60}(?:gaze|Medusa)|Medusa.{0,80}reflection', 'medusa_blindfold': r'blindfold', 'medusa_water_crossing': r'levitat.{0,60}Medusa|Medusa.{0,80}levitat|crossing',
 'perseus_statue': r'Perseus', 'castle_wand_of_wishing': r'wand of wishing', 'castle_tune': r'tune|Mastermind', 'demon_prince_bribe': r'bribe', 'vlad_tower_candelabrum': r'Candelabrum', 'amulet_pickup_wish': r'Amulet.{0,60}wish|wish.{0,60}Amulet',
 'invocation_ritual': r'invocation', 'ascension_run_planes': r'Elemental Planes|Astral', 'shop_price_identify': r'price[- ]identif|price id|quote', 'shop_sell_for_gold_big': r'sell', 'shop_buy_big': r'bought|buy',
 'shop_credit_bank': r'credit', 'shop_gem_sale_id': r'gem', 'shop_steal_dig_out': r'dig(?:s|ging)? out|rob(?:s|bing)? a shop', 'shopkeeper_kill': r'kill(?:s|ed|ing)? (?:a |the )?shopkeeper', 'shop_pick_axe_entry': r'pick-axe.{0,40}shop|shop.{0,40}pick-axe',
 'vault_gold_guard_out': r'vault', 'vault_dig_in': r'dig.{0,40}vault|vault.{0,40}dig', 'ad_aerarium_vault_teleporter': r'ad aerarium|vault teleporter|closet', 'priest_donate_protection': r'protection', 'protection_donation_early_stacking': r'protection.{0,60}(?:each|every|again)',
 'pray_emergency': r'pray', 'pray_gehennom_failure': r'pray.{0,60}Gehennom|Gehennom.{0,60}pray', 'prayer_timeout_knowledge': r'prayer timeout', 'sacrifice_for_artifact': r'artifact gift|gift', 'sacrifice_first_gift_time': r'first (?:sacrifice )?gift',
 'altar_buc_test': r'BUC|altar.{0,40}(?:cursed|blessed)', 'holy_water_making': r'holy water', 'holy_water_dip_bless': r'dip.{0,40}holy water|holy water.{0,40}dip', 'altar_conversion': r'convert', 'crowning': r'crown', 'excalibur_dip': r'Excalibur',
 'fountain_quaff_wish': r'quaff.{0,40}fountain|water demon', 'throne_sit': r'throne', 'vlad_throne_wish': r'Vlad.{0,60}throne|throne.{0,60}Vlad', 'magic_lamp_wish': r'magic lamp|djinni', 'wish_choices': r'wish', 'wish_magic_marker': r'wish.{0,60}marker|marker.{0,60}wish',
 'wish_artifact': r'wish.{0,60}artifact', 'wish_charging_recharge_wand': r'charging', 'engrave_test_wands': r'engrave-test|engrave test|engraving a wand', 'sink_ring_test': r'sink', 'sink_potion_dip': r'sink', 'sink_kick': r'kick.{0,30}sink|sink.{0,30}kick',
 'gray_stone_tests': r'gray stone', 'call_and_name_items': r'#name|name(?:s|d)? (?:the )?(?:item|object)', 'level_annotate': r'annotate', 'autopickup_options': r'autopickup', 'genocide_liches': r'lich', 'genocide_sea_monsters': r'sea monsters|class ;',
 'genocide_mind_flayers': r'mind flayer', 'genocide_disenchanters': r'disenchanter', 'genocide_other_choices': r'genocid', 'genocide_first_time': r'first genocide', 'genocide_blessed_vs_cursed_reverse': r'reverse genocide|cursed scroll of genocide',
 'wraith_farming': r'wraith', 'scroll_scare_monster': r'scare monster', 'elbereth_engrave': r'Elbereth', 'cockatrice_weapon': r'cockatrice', 'stoning_cure_lizard': r'lizard', 'amulet_life_saving': r'life saving',
 'gather_reflection': r'reflection', 'gather_magic_resistance': r'magic resistance', 'gather_core_resistances': r'resistan', 'gather_speed': r'speed boots|very fast', 'gather_free_action': r'free action', 'gather_telepathy': r'telepath',
 'ring_of_conflict': r'conflict', 'bag_of_holding_use': r'bag of holding', 'magic_marker_writing': r'marker', 'unicorn_horn_blessed': r'unicorn horn', 'unicorn_gem_luck': r'unicorn.{0,60}gem|gem.{0,60}unicorn', 'luckstone_carry_and_bless': r'blessed luckstone|luckstone.{0,40}bless',
 'luck_calendar': r'full moon|Friday', 'scroll_charging_use': r'charging', 'wand_wresting': r'wrest', 'wand_of_digging_descend': r'dig(?:s|ging)? down|wand of digging', 'trapdoor_hole_descend': r'trap ?door', 'level_teleport_trick': r'level teleport',
 'teleport_control_use': r'teleport control', 'polypile_items': r'polypil', 'self_polymorph': r'polymorph(?:ing)? (?:yourself|oneself)|change[sd]? form', 'pudding_farming': r'pudding', 'two_weapon_combat': r'two-weapon', 'skill_enhancement_choices': r'#enhance|enhance', 'spellcasting_attack': r'force bolt|finger of death|attack spell',
 'armor_proofing': r'grease|rustproof|fireproof', 'armor_ac_stacking': r'AC -|armor class', 'dragon_scale_mail': r'dragon scale', 'weapon_artifact_use': r'Excalibur|Mjollnir|Magicbane|Grayswandir', 'name_sting_orcrist': r'Sting|Orcrist', 'read_discworld_novel': r'Discworld',
 'enter_big_room': r'Big ?room', 'conduct_atheist': r'atheist', 'conduct_weaponless_pacifist': r'pacifist|weaponless', 'conduct_vegetarian': r'vegetarian|vegan', 'conduct_illiterate_wishless_genocideless': r'illiterate|wishless|genocideless', 'bones_levels': r'bones',
 'turn_undead': r'#turn|turn undead', 'potion_of_speed_and_gain_ability': r'gain ability', 'healing_potion_hoarding': r'full healing', 'alchemy_potion_chain': r'alchemy', 'stinking_cloud_use': r'stinking cloud', 'magic_mapping_use': r'magic mapping',
 'enchant_armor_weapon_cap': r'enchant armor|\+4', 'remove_curse_stock': r'remove curse', 'use_of_boulder_fort': r'boulder fort|scroll of earth', 'use_travel_and_shortcuts': r'travel',
}
chap = {}
for p in sorted(glob.glob('brief/chapters/*.md')):
    t = open(p).read(); t = re.sub(r'<!--.*?-->', '', t, flags=re.S); chap[os.path.basename(p)[:2]] = t
tricks = json.load(open('data/tricks.json'))
out = []
for x in tricks:
    rx = re.compile(KW.get(x['id'], r'$^'), re.I)
    hits = {c: len(rx.findall(t)) for c, t in chap.items()}; hits = {c: n for c, n in hits.items() if n}
    out.append({'id': x['id'], 'name': x['name'], 'group': x['group'], 'imp': x.get('importance_guess'), 'hits': hits, 'total': sum(hits.values())})
json.dump(out, open('data/coverage-brief.json', 'w'), indent=1)
miss = [o for o in out if o['total'] == 0]; thin = [o for o in out if 0 < o['total'] <= 2]
print('not mentioned:', len(miss)); [print('  ', o['id'], '|', o['name'], '| imp', o['imp']) for o in sorted(miss, key=lambda o: -(o['imp'] or 0))]
print('mentioned once or twice:', len(thin)); [print('  ', o['id'], '|', o['name'], '| imp', o['imp'], o['hits']) for o in sorted(thin, key=lambda o: -(o['imp'] or 0))]
