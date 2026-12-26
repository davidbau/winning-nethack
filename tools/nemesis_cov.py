import json,collections,sys
F=json.load(open(sys.argv[1]))
rows=collections.defaultdict(lambda:collections.Counter())
for k,d in F.items():
    key=(d['role'],d['kind']); c=rows[key]; c['games']+=1
    ended = d.get('end') is not None
    if d.get('kill'): c['dump_kill']+=1
    if d.get('died_by_nemesis'): c['died_by']+=1
    if d.get('averted'): c['averted']+=1
    if ended: c['fight_end']+=1
    if ended and d.get('pre100',0)>=100: c['pre100']+=1
    if ended and d.get('pre_window_goal',0)>=100: c['win100']+=1
    if d.get('kill') and d.get('kill_msg_t') is not None: c['kill_msg_seen']+=1
    if d.get('kill') and d.get('nem_first') is not None and d.get('nem_first')<=d['kill'] and d.get('pre_window_goal',0)>=30: c['seen_fight30']+=1
    if d.get('kill') and d.get('nem_msgs_in_stay',0)>=3 and d.get('pre_window_goal',0)>=100: c['usable']+=1
print('role kind games dumpkill diedby averted fightend pre100 win100 killmsg seen30 usable')
for (r,k),c in sorted(rows.items()):
    print(r,k,*[c[x] for x in ('games','dump_kill','died_by','averted','fight_end','pre100','win100','kill_msg_seen','seen_fight30','usable')])
