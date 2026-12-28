# -*- coding: utf-8 -*-
"""Thử các cách bù trên máy: cộng dần Truyện giữ lại, Gọi lại mỗi ngày, Trang thêm, Con viết. KHUNG=… python3 mo_phong_bu.py"""
import json,re,os,collections,sys
import dem_tu as d
GIU=[6,14,29,43,49,61,66,80,88,95,102]+[115,116,117,118]
def van_st(n,l): return [(st['type'],d.MAY[l](d.van(st,l))) for st in d.D[n]['steps']]
CO={}   # (l,từ) -> {ngày:[loại]}
SM={l:{n:van_st(n,l) for n in d.D} for l in d.MAY};BK={l:{n:[d.MAY[l](e if l=='en' else z) for k,p,e,z in v] for n,v in d.LICH.items()} for l in d.MAY}
W=[(l,x) for l in d.TU for x in d.TU[l]]
def dem(cfg):
    R={w:collections.Counter() for w in W};TX={w:set() for w in W}
    for l,x in W:
        for n in d.D:
            for t,m in SM[l][n]:
                if not m.co(x): continue
                if t in('truyen','cham'):
                    if cfg['truyen']=='web' or (t=='truyen' and n in cfg.get('giu',[])): R[l,x][n]+=1; TX[l,x].add(n) if t=='truyen' else 0
                else: R[l,x][n]+=1
            if cfg['truyen']=='sach' and any(m.co(x) for m in BK[l][n]) and not(n in(115,116,117,118) and n in cfg.get('giu',[])): R[l,x][n]+=1;TX[l,x].add(n)
    return R,TX
def tong(R,w): return sum(R[w].values())
def bao(ten,R,TX):
    print('\n###',ten)
    for l in('en','zh'):
        for nh,ng in(('lõi',8),('vòng ngoài',5)):
            V=[w for w in W if w[0]==l and d.TU[l][w[1]]['nhan']==nh];U=[w for w in V if d.TU[l][w[1]]['unit']]
            tu=lambda w:len([n for n in TX[w] if d.UN[n]==d.TU[l][w[1]]['unit']])
            sau=lambda w:len({d.UN[n] or 100+n//10 for n in R[w] if n>max(d.ngay_u[d.TU[l][w[1]]['unit']])}) if d.TU[l][w[1]]['unit'] else 9
            c=sorted(tong(R,w) for w in V)
            print(f"{l} {nh} {len(V)}: đủ ≥{ng}: {sum(x>=ng for x in c)} ({100*sum(x>=ng for x in c)//len(c)}%) · dưới 5: {sum(x<5 for x in c)} · trung vị {c[len(c)//2]} · trong truyện/sách của unit ≥1 ngày: {sum(tu(w)>=1 for w in U)}/{len(U)}, ≥2 ngày: {sum(tu(w)>=2 for w in U)}/{len(U)} · quay lại ≥2 unit/chặng sau: {sum(sau(w)>=2 for w in U)}/{len(U)}")
def goilai(R,so=6):
    """mỗi ngày so thẻ, chọn từ đã học có tổng lượt thấp nhất, cách lần gặp trước ≥3 ngày; thẻ có cả hai tiếng"""
    slot=collections.Counter()
    for n in range(3,121):
        C=[w for w in W if d.TU[w[0]][w[1]]['ngay']<n and all(abs(n-m)>=3 for m in R[w] if R[w][m] and m<=n)]
        C.sort(key=lambda w:(tong(R,w)-(3 if d.TU[w[0]][w[1]]['nhan']=='lõi' else 0),d.TU[w[0]][w[1]]['ngay']))
        for w in C[:so]: R[w][n]+=1;slot[n]+=1
    return slot
def trangthem(R,TX,trang=2,moi=2):
    """mỗi ngày `trang` trang, mỗi trang tối đa `moi` từ thiếu mỗi tiếng; hôm sau nghe lại"""
    dung=0;con=0
    for n in range(1,121):
        u=d.UN[n];
        for l in('en','zh'):
            C=[w for w in W if w[0]==l and d.TU[l][w[1]]['ngay']<=n and d.TU[l][w[1]]['unit']==u and (u or n-d.TU[l][w[1]]['ngay']<9) and n not in TX[w]]
            f=lambda w:len([m for m in TX[w] if d.UN[m]==u])
            C=[w for w in C if f(w)<2];C.sort(key=lambda w:(f(w),d.TU[l][w[1]]['nhan']!='lõi',tong(R,w)))
            for w in C[:trang*moi]:
                dung+=1;R[w][n]+=1;TX[w].add(n)
                if n<120 and d.UN[n+1]==u: R[w][n+1]+=1;TX[w].add(n+1)
    return dung
def viet(R,en=5,zh=1):
    E=[w for w in W if w[0]=='en' and re.fullmatch(r"[A-Za-z]{3,11}",w[1])];lan=collections.Counter();ch=collections.Counter()
    for n in range(1,121):
        C=[w for w in E if (d.TU['en'][w[1]]['ngay']<=n and lan[w]==0) or (lan[w]==1 and n-R[w,'v']>=6)] if 0 else [w for w in E if d.TU['en'][w[1]]['ngay']<=n and lan[w]<2 and not(lan[w]==1 and n-cuoi[w]<6)]
        C.sort(key=lambda w:(lan[w],d.TU['en'][w[1]]['nhan']!='lõi',tong(R,w)))
        for w in C[:en]: R[w][n]+=1;lan[w]+=1;cuoi[w]=n
        C=[w for w in W if w[0]=='zh' and len(w[1])<=2 and d.TU['zh'][w[1]]['ngay']<=n and ch[w]==0];C.sort(key=lambda w:(d.TU['zh'][w[1]]['nhan']!='lõi',tong(R,w)))
        for w in C[:zh]: R[w][n]+=1;ch[w]+=1
    return len(E),sum(v>=1 for v in lan.values()),sum(v>=2 for v in lan.values()),len(ch)
cuoi={}
if __name__=='__main__':
    R,TX=dem(dict(truyen='web'));bao('Hiện nay (truyện web)',R,TX)
    R,TX=dem(dict(truyen='sach'));bao('Chỉ thay bằng 42 quyển',R,TX)
    R,TX=dem(dict(truyen='sach',giu=GIU));bao('+ giữ 15 truyện web',R,TX)
    print('trang thêm, lượt từ cài:',trangthem(R,TX));bao('+ Trang thêm 2 trang mỗi ngày',R,TX)
    print('viết: từ Anh viết được, đã viết ≥1, ≥2, từ Trung viết:',viet(R));bao('+ Con viết',R,TX)
    s=goilai(R);bao('+ Gọi lại 6 thẻ mỗi ngày',R,TX)
    con=[(w,d.TU[w[0]][w[1]]['nhan'][:1],d.TU[w[0]][w[1]]['ngay'],tong(R,w)) for w in W if tong(R,w)<(8 if d.TU[w[0]][w[1]]['nhan']=='lõi' else 5)];print('\ncòn dưới ngưỡng',len(con),con)
    # chỉ Gọi lại + sách, không trang thêm, không viết
    R,TX=dem(dict(truyen='sach',giu=GIU));goilai(R);bao('(so) sách + 15 truyện + Gọi lại, không Trang thêm, không viết',R,TX)
