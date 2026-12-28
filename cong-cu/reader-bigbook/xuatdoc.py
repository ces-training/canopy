import json,hashlib,os
d=json.load(open('loi.json'));O=os.path.abspath('doc');os.makedirs(O,exist_ok=True)
import re
g=lambda k:'on' if k[0]=='T' else re.match(r'U\d+',k)[0]
chude={'U1':'Unit 1 · Thứ, tháng, giờ','U2':'Unit 2 · Ngày và sinh nhật','U3':'Unit 3 · Một ngày của em','U4':'Unit 4 · Sở thích','U5':'Unit 5 · Nơi chốn','U7':'Unit 7 · Phương tiện','U8':'Unit 8 · Sở thú','U9':'Unit 9 · Nông trại','U10':'Unit 10 · Thiên nhiên','U11':'Unit 11 · Ở đâu?','U12':'Unit 12 · Nhà hàng','on':'Tuần ôn và lễ hội'}
esc=lambda s:s.replace('___','\\_\\_\\_')
def quyen(b):
    big='Big' in b['loai']
    o=['### %s: %s · %s'%(b['loai'],b['en'],b['zh']),'',b['g'][0],'']
    o+=['| Trang | Tiếng Anh | Tiếng Trung | Tranh%s |'%(' | Cô làm gì' if big else ' và chỗ cười'),'|---|---|---|---|'+('---|' if big else '')]
    for i,(p,y) in enumerate(zip(b['p'],b['py']),1):
        o.append('| %d | %s | %s %s | %s |'%(i,esc(p[0]),esc(p[1]),esc(y),' | '.join(p[2:])))
    return '\n'.join(o+['','**%s** %s'%('Hoạt động:' if big else 'Sau khi đọc:',b['g'][1]),''])
S={}
for b in d: S.setdefault(g(b['k']),[]).append(b)
for k in chude:
    t='## '+chude[k]+'\n\n'+'\n'.join(quyen(b) for b in S[k]);f=O+'/%s.md'%k;open(f,'w').write(t);print(k,len(S[k]),len(t.encode()),'sha256:%s:%s'%(hashlib.sha256(t.encode()).hexdigest(),f))
