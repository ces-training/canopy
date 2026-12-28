import json,re,sys,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'../day-online');import pinyin_chuan as P,jieba
from pycccedict.cccedict import CcCedict
D=CcCedict();d=json.load(open(sys.argv[1]));out={}
import subprocess
S='/tmp/claude-0/s/250010202848/scratchpad/'
kho=open(S+'ret/kho/off/seedling/seedling-data.js',encoding='utf8').read()+open(S+'ret/kho/off/little-seed/little-seed-data.js',encoding='utf8').read()
import json as J
rows=[]
for x in 'abc': rows+=J.load(open(S+'ret/kho/goc/chuong-trinh/cong-cu/khung/grid/out/canopy-%s.json'%x))['rows']
cu=kho+' '.join(J.dumps(r['web'],ensure_ascii=False) for r in rows if r['buoi']<=28)
low=set(re.findall(r"[a-z']+",cu.lower()))
for k,b in d.items():
    nE=0;print('\n==',k,b['en'],b['zh'],P.py(b['zh'],True));moiE=set();moiZ=set();b['tpy']=P.py(b['zh'],True);b['py']=[]
    for e,z in b['p']:
        w=re.findall(r"[A-Za-zôÔ']+",e);nE+=len(w);moiE|={x for x in w if x.lower().strip("'") not in low}
        for t in jieba.cut(z):
            if re.search('[一-鿿]',t):
                if not D.get_entry(t) and t not in cu: moiZ.add(t+'(không có trong từ điển)')
                elif t not in cu: moiZ.add(t)
        p=P.py(z,True);b['py'].append(p);print(len(w),e,'|',z,'|',p)
    s=[x for e,_ in b['p'] for x in re.split(r'[.!?…]+',e) if x.strip()]
    print('trang',len(b['p']),'chữ Anh',nE,'chữ Hán',sum(len(re.findall('[一-鿿]',z)) for _,z in b['p']),'câu dài nhất',max(len(x.split()) for x in s),'từ Anh chưa gặp',moiE,'từ Trung chưa gặp',moiZ)
json.dump(d,open(sys.argv[1].replace('.json','_py.json'),'w'),ensure_ascii=False,indent=1)
