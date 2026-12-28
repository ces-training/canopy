# -*- coding: utf-8 -*-
"""Đếm từ và tần suất: truyện web hiện nay so với 42 quyển reader, big book. 0 đồng.
   KHUNG=<thư mục a.json b.json c.json (canopy-a/b/c.json, nhánh canopy-khung-1412)> python3 dem_tu.py
Một lượt gặp = một hoạt động (bước của ngày web) có từ đó; lặp trong cùng hoạt động chỉ tính một."""
import json,re,os,collections,logging
import jieba;jieba.setLogLevel(logging.ERROR)
from dulieu import tat
H=os.path.dirname(os.path.abspath(__file__));K=os.environ['KHUNG']
T=tat()
s=open(H+'/../../canopy-data.js',encoding='utf8').read();s=s[s.index('window.SD=')+10:].strip();D=json.JSONDecoder().raw_decode(s)[0]['days'];D={int(k):v for k,v in D.items()}
IR={'children':'child','feet':'foot','teeth':'tooth','mice':'mouse','men':'man','women':'woman','got':'have','has':'have','goes':'go','does':'do','people':'person','shelves':'shelf','leaves':'leaf','sheep':'sheep'}
def goc(w):
    w=w.lower().replace('’',"'").strip("'")
    if w in IR: return IR[w]
    if w in('yours','hers','ours','theirs','sweets','his','its'): return w
    if w.endswith("'s"): w=w[:-2]
    for a,b in(('ies','y'),('sses','ss'),('shes','sh'),('ches','ch'),('xes','x'),('oes','o')):
        if w.endswith(a) and len(w)>4: return w[:-len(a)]+b
    if w.endswith('s') and not w.endswith(('ss','us','is')) and len(w)>3: return w[:-1]
    return w
def ing(w): return {w}|({w[:-3],w[:-3]+'e',w[:-4]} if w.endswith('ing') and len(w)>5 else set())
def tach(t): return [goc(x) for x in re.findall(r"[A-Za-zÀ-ỹ']+|\d+(?:st|nd|rd|th)?",t.replace('’',"'"))]
class En:
    def __init__(s,t): s.w=tach(t);s.s=set(s.w);s.g=set().union(*[ing(x) for x in s.s]) if s.s else set()
    def co(s,q):
        if '/' in q: return any(s.co(x) for x in q.split('/'))
        q=tach(q)
        if not q: return False
        if len(q)==1: return q[0] in s.g
        n=len(q);return any(s.w[i:i+n]==q for i in range(len(s.w)-n+1))
class Zh:
    def __init__(s,t): s.t=re.sub(r'\s','',t);s.w=set(jieba.cut(s.t))
    def co(s,q):
        if '…' in q:
            a=[x for x in q.split('…') if x];return bool(re.search('.{1,6}'.join(map(re.escape,a)),s.t))
        return (q in s.w or any(x in s.w and len(x)<=2 and q in x and q in '狗猫鸟鱼马牛羊猪鸡鸭' for x in s.w)) if len(q)==1 else q in s.t
def van(st,l):   # mọi chữ của một bước, một tiếng
    o=[]
    def di(x,k=''):
        if isinstance(x,dict):
            if 't' in x and 'l' in x:
                if x['l']==l: o.append(x['t'])
            else:
                for a,b in x.items():
                    if a in('note','vi','who','img','py','apy','bg','from','ph','desc') or a.startswith('a_'): continue
                    di(b,a)
        elif isinstance(x,list): [di(y,k) for y in x]
        elif isinstance(x,str):
            han=bool(re.search('[一-鿿]',x))
            if k=='en' or k=='zh':
                if k==l: o.append(x)
            elif not x.startswith('tai-nguyen') and han==(l=='zh'): o.append(x)
    di({a:b for a,b in st.items() if a!='type'});return ' . '.join(o)
# ---- từ mới theo khung
def doc_tu(s,l):
    o=[]
    for ph in s.split(' | '):
        m=re.match(r'Mới(.*?): (.*)',ph)
        if not m: continue
        n='lõi' if 'lõi' in m[1] else 'vòng ngoài'
        for x in re.split(r', (?![^(]*\))',m[2]):
            x=x.strip()
            if l=='en': x=re.sub(r'\(.*?\)','',x).strip()
            else: x=''.join(re.findall('[一-鿿…]',x.split('(')[0]))
            if x: o.append((x,n))
    return o
TU={'en':{},'zh':{}};UN={}
for f in'abc':
    for r in json.load(open(f'{K}/{f}.json'))['rows']:
        for w in r['web']:
            UN[w['ngay']]=r['unit'] or 0
            for l in TU:
                for x,n in doc_tu(w[l].get('tu',''),l):
                    if x not in TU[l]: TU[l][x]=dict(ngay=w['ngay'],unit=r['unit'] or 0,nhan=n)
                    elif n=='lõi': TU[l][x]['nhan']=n
MAY={'en':En,'zh':Zh}
ngay_u=collections.defaultdict(list)
for n,u in sorted(UN.items()): ngay_u[u].append(n)
# ---- lịch 42 quyển
LICH={}
def dat(k,ng,p='ca'):
    b=T[k];P=b['p'];h=len(P)//2;P={'dau':P[:h],'sau':P[h:],'ca':P}[p];LICH.setdefault(ng,[]).append((k,p,b['en']+' . '+' . '.join(x[0] for x in P),b['zh']+'。'+'。'.join(x[1] for x in P)))
for u in range(1,13):
    N=ngay_u[u][:8]
    for i,(q,p) in enumerate((('r1','dau'),('r1','sau'),('r1','ca'),('bb','ca'),('r2','dau'),('r2','sau'),('r2','ca'),('bb','ca'))): dat(f'u{u}{q}',N[i],p)
for k,a in(('t01',1),('t10',37),('t19',73),('t28',109),('t29',113),('t30',117)):
    for i,p in enumerate(('dau','sau','ca','ca')): dat(k,a+i,p)
if __name__=='__main__':
    print({u:(v[0],v[-1],len(v)) for u,v in ngay_u.items()})
    KQ={}
    for l,M in MAY.items():
        ST={n:[(st['type'],M(van(st,l))) for st in D[n]['steps']] for n in D}
        BK={n:[(k,M(e if l=='en' else z)) for k,p,e,z in v] for n,v in LICH.items()}
        SA={k:[M(x[0 if l=='en' else 1]) for x in b['p']]+[M(b['en'] if l=='en' else b['zh'])] for k,b in T.items()}
        for x,i in TU[l].items():
            u=i['unit'];co={n:[t for t,m in v if m.co(x)] for n,v in ST.items()}
            khac=sum(len([t for t in v if t not in('truyen','cham')]) for v in co.values());tr=sum(len([t for t in v if t in('truyen','cham')]) for v in co.values());trt=sum('truyen' in v for v in co.values())
            bk=sum(any(m.co(x) for _,m in v) for v in BK.values())
            q=[k for k,v in SA.items() if any(m.co(x) for m in v)]
            tu=[k for k in q if k.startswith(f'u{u}') and not k[len(f'u{u}')].isdigit()] if u else []
            i.update(khac=khac,truyen=tr,ngay_truyen=trt,sach=bk,nay=khac+tr,moi=khac+bk,quyen=q,quyen_unit=tu,trang_unit=sum(m.co(x) for k in tu for m in SA[k]),
               truyen_unit=sum('truyen' in co[n] for n in ngay_u[u]))
        KQ[l]=TU[l]
    json.dump(KQ,open('/home/claude/gui/dem/kq.json','w'),ensure_ascii=False,indent=0)
    for l in KQ:
        V=KQ[l].values();print('\n=====',l,len(V),'từ mới')
        for n in('lõi','vòng ngoài'):
            W=[v for v in V if v['nhan']==n];U=[v for v in W if v['unit']]
            print(f"-- {n}: {len(W)} (trong unit {len(U)})")
            print('   có trong truyện web của unit',sum(v['truyen_unit']>0 for v in U),'| có trong 3 quyển của unit',sum(bool(v['quyen_unit']) for v in U),'| ≥2 quyển',sum(len(v['quyen_unit'])>=2 for v in U),'| có trong bất kì quyển nào',sum(bool(v['quyen']) for v in W),'| truyện web cả khoá',sum(v['ngay_truyen']>0 for v in W))
            for t in(5,8,12): print(f'   ≥{t} lượt: nay',sum(v["nay"]>=t for v in W),'→ thay sách',sum(v["moi"]>=t for v in W))
            a=sorted(v['nay'] for v in W);b=sorted(v['moi'] for v in W);print('   trung vị',a[len(a)//2],'→',b[len(b)//2],'| lượt từ truyện:',round(sum(v['truyen'] for v in W)/len(W),1),'→ từ sách:',round(sum(v['sach'] for v in W)/len(W),1))
