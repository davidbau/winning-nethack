import json,sys
F=json.load(open(sys.argv[1]))
print('game role kind kill arrive fight_t pre_win_goal nem_in_stay xl hp/mhp ac minhp low_turns counts')
for k,d in sorted(F.items(), key=lambda kv:(kv[1]['role']!='Sam',kv[1]['role'],kv[1]['kind'])):
    if d.get('pre_window_goal',0)>=30 or d.get('nem_msgs_in_stay',0)>=2 or (d['role']=='Sam' and d.get('end')):
        s=d.get('state_arrive') or {}
        c={a:b for a,b in (d.get('counts') or {}).items() if b}
        print(k.split('|')[0][:10],d['role'],d['kind'][:4],d.get('kill'),d.get('arrive_t'),d.get('fight_t'),d.get('pre_window_goal'),d.get('nem_msgs_in_stay'),s.get('xl'),f"{s.get('hp')}/{s.get('mhp')}",s.get('ac'),d.get('min_hp'),d.get('low_hp_turns'),c, 'span',d.get('quest_turn_span'),'nq',d['n_quest_records'])
