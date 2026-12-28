# -*- coding: utf-8 -*-
"""Gom 42 quyển thành một danh sách chung: khoá, bậc loại, tên, lời, pinyin, tên tệp."""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__))
# 6 reader không thuộc unit nào (chị Duyên chốt 28/12/2026: ghi rõ là ôn hay lễ hội, không ghi số tuần): nhãn trên bìa, đầu tên tệp
NGOAI={'t01':('Review · Seedling','Ôn Seedling'),'t10':('Review · Units 1–4','Ôn Unit 1–4'),'t19':('Review · Units 5–8','Ôn Unit 5–8'),'t28':('Review · All Units','Ôn cả khoá'),'t29':('Festival · Mid-Autumn','Lễ hội Trung thu'),'t30':('Festival · Lunar New Year','Lễ hội Tết')}
def tat():
    R={}
    for b in json.load(open(H+'/loi.json')): R[b['k'].lower()]=dict(big='Big' in b['loai'],en=b['en'],zh=b['zh'],tpy=b['tpy'],p=[x[:2] for x in b['p']],py=b['py'])
    U=json.load(open(H+'/u6_py.json'));U['bb']=json.load(open(H+'/u6_bb_mu.json'))
    for k in('r1','r2','bb'): b=U[k];R['u6'+k]=dict(big=k=='bb',en=b['en'],zh=b['zh'],tpy=b['tpy'],p=b['p'],py=b['py'])
    T=[f'u{i}{x}' for i in range(1,13) for x in('r1','r2','bb')];T=['t01']+T[:12]+['t10']+T[12:24]+['t19']+T[24:]+['t28','t29','t30'];O={}
    for k in T:
        b=R[k];so=int(re.match(r'[a-z](\d+)',k)[1]);b['k']=k;b['nhan']=f'Unit {so}' if k[0]=='u' else NGOAI[k][0]
        b['tep']=(f'Unit {so:02}. ' if k[0]=='u' else NGOAI[k][1]+'. ')+re.sub(r"[^\w .-]",'',b['en']);b['so']=f'rb-{k}';O[k]=b
    assert len(O)==42;return O
if __name__=='__main__':
    for k,b in tat().items(): print(k,b['tep'],len(b['p']),'big' if b['big'] else '')
