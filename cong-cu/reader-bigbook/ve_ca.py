# -*- coding: utf-8 -*-
"""Xếp cảnh trong canh/*.txt thành tờ 4×4, mỗi reader trọn một tờ. 0 đồng.  python3 ve_ca.py  → lời lệnh, tờ mẫu; rồi ve_sach.py gui <tờ…>"""
import re,os,json,glob,sys
import ve_sach as S;from nguoi import NG,TEP,GOC
from PIL import Image
H,LV=S.H,S.LV
C={};MAU={}
for f in sorted(glob.glob(H+'/canh/[0-9]*.txt')):
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if l.startswith('## '): k,m=l[3:].split(' mau: ');k=k.lower();MAU[k]=m.split()
        elif l and l[0]!='#': a,b=l.split(' = ',1);C[f'{k}-{int(a):02}']=b
C['vat-vit']="Plain pure white background, nothing else. One small yellow fluffy duckling with an orange beak and orange feet stands in the middle, seen from the side, whole body, large. No people."
C['vat-cheo']="Plain pure white background, nothing else. One single white Chinese dumpling, half-moon shape with small folds along its upper edge, lies in the middle, large. No people."
C['vat-dongho']="Plain pure white background, nothing else. One big round red wall clock with a thick red frame stands in the middle, large, seen straight from the front. Its white face is completely empty, without hands, without marks and without numbers. No people."
C['vat-nen']="Plain pure white background, nothing else. One single thin blue and white striped birthday candle with a small yellow flame stands upright in the middle, large. No people."
r=lambda b,i,j:[f'{b}-{x:02}' for x in range(i,j+1)]
sach=lambda b:[k for k in C if k.startswith(b+'-')]
T={'t01':['u9bb-09','t01-05','t01-11','t01-07'],'u1r1':['u1r1-01','u1r1-12','u1r1-10','u1r1-09'],'u1r2':['vat-dongho','u1r2-08','u1r2-11','u1r2-12'],'u2r1':r('u2bb',1,4),'u2r2':r('u2bb',5,8),'t10':r('u2bb',9,13),
'u3r1':['u3r1-02','u3r1-09','u3r1-10','u3r1-12'],'u3r2':r('u7bb',9,12),'u4r1':r('u4bb',1,4),'u4r2':r('u4bb',5,8),'u11r1':r('u4bb',9,12),'u11r2':['u4bb-13','u5bb-13','u10bb-13','u8bb-13'],
'u5r1':r('u5bb',1,4),'u5r2':r('u5bb',5,8),'t30':r('u5bb',9,12),'u7r1':r('u7bb',1,4),'u7r2':r('u7bb',5,8),'u8r1':r('u8bb',1,4),'u8r2':r('u8bb',5,8),'t19':r('u8bb',9,12),
'u9r1':r('u9bb',1,4),'u9r2':r('u9bb',5,8),'t28':r('u9bb',10,13),'u10r1':r('u10bb',1,4),'u10r2':r('u10bb',5,8),'u12r1':r('u10bb',9,12),'u12r2':['vat-cheo','u12r2-05','u12r2-04','u12r2-09'],'t29':['vat-vit','t29-02','t29-04','t29-12'],
'u1bb':['u1bb-05','u1bb-06','u1bb-11','u1bb-12'],'u3bb':['vat-nen','u3bb-10','u3bb-06'],'u11bb':['u11bb-05','u11bb-11','u11bb-13'],'u12bb':['u12bb-10','u12bb-11','u12bb-13']}
def nguoi(o):
    s=[]
    for t in o:
        for x in re.findall(r'\{(\w+)\}',t):
            assert x in NG,x
            x=GOC.get(x,x)
            if x in TEP and x not in s:s.append(x)
    return s
def to_nguoi(ds,ra):
    h=[ds] if len(ds)<8 else [ds[:(len(ds)+1)//2],ds[(len(ds)+1)//2:]];B=Image.new('RGB',(1700,600*len(h)),'white')
    for y,hd in enumerate(h):
        w=1700//len(hd)
        for i,n in enumerate(hd):
            im=Image.open(f'{H}/../../tai-nguyen/nhan-vat/{TEP[n][0]}_a.webp').convert('RGBA')
            if n=='CHEF': im=im.crop((0,0,im.width,int(im.height*.27)))
            im.thumbnail((w-14,320 if n in('PUPPY','KITTEN') else 580),Image.LANCZOS);B.paste(im,(i*w+(w-im.width)//2,y*600+592-im.height),im)
    B.save(ra,quality=92)
def lenh(o,ds):
    n=round(len(o)**.5)
    hai='In two rows, first the upper row from left to right, then the lower row from left to right, it shows ' if len(ds)>7 else 'From left to right it shows '
    s=("A 4x4 grid of 16 separate children's picture-book illustrations on one square sheet, 4 rows and 4 columns, separated by thin plain white gutters, no borders and no frames, every panel a square of the same size. "
    "Two reference images are attached. Reference image one is the character sheet. "+hai+', '.join(TEP[x][1] for x in ds)+". Copy their faces, hair, skin colour, body shape and clothes exactly. "
    "Reference image two shows six finished pictures from the same book series. Copy their drawing style exactly, the clean dark outline, the flat bright colours, the soft simple shading, the face style, the head size and the amount of background detail. Do not copy their people into other panels. "
    "Every person and animal looks the same in all 16 panels and keeps the same clothes, unless the panel names other clothes. Small figures far away wear the same clothes too, and the man with square glasses always wears his glasses. Draw exactly the people and animals named in the panel, each one once, and nobody else. The number at the end of each panel description is the exact total. "
    "Every person has two arms, two hands with five fingers and two legs. Every animal has one head, one tail and the right number of legs. "
    "Every panel is one complete scene with a full background, seen from a medium distance, with the main characters large, whole and near the middle, and never cut by the edge of the panel. Read each panel description to the end and show its own action, its own objects and its own faces, even when two panels share a place. Eyes are open unless the panel says closed or asleep. Panels that name the same place show the same room, the same furniture and the same colours. "
    "No text, no letters, no numbers, no speech bubbles, no question marks and no panel numbers anywhere. All signs, books, papers, calendars, boards, buses and badges are blank. ")
    if n==2: s=s.replace('A 4x4 grid of 16','A 2x2 grid of 4').replace('4 rows and 4 columns','2 rows and 2 columns').replace('all 16 panels','all 4 panels')
    for i,x in enumerate(o): s+='Panel %d (row %d, column %d): %s '%(i+1,i//n+1,i%n+1,re.sub(r'\{(\w+)\}',lambda m:NG[m[1]],x))
    return re.sub(r'(\. )([a-z])',lambda m:m[1]+m[2].upper(),s).strip()
def dung(ten,ks,mau,sua={}):
    khoa=[];o=[]
    for k in ks:
        khoa.append(k+'~' if k in khoa else k);o.append(sua.get(k,C[k]))
    assert len(o) in(4,16),(ten,len(o));ds=nguoi(o);L=lenh(o,ds);open(f'{LV}/lenh-{ten}.txt','w').write(L);to_nguoi(ds or['BONG'],f'{LV}/nguoi-{ten}.jpg');S.to_canh(mau[:6],f'{LV}/canh-{ten}.jpg')
    p=f'{LV}/to.json';J=json.load(open(p)) if os.path.exists(p) else {};J[ten]={'o':khoa};json.dump(J,open(p,'w'))
    loi=re.findall(r'"|\bcircle|\bring\b|highlight|quack|meow|\{',L);print(ten,len(o),ds,len(L),loi or '')
if __name__=='__main__':
    co=set()
    for b,x in T.items():
        ks=sach(b)+x;co|=set(ks);p=[k.split('-')[0] for k in x if k.split('-')[0] not in(b,'vat')]
        dung('c-'+b,ks,(MAU[b][:4]+[m for q in dict.fromkeys(p) for m in MAU[q][:2]]+MAU[b][4:])[:6] if p else MAU[b])
    print('thiếu',[k for k in C if k not in co],'tổng tờ',len(T))
