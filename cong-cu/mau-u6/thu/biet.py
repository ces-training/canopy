import json,re,glob,collections,pickle
def doc(p):
    s=open(p,encoding='utf8').read();i=s.index('{',s.index('='));return json.JSONDecoder().raw_decode(s[i:])[0]
R='/tmp/claude-0/s/250010202848/scratchpad/lssd/'
EN=collections.Counter();TE={};ZH=[];TZ={}
def di(x,n,k=None):
    if isinstance(x,dict):
        if isinstance(x.get('en'),str) and 'img' in x and len(x['en'].split())<=4: TE.setdefault(x['en'].lower(),n)
        if isinstance(x.get('zh'),str) and 'img' in x and len(x['zh'])<=5: TZ.setdefault(x['zh'].strip('。！？'),n)
        for a,b in x.items(): di(b,n,a)
    elif isinstance(x,list): [di(v,n,k) for v in x]
    elif isinstance(x,str) and not x.startswith('tai-nguyen'):
        if k in('en','t','q','a'): EN.update(set(re.findall(r"[a-z']+",x.lower())))
        if re.search('[\u4e00-\u9fff]',x): ZH.append((n,x))
for f in glob.glob(R+'little-seed/*data.js')+glob.glob(R+'seedling/seedling-data.js'):
    try: d=doc(f)
    except Exception as e: print('bỏ',f,e);continue
    if isinstance(d,dict) and 'days' in d: print('đọc',f.split('/')[-1],len(d['days']));[di(v,-1) for v in (d['days'].values() if isinstance(d['days'],dict) else d['days'])]
C=doc('/home/claude/ces-training/canopy/canopy-data.js')
for n in range(1,121): 
    if n==49: moc=(EN.copy(),dict(TE),list(ZH),dict(TZ))
    di(C['days'][str(n)]['steps'],n)
pickle.dump((moc,C),open('lt/biet.pkl','wb'));print(len(moc[1]),len(moc[3]),sum(moc[0].values()))
