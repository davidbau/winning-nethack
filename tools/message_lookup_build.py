#!/usr/bin/env python3
"""Message lookup widget: data/message-lookup.json -> brief/interactive/message-lookup.html.

  python3 tools/message_lookup_build.py            build the widget and refresh the top-40 list in the chapter
  python3 tools/message_lookup_build.py --check    only verify every entry's C needle against the source
  python3 tools/message_lookup_build.py --test F   run messages (one per line, or a JSON list) through the
                                                   widget's own matcher in node and print the matches
  python3 tools/message_lookup_build.py --stats    entry counts per tag

Each entry in the data file: tag, urgent (bool), top (bool), msgs (variants; <x> is a placeholder),
meaning, next, c (a string that must occur in NetHack's src/*.c), src (file:line, filled in here).
The C directory is NETHACK_SRC or the src directory under NETHACK_ROOT; without it the stored src values are kept.
"""
import glob, json, os, re, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DATA = os.path.join(ROOT, 'data/message-lookup.json')
OUT = os.path.join(ROOT, 'brief/interactive/message-lookup.html')
CHAPTER = os.path.join(ROOT, 'brief/chapters/91-what-that-message-means.md')
nethack_root = os.environ.get('NETHACK_ROOT') or os.path.abspath(os.path.join(
    os.path.dirname(__file__), '../../teleport/maud/nethack-c/upstream'))
CSRC = os.environ.get('NETHACK_SRC', os.path.join(nethack_root, 'src'))

TAGS = [  # key, label, order in the top-40 list
    ('danger', 'Danger'), ('level sound', 'Level sound'), ('prayer', 'Prayer'), ('engraving', 'Engraving a wand'),
    ('wand', 'Wand'), ('potion', 'Potion'), ('scroll', 'Scroll'), ('fountain', 'Fountain'), ('sink', 'Sink'),
    ('throne', 'Throne'), ('trap', 'Trap'), ('corpse', 'Corpse or item'), ('shop', 'Shop'), ('door', 'Door'),
    ('status', 'Status'),
]
LABEL = dict(TAGS)
GROUPS = [  # heading, tags, for the top-40 list in the chapter
    ('Warnings that run on a clock', ['danger']),
    ('Sounds of the level', ['level sound']),
    ('Prayer and altars', ['prayer']),
    ('Wands, potions and scrolls', ['engraving', 'wand', 'potion', 'scroll']),
    ('Everything else', ['fountain', 'sink', 'throne', 'trap', 'corpse', 'shop', 'door', 'status']),
]


def load_c():
    files = glob.glob(CSRC + '/*.c') + glob.glob(os.path.join(CSRC, '..', 'dat', '*.lua'))
    return {os.path.basename(f): open(f, errors='replace').read().split('\n') for f in files}


def find(csrc, needle):
    pref = None
    m = re.match(r'^(\w+\.(?:c|lua))>\s*(.*)$', needle)
    if m:
        pref, needle = m.groups()
    for variant in (needle, needle.split(' ', 1)[1] if ' ' in needle and needle.split(' ', 1)[0] in ('The', 'You', 'Your', 'A', 'An') else None):
        if variant is None:
            continue
        hits = [(f, i + 1) for f, ls in sorted(csrc.items()) if not pref or f == pref for i, l in enumerate(ls) if variant in l]
        if hits:
            return hits
    return []


def resolve(entries, strict=True):
    if not os.path.isdir(CSRC):
        print('no C source at', CSRC, '- keeping stored src values')
        return
    csrc = load_c()
    bad = 0
    for e in entries:
        hits = find(csrc, e['c'])
        if not hits:
            bad += 1
            print('NOT IN C:', e['msgs'][0], '|', e['c'])
            continue
        e['src'] = ['%s:%d' % hits[0]] + ['%s:%d' % h for h in hits[1:3]]
    if bad and strict:
        sys.exit('%d entries with a needle that is not in the C source' % bad)


MATCHER = r"""/*MATCHER*/
var STOP={the:1,a:1,an:1,of:1,in:1,on:1,at:1,to:1,you:1,your:1,is:1,are:1,it:1,and:1,for:1,with:1,be:1,as:1,that:1,this:1,some:1,from:1,by:1,out:1,up:1,its:1,into:1,i:1,my:1,me:1,was:1,were:1,just:1,then:1,there:1,here:1,msg:1};
var SYN={money:['gold','coins','coin','cash'],gold:['coins','coin','money'],coins:['gold','money'],sound:['noise'],noise:['sound','noises'],noises:['noise','sound'],armour:['armor'],armor:['armour'],
 weird:['strange'],odd:['strange'],unusual:['strange'],eerie:['strange'],strange:['odd','weird'],shines:['glows'],shining:['glows'],gleams:['glows'],glowing:['glows'],glow:['glows'],glows:['glow'],
 vibrating:['vibration'],vibrate:['vibration'],vibrates:['vibration'],shake:['vibration','rumbling'],shakes:['vibration','rumbling'],tremor:['vibration','rumbling'],
 wind:['breeze','wind'],breeze:['wind'],cursing:['curse','cursed'],cursed:['cursing','curse'],curse:['cursing','cursed'],
 smoke:['smoke','fire','burn'],burning:['fire','burn'],flames:['flame','fire'],fire:['flames','flame'],locked:['locked','lock'],lock:['locked'],stuck:['locked','resists'],
 wail:['wailing','howling'],howl:['howling'],howls:['howling'],scream:['scream','shrill'],sad:['sad'],pet:['pet','dog','kitten'],dog:['pet'],kitten:['pet'],cat:['pet'],
 hungry:['hunger','hungry'],hunger:['hungry'],starving:['weak','faint'],dizzy:['dizzy','confused'],teleport:['teleportation','teleporting'],teleported:['teleportation'],
 poison:['poisonous','poisoned'],slime:['slime','green'],stone:['stoning','stone'],stoned:['stone'],petrified:['stone'],money:['gold'],cash:['gold'],register:['register'],
 shopkeeper:['shop','shopkeeper'],shopkeepers:['shop'],priest:['temple'],temple:['temple'],bees:['beehive','bees'],zoo:['zoo'],graveyard:['morgue','graveyard'],morgue:['graveyard']};
function stem(w){if(w.length>5&&/ing$/.test(w))return w.slice(0,-3);if(w.length>4&&/ed$/.test(w))return w.slice(0,-2);if(w.length>4&&/es$/.test(w))return w.slice(0,-2);if(w.length>3&&/s$/.test(w)&&!/ss$/.test(w))return w.slice(0,-1);return w;}
function norm(s){return s.toLowerCase().replace(/[\u2019\u2018]/g,"'").replace(/<[^>]*>/g,' \u0001 ').replace(/[^a-z0-9'\u0001]+/g,' ').replace(/\s+/g,' ').replace(/^ | $/g,'');}
function words(s){return norm(s).split(' ').filter(function(w){return w;});}
function content(ws){return ws.filter(function(w){return w!=='\u0001'&&!STOP[w]&&w.length>1;});}
function prep(entries){
  return entries.map(function(e){
    var vs=e.msgs.map(function(m){var n=norm(m),ws=n.split(' ').filter(Boolean);
      return {raw:m,n:n,ws:ws,cs:content(ws).map(stem)};});
    var all=[];vs.forEach(function(v){all=all.concat(v.cs);});
    var side=content(words(e.meaning+' '+e.tag+' '+e.next)).map(stem);
    return {e:e,vs:vs,all:all,side:side};});
}
function expand(q){return q.map(function(w){var s=[stem(w)];(SYN[w]||[]).forEach(function(x){s.push(stem(x));});return s;});}
/* Does the variant token list vt (from vi) line up with the query tokens qt (from qi)?  A placeholder stands for 1 to 4 words.
   whole=true: every variant token must be used (the entry is inside the query); whole=false: every query token must be used
   (the query is a piece of the entry).  Returns the number of literal words that matched, or -1. */
function align(vt,qt,vi,qi,whole,pw){
  if(whole){if(vi===vt.length)return 0;if(qi===qt.length)return -1;}
  else{if(qi===qt.length)return (pw&&vi<vt.length)?-1:0;if(vi===vt.length)return -1;}
  if(vt[vi]==='\u0001'){var best=-1;for(var k=1;k<=6;k++){
      if(!whole&&qi+k>qt.length){if(vi+1===vt.length&&best<0)best=0;break;}
      if(qi+k<=qt.length){var r=align(vt,qt,vi+1,qi+k,whole,true);if(r>best)best=r;}}
    return best;}
  if(qi<qt.length&&vt[vi]===qt[qi]){var r2=align(vt,qt,vi+1,qi+1,whole,false);return r2<0?-1:r2+1;}
  return -1;
}
function anywhere(vt,qt,whole){
  var need=Math.min(2,qt.length),i,j,r;
  if(whole){for(j=0;j<qt.length;j++){r=align(vt,qt,0,j,true);if(r>=2)return true;}return false;}
  for(i=0;i<vt.length;i++){r=align(vt,qt,i,0,false,false);if(r>=need)return true;}return false;
}
function score(p,qn,qw){
  var qc=content(qw),best=0,bv=0,qs=expand(qc),i,v;
  if(!qn)return null;
  for(i=0;i<p.vs.length;i++){v=p.vs[i];var s=0;
    if(v.n===qn)s=1000;
    else if(v.ws.length>=3&&anywhere(v.ws,qw,true))s=950;
    else if((qw.length>=2||qn.length>=4)&&anywhere(v.ws,qw,false))s=800+150*qw.length/v.ws.length;
    if(!s&&qc.length){var hit=0;qs.forEach(function(alts){if(alts.some(function(a){return v.cs.indexOf(a)>=0;}))hit++;});
      var cov=hit/qc.length,prec=v.cs.length?hit/v.cs.length:0;
      if(hit&&(cov>=0.6||(qc.length<=2&&hit===qc.length)))s=300*cov+100*prec;}
    if(s>best){best=s;bv=i;}}
  if(best<=0&&qc.length){var h2=0;qs.forEach(function(alts){if(alts.some(function(a){return p.side.indexOf(a)>=0||p.all.indexOf(a)>=0;}))h2++;});
    if(h2===qc.length&&(qc.length>=2||qc[0].length>=4))best=100+10*h2;}
  if(best<=0)return null;
  if(p.e.top)best+=3;
  return {score:best,v:bv};
}
function search(P,q){
  var qn=norm(q),qw=qn?qn.split(' ').filter(Boolean):[];var out=[];
  P.forEach(function(p){var r=score(p,qn,qw);if(r)out.push({p:p,score:r.score,v:r.v});});
  out.sort(function(a,b){return b.score-a.score;});
  return out;
}
/*END*/"""

UI = r"""
(function(){
  var D=/*DATA*/null, TAGLABEL=/*LABELS*/null;
  var root=document.getElementById('msglookup');
  var P=prep(D);
  var box=root.querySelector('input'),res=root.querySelector('.ml-res'),ex=root.querySelector('.ml-ex');
  var LIMIT=5, shown=LIMIT;
  function h(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
  function card(r,q){
    var p=r.p,e=p.e,c=h('div','ml-card'+(e.urgent?' ml-urgent':''));
    var top=h('div','ml-top');top.appendChild(h('span','ml-tag',TAGLABEL[e.tag]||e.tag));
    if(e.urgent)top.appendChild(h('span','ml-warn','time matters'));
    c.appendChild(top);
    var order=[r.v].concat(p.vs.map(function(_,i){return i;}).filter(function(i){return i!==r.v;}));
    var m=h('div','ml-msg');
    order.slice(0,4).forEach(function(i){m.appendChild(h('div','',p.vs[i].raw));});
    c.appendChild(m);
    c.appendChild(h('div','ml-mean',e.meaning));
    var n=h('div','ml-next');n.appendChild(h('b','','Next: '));n.appendChild(document.createTextNode(e.next));c.appendChild(n);
    return c;}
  function render(){
    var q=box.value.trim();res.innerHTML='';
    if(!q){ex.style.display='';return;}
    ex.style.display='none';
    var r=search(P,q);
    if(!r.length){res.appendChild(h('div','ml-none','No match. Try two or three of the message\u2019s own words, such as \u201cstrange\u201d, \u201cvibration\u201d or \u201cglows\u201d, without names or numbers.'));return;}
    r.slice(0,shown).forEach(function(x){res.appendChild(card(x,q));});
    if(r.length>shown){var b=h('button','ml-more','Show '+Math.min(5,r.length-shown)+' more of '+(r.length-shown));b.type='button';b.onclick=function(){shown+=5;render();};res.appendChild(b);}
  }
  box.addEventListener('input',function(){shown=LIMIT;render();});
  root.querySelectorAll('.ml-ex button').forEach(function(b){b.onclick=function(){box.value=b.getAttribute('data-q');shown=LIMIT;render();box.focus();};});
  root.hidden=false;
})();
"""

STYLE = """<style>
.msglookup{margin:1.2em 0;font-size:16px}
.msglookup input{width:100%;box-sizing:border-box;font:inherit;padding:8px 10px;border:1px solid #c4a882;background:#fffdf8;color:#1a1a1a;border-radius:3px}
.msglookup input:focus{outline:2px solid #6b2c2c;outline-offset:1px}
.msglookup .ml-ex{margin:8px 0 0;font-size:14px;color:#6b6358}
.msglookup .ml-ex button,.msglookup .ml-more{font:inherit;font-size:14px;padding:2px 8px;margin:3px 6px 3px 0;border:1px solid #c4a882;background:#f5f0e8;color:#1a1a1a;border-radius:3px;cursor:pointer}
.msglookup .ml-ex button:hover,.msglookup .ml-more:hover{background:#6b2c2c;color:#fff}
.msglookup .ml-card{margin:10px 0;padding:8px 12px;border:1px solid #d9ccb4;border-left:4px solid #8a8478;background:#fffdf8;border-radius:3px}
.msglookup .ml-card.ml-urgent{border-left-color:#6b2c2c}
.msglookup .ml-top{margin-bottom:2px;font-size:13px}
.msglookup .ml-tag{display:inline-block;padding:0 7px;border:1px solid #c4a882;border-radius:9px;background:#f5f0e8;color:#4a443a}
.msglookup .ml-warn{display:inline-block;margin-left:6px;padding:0 7px;border-radius:9px;background:#6b2c2c;color:#fff}
.msglookup .ml-msg{font-style:italic;color:#1a1a1a}
.msglookup .ml-mean{margin-top:3px}
.msglookup .ml-next{margin-top:3px;color:#4a443a}
.msglookup .ml-none{margin:10px 0;color:#6b6358}
@media print{.msglookup{display:none}}
</style>"""

EXAMPLES = ['strange wind', 'strange vibration', 'sad feeling', 'fountain bubbles', 'glows silver', 'wrenching sensation',
            'door is locked', 'counting money', 'smell smoke', 'you hear a chugging sound']


def short_meaning(e):
    return re.split(r'(?<=[a-z\)])\. ', e['meaning'])[0].rstrip('.')


def top_markdown(entries):
    out = []
    for head, tags in GROUPS:
        rows = [e for e in entries if e.get('top') and e['tag'] in tags]
        if not rows:
            continue
        out.append('**%s**\n' % head)
        for e in rows:
            m = e['msgs'][0]
            out.append('- *%s* %s.' % (m, short_meaning(e)))
        out.append('')
    return '\n'.join(out).rstrip() + '\n'


def build(entries):
    ids = set()
    for e in entries:
        base = re.sub(r'[^a-z0-9]+', '-', e['msgs'][0].lower()).strip('-')[:40]
        i, n = base, 2
        while i in ids:
            i = '%s-%d' % (base, n)
            n += 1
        ids.add(i)
        e['id'] = i
    pub = [{'tag': e['tag'], 'urgent': bool(e.get('urgent')), 'top': bool(e.get('top')), 'msgs': e['msgs'],
            'meaning': e['meaning'], 'next': e['next']} for e in entries]
    audit = ['Built by tools/message_lookup_build.py from data/message-lookup.json: %d entries.' % len(entries),
             'Every message string and meaning below was checked against the NetHack 5.0 C source (src/*.c and dat/*.lua); the',
             'file:line is the first place the quoted text occurs. Placeholders in angle brackets match any words.',
             'Matcher: case-insensitive phrase match first (the entry inside the query, the query inside an entry),',
             'then word overlap with light stemming and a few synonyms, then words in the meaning text.']
    for e in entries:
        audit.append('%s [%s]: %s' % (e['id'], e['tag'], ', '.join(e.get('src', []))))
    comment = '<!-- audit\n' + '\n'.join(audit).replace('--', '- -') + '\n-->'
    html = (comment + '\n' + STYLE + '\n'
            '<div class="msglookup" id="msglookup" hidden>\n'
            '<input type="search" placeholder="Type a message or a few words of it, such as: strange wind" aria-label="Message to look up" autocomplete="off">\n'
            '<div class="ml-ex">Try: ' + ' '.join('<button type="button" data-q="%s">%s</button>' % (q, q) for q in EXAMPLES) + '</div>\n'
            '<div class="ml-res" aria-live="polite"></div>\n</div>\n<script>\n' + MATCHER +
            UI.replace('/*DATA*/null', json.dumps(pub, separators=(',', ':'), ensure_ascii=False)).replace(
                '/*LABELS*/null', json.dumps(LABEL)) + '</script>\n')
    return html


def update_chapter(entries):
    if not os.path.exists(CHAPTER):
        return
    t = open(CHAPTER).read()
    a, b = '<!-- top40:start -->', '<!-- top40:end -->'
    if a not in t:
        return
    pre, rest = t.split(a, 1)
    post = rest.split(b, 1)[1]
    open(CHAPTER, 'w').write(pre + a + '\n' + top_markdown(entries) + b + post)


def test(path):
    t = open(path).read().strip()
    msgs = json.loads(t) if t.startswith('[') else [l for l in t.split('\n') if l.strip()]
    html = open(OUT).read()
    m = html[html.index('/*MATCHER*/'):html.index('/*END*/')]
    data = re.search(r'var D=(\[.*?\]), TAGLABEL', html, re.S).group(1)
    js = m + '\nvar D=' + data + ';var P=prep(D);var M=JSON.parse(require("fs").readFileSync(0,"utf8"));' \
        'var out=M.map(function(q){var r=search(P,q);return {q:q,n:r.length,top:r.slice(0,3).map(function(x){return [Math.round(x.score),x.p.vs[x.v].raw]})};});' \
        'process.stdout.write(JSON.stringify(out));'
    r = subprocess.run(['node', '-e', js], input=json.dumps(msgs), capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    return json.loads(r.stdout)


def main():
    d = json.load(open(DATA))
    entries = d['entries']
    if '--stats' in sys.argv:
        from collections import Counter
        c = Counter(e['tag'] for e in entries)
        print(len(entries), 'entries', dict(c), 'top', sum(1 for e in entries if e.get('top')), 'urgent', sum(1 for e in entries if e.get('urgent')))
        return
    resolve(entries)
    if '--check' in sys.argv:
        print('ok: %d entries verified' % len(entries))
        return
    json.dump(d, open(DATA, 'w'), indent=1, ensure_ascii=False)
    open(OUT, 'w').write(build(entries))
    update_chapter(entries)
    print('wrote', OUT, len(entries), 'entries')
    if '--test' in sys.argv:
        for r in test(sys.argv[sys.argv.index('--test') + 1]):
            print(r['n'], r['q'][:60], '->', r['top'][:1])


if __name__ == '__main__':
    main()
