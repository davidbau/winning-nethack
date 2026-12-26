import json,sys,collections,statistics as S
F=json.load(open(sys.argv[1]))
def usable(d): return bool(d.get('arrive_t')) and d.get('nem_msgs_in_stay',0)>=1 and d.get('n_stay_records',0)>=30 and (d.get('kill') or d.get('died_by_nemesis'))
tab=collections.defaultdict(lambda:collections.Counter())
fights=[]
for k,d in F.items():
    c=tab[d['role']]; kk=d['kind'][:3]
    c[kk+'_games']+=1
    if d.get('kill'): c[kk+'_dumpkill']+=1
    if d.get('died_by_nemesis'): c[kk+'_died']+=1
    if usable(d): c[kk+'_fight']+=1; fights.append((k,d))
print('ROLE   asc: games dumpkill fight | near: games dumpkill died fight')
for r,c in sorted(tab.items()): print(r,c['asc_games'],c['asc_dumpkill'],c['asc_fight'],'|',c['nea_games'],c['nea_dumpkill'],c['nea_died'],c['nea_fight'])
tot=collections.Counter()
for r,c in tab.items(): tot.update(c)
print('TOTAL',dict(tot))
def med(x): x=[v for v in x if v is not None]; return (S.median(x),len(x)) if x else (None,0)
print('\nFIGHTS: key role kind outcome arrive_xl hp/mhp ac fight_t min_hp low_turns escorts_killed')
for k,d in sorted(fights,key=lambda kd:(kd[1]['role']!='Sam',kd[1]['role'],kd[1]['kind'])):
    s=d['state_arrive']; out='killed' if d.get('kill') else 'HERO DIED'
    print(k.split('|')[0][:10],d['role'],d['kind'][:3],out,s['xl'],f"{s['hp']}/{s['mhp']}",s['ac'],d['fight_t'],d.get('min_hp'),d.get('low_hp_turns'),d['counts']['kill_escort'])
for kind in ('asc','nea'):
    sel=[d for k,d in fights if d['kind'][:3]==kind]
    print('\n',kind,len(sel),'fights; arrival XL',med([d['state_arrive']['xl'] for d in sel]),'mhp',med([d['state_arrive']['mhp'] for d in sel]),'AC',med([d['state_arrive']['ac'] for d in sel]),'fight turns',med([d['fight_t'] for d in sel]),'min hp frac',med([round(d.get('min_frac',0),2) for d in sel]))
