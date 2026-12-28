# Kiểm lời reader/big book: python3 kiemloi.py  (đọc loi/*.txt, ghi loi.json có pinyin)
import json,re,sys,glob,os,warnings;warnings.filterwarnings('ignore')
import logging;logging.disable(50)
sys.path.insert(0,'../day-online');import pinyin_chuan as P,jieba
from pycccedict.cccedict import CcCedict
D=CcCedict();S=os.environ.get('KHO','/tmp/claude-0/s/250010202848/scratchpad/')
kho=''.join(open(S+f,encoding='utf8').read() for f in('ret/kho/off/seedling/seedling-data.js','ret/kho/off/little-seed/little-seed-data.js'))
rows=[]
for x in 'abc': rows+=json.load(open(S+'ret/kho/goc/chuong-trinh/cong-cu/khung/grid/out/canopy-%s.json'%x))['rows']
def cu(b): return kho+' '.join(json.dumps(r['web'],ensure_ascii=False) for r in rows if r['buoi']<=b)
ALL=cu(60)
for w in ['小狗','小猫','Nam老师','走不了','猫先生']: jieba.add_word(w)
def lem(w):
    c=[w];
    for s,r in(('ies','y'),('es',''),('s',''),('ing',''),('ing','e'),('ed','')):
        if w.endswith(s): c.append(w[:-len(s)]+r)
    if w.endswith('ning') or w.endswith('mming') or w.endswith('ping'): c.append(w[:-4])
    return c
n=lambda t:re.sub(r"[^a-z0-9 ]","",t.lower()).strip()
B=[(k[0]+' '+k[1],k[2],[x[0] for x in k[4]]) for k in json.load(open(S+'sach.json'))]
for u in json.load(open(S+'tw_canopy.json')):
    for s in u['st']: B.append(('WEB '+u['key'],s['t'],[q['t'] for r in s['rows'] for q in r['en']]))
spl=lambda L:{n(y) for x in L for y in re.split(r'[.!?]+',x) if len(n(y).split())>2}
def sach():
    o=[]
    for f in sorted(glob.glob('loi/chang*.txt')):
        for l in open(f,encoding='utf8'):
            l=l.rstrip('\n')
            if l.startswith('# '):
                k,b,l_,en,zh=[x.strip() for x in l[2:].split(';')];o.append(dict(k=k,b=int(b),loai=l_,en=en,zh=zh,g=[],p=[]))
            elif l.startswith('> '): o[-1]['g'].append(l[2:])
            elif l.strip():
                c=[x.strip() for x in l.split(' | ')];assert len(c)==(4 if 'Big' in o[-1]['loai'] else 3) or ('Big' in o[-1]['loai'] and len(c)==4) or len(c)==3,l
                o[-1]['p'].append(c)
    return o
FIX=json.load(open('pinyin-sua.json')) if os.path.exists('pinyin-sua.json') else []
def py(z):
    t=P.py(z,True);o='';mo=False
    for part in re.split('(")',t):
        if part=='"':
            mo=not mo;o=(o.rstrip()+(' ' if o.strip() else '')+'“') if mo else o.rstrip()+'” '
        else:o+=part.lstrip() if o.endswith(('“',' ')) else part
    t=re.sub(r'\s+',' ',o).strip()
    for a,b in FIX:t=t.replace(a,b)
    t=re.sub(r"(^|[.!?…]”? |“)(\w)",lambda m:m[1]+m[2].upper(),t)
    for a,b in FIX:t=t.replace(a,b)
    return t
if __name__=='__main__':
    bk=sach();A=set()
    for b in bk:
        C=cu(b['b']);low=set(re.findall(r"[a-z']+",C.lower()));lowall=set(re.findall(r"[a-z']+",ALL.lower()))
        big='Big' in b['loai'];ws=[re.findall(r"[A-Za-zôÔũ']+",p[0]) for p in b['p']];nE=sum(map(len,ws))
        late=set();new=set()
        for w in {x.lower().strip("'") for y in ws for x in y}:
            if not any(c in low for c in lem(w)): (late if any(c in lowall for c in lem(w)) else new).add(w)
        nz=set()
        for p in b['p']:
            for t in jieba.cut(p[1]):
                if re.search('[一-鿿]',t) and t not in C:
                    e=D.get_entry(t);nz.add(t+('' if t in ALL else '*')+('' if e else '?'))
        lo=max(len(s.split()) for p in b['p'] for s in re.split(r'[.!?…]+',p[0]) if s.strip())
        a=spl([p[0] for p in b['p']]);tr=[(x[0],x[1],sorted(a&spl(x[2]))) for x in B if len(a&spl(x[2]))>1]
        fl=[] 
        if big and not 12<=len(b['p'])<=14 or not big and len(b['p'])!=12: fl.append('SỐ TRANG')
        if not big and not 60<=nE<=95: fl.append('SỐ CHỮ')
        b.update(nE=nE,lo=lo,moi=sorted(new),som=sorted(late))
        b['tpy']=py(b['zh']);b['py']=[py(p[1]) for p in b['p']]
        print(b['k'],b['en'],'|trang',len(b['p']),'chữ',nE,'dài',lo,*fl,'|mới',sorted(new),'|sớm',sorted(late),'|Trung',sorted(nz),'|trùng',tr)
    json.dump(bk,open('loi.json','w'),ensure_ascii=False,indent=1)
    t=[(b['en'],b['k']) for b in bk];print('tổng',len(bk),'reader',sum('Big' not in b['loai'] for b in bk),'big',sum('Big' in b['loai'] for b in bk))
