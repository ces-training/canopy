# -*- coding: utf-8 -*-
"""Dàn reader (A5 dọc) và big book (A4 ngang) thành PDF đọc thử. 0 đồng.  python3 dan_sach.py <thư mục ô> <thư mục ra>"""
import json,os,sys,html,re
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));O,RA=sys.argv[1:3];os.makedirs(RA+'/i',exist_ok=True);E=html.escape
WB=os.path.join(H,'..','workbook');TN=os.path.join(H,'..','..','tai-nguyen');GOC=os.path.join(H,'..','tranh-truyen','goc')
d=json.load(open(os.path.join(H,'u6_py.json')));d['bb']=json.load(open(os.path.join(H,'u6_bb_mu.json')))   # bản cũ «ngày đổi việc» (28/12) chị không duyệt: cảnh lệch nghề
def luu(im,k): im.convert('RGB').save(f'{RA}/i/{k}.jpg',quality=90);return f'i/{k}.jpg'
def o(k): return Image.open(f'{O}/{k}.png').convert('RGB').resize((1010,1010),Image.LANCZOS)
def rem(im,x0,x1):
    """che người trong tranh bằng rèm, để lại nơi chốn cho lớp đoán"""
    n=3;L=Image.new('RGBA',(1010*n,1010*n));D=ImageDraw.Draw(L);w=(x1-x0)/6;V=(66,24,30,255)
    for j in range(6):
        a=(x0+j*w)*n;b=(x0+(j+1)*w)*n;D.rectangle([a,40*n,b,1000*n],fill=(214,72,84,255));D.rectangle([a+w*n*.62,40*n,b,1000*n],fill=(186,52,68,255));D.rectangle([a+w*n*.12,40*n,a+w*n*.26,1000*n],fill=(236,112,118,255));D.line([a,40*n,a,1000*n],fill=V,width=4*n)
    D.line([x1*n,40*n,x1*n,1000*n],fill=V,width=4*n);D.line([x0*n,1000*n,x1*n,1000*n],fill=V,width=4*n)
    for j in range(6): cx=(x0+(j+.5)*w)*n;D.ellipse([cx-16*n,14*n,cx+16*n,46*n],outline=V,width=5*n)
    D.rounded_rectangle([(x0-16)*n,18*n,(x1+16)*n,36*n],9*n,fill=(196,142,74,255),outline=V,width=3*n)
    im=im.convert('RGBA');im.alpha_composite(L.resize((1010,1010),Image.LANCZOS));return im
def ghep(ks):
    B=Image.new('RGB',(1010,1010),'white')
    for i,k in enumerate(ks): B.paste((o(k[2:]) if k[:2]=='o/' else Image.open(f'{GOC}/{k}.webp').convert('RGB')).resize((500,500),Image.LANCZOS),(i%2*510,i//2*510))
    return B
def khung():
    B=Image.new('RGBA',(1010,1010),(253,240,214,255));D=ImageDraw.Draw(B);D.rectangle([0,760,1010,1010],fill=(244,217,170,255));D.rounded_rectangle([190,70,820,700],26,fill=(255,199,44,255),outline=(66,24,30,255),width=6);D.rounded_rectangle([236,116,774,654],12,fill='white',outline=(66,24,30,255),width=4)
    for f,x,h in(('kids_bong_a',40,430),('pets_cun_ngoi_a',770,250)):
        im=Image.open(f'{TN}/nhan-vat/{f}.webp').convert('RGBA');im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS);B.alpha_composite(im,(x,975-h))
    return B
T={'r1':[f'r1-{i:02}' for i in range(1,13)],'r2':[f'r2-{i:02}' for i in range(1,13)]}
A={k:[luu(o(x),x) for x in v] for k,v in T.items()}
def mu(k,gio=0):
    """trang đoán: một chiếc mũ to trên trời, Bông và cún nhìn lên"""
    B=Image.new('RGBA',(1010,1010));D=ImageDraw.Draw(B)
    for y in range(1010): D.line([(0,y),(1010,y)],fill=(tuple(round(a+(b-a)*min(1,y/780)) for a,b in zip((150,208,238),(232,246,250)))+(255,)))
    for x,y,s in((60,120,1),(770,70,1.1),(820,420,.7)):
        for dx,dy,r in((0,24,30),(44,4,44),(96,18,36),(130,30,24)): D.ellipse([x+(dx-r)*s,y+(dy-r)*s,x+(dx+r)*s,y+(dy+r)*s],fill='white')
    D.ellipse([-300,800,1310,1500],fill=(143,190,84,255),outline=(66,24,30,255),width=5)
    m=Image.open(f'{O}/../mu_{k}.png');s=min(520/m.width,420/m.height);m=m.resize((round(m.width*s),round(m.height*s)),Image.LANCZOS);B.alpha_composite(m,(505-m.width//2,300-m.height//2))
    for f,x,h in(('kids_bong_a',250,400),('pets_cun_dung_a',560,215)):
        im=Image.open(f'{TN}/nhan-vat/{f}.webp').convert('RGBA');im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS);B.alpha_composite(im,(x,965-h))
    return B
def web(k): return Image.open(f'{GOC}/{k}.webp').convert('RGB').resize((1010,1010),Image.LANCZOS)
def cho(s):
    B=Image.new('RGB',(1010,1010),(238,240,242));from_=__import__('PIL.ImageFont',fromlist=['x']);ImageDraw.Draw(B).multiline_text((505,505),s,fill=(110,110,120),font=from_.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',46),anchor='mm',align='center',spacing=18);return B
nk=o('bb-07b') if os.path.exists(f'{O}/bb-07b.png') else cho('Tranh chờ vẽ:\nphòng khám răng,\nBông ngồi ghế há miệng,\nnha sĩ soi răng')
bb={1:o('bb-01'),2:mu('y_ta'),3:web('tr_27_0-b'),4:mu('dau_bep'),5:web('tr_26_1-c'),6:mu('nha_si'),7:nk,8:mu('non'),9:o('bb-13f'),10:mu('lai_xe'),11:o('bb-11'),12:ghep(['tr_26_1-c','tr_27_0-b','o/bb-11','o/bb-13f']),13:o('r1-02'),14:khung()}
A['bb']=[luu(bb[i],f'bbp-{i:02}') for i in range(1,15)]
BIA={'r1':luu(o('r1-04'),'bia1'),'r2':luu(o('r2-01'),'bia2'),'bb':luu(o('bb-01'),'bia3')}
Image.open(os.path.join(H,'..','truyen-web','ces-logo.webp')).save(RA+'/logo.png')
F=os.path.abspath(WB)+'/fonts/'
CSS=open(os.path.join(WB,'wb.css'),encoding='utf-8').read().replace('url(fonts/','url(file://'+F).replace('@page{size:A4;margin:0}','')
CSS+='''*{box-sizing:border-box}body{margin:0}.p{position:relative;overflow:hidden;break-after:page;background:#fff;color:#2a1a1c}.p:last-child{break-after:auto}
.a5{width:148mm;height:210mm;padding:7mm 7mm 0}.a5 .t{width:134mm;height:134mm;border-radius:4mm;display:block}.e{font:700 18pt/1.28 Andika}.z{font:500 17pt/1.4 'Noto Sans CJK SC',Andika}.y{font:400 11pt/1.35 Andika;color:#6b5558}
.a5 .c{height:58mm;display:flex;flex-direction:column;justify-content:center;gap:1.6mm;text-align:center}.so{position:absolute;bottom:4mm;font:700 10pt Andika;color:#9b8689}.a5 .so{right:8mm}
.a4{width:297mm;height:210mm;display:flex;gap:9mm;align-items:center;padding:7mm 9mm 7mm 7mm}.a4 .t{width:196mm;height:196mm;border-radius:5mm;flex:none}.a4 .c{flex:1;display:flex;flex-direction:column;gap:5mm}.a4 .e{font-size:23pt}.a4 .z{font-size:22pt;word-break:keep-all}.a4 .y{font-size:14pt}.a4 .so{right:9mm}
.bia{background:#fff6e2;text-align:center}.bia.a5{display:flex;flex-direction:column;align-items:center;gap:2.5mm;padding-top:9mm}.bia .k{font:800 11pt 'Baloo 2';color:#b8141c}.bia .n{font:800 29pt/1.05 'Baloo 2';color:#e3262e}.bia .zz{font:500 19pt 'Noto Sans CJK SC'}.bia .t{border:1mm solid #ffc72c}.bia.a5 .t{width:118mm;height:118mm}.lg{position:absolute;left:8mm;top:8mm;width:15mm}.ten{font:400 12pt Andika;display:flex;gap:3mm;align-items:flex-end;width:110mm;margin-top:auto;margin-bottom:9mm}.ten i{flex:1;border-bottom:.35mm solid #666;height:6mm}
.bia.a4 .c{align-items:center;text-align:center;gap:4mm}.bia.a4 .n{font-size:40pt}.bia.a4 .zz{font-size:26pt}.bia.a4 .ten{width:80mm;margin:12mm 0 0}'''
esc=lambda s:E(s).replace('___','<span style="display:inline-block;width:2.6em;border-bottom:.4mm solid #333"></span>').replace('&quot;','"')
def cong(s):   # ngoặc kép cong
    o_='';m=False
    for ch in s:
        if ch=='"':m=not m;o_+='“' if m else '”'
        else:o_+=ch
    return o_.replace("'",'’')
def dongcau(s,big):   # big book: mỗi câu một dòng, không cắt giữa từ
    if not big: return s
    return re.sub(r'(?<=[.!?。！？”])\s*(?=[^\s.!?。！？”])','<br>',s) if not re.search('___',s) else re.sub(r'(?<=[.!?。！？])\s*(?=[^\s.!?。！？”])','<br>',s)
def sach(k):
    b=d[k];kho='a4' if k=='bb' else 'a5';loai='Big book' if k=='bb' else 'Reader';n=f'<div class="k">ANH – TRUNG – KIDS · CANOPY<br>Unit 6 · {loai}</div><div class="n">{esc(cong(b["en"]))}</div><div class="zz">{E(b["zh"])}</div><div class="y">{E(b["tpy"])}</div>';t='<div class="ten">My name: <i></i></div>';im=f'<img class="t" src="{BIA[k]}">';lg='<img class="lg" src="logo.png">'
    h=f'<div class="p bia a5">{lg}{n}{im}{t}</div>' if k!='bb' else f'<div class="p bia a4">{im}<div class="c"><img src="logo.png" style="width:20mm">{n}{t}</div></div>'
    for i,((e,z),y) in enumerate(zip(b['p'],b['py'])):
        h+=f'<div class="p {kho}"><img class="t" src="{A[k][i]}"><div class="c"><div class="e">{esc(dongcau(cong(e),k=="bb")).replace("&lt;br&gt;","<br>")}</div><div><div class="z">{esc(dongcau(z,k=="bb")).replace("&lt;br&gt;","<br>")}</div><div class="y">{esc(y)}</div></div></div><div class="so">{i+1}</div></div>'
    return h,kho
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page()
    for k in('r1','r2','bb'):
        h,kho=sach(k);f=f'{RA}/{k}.html';open(f,'w',encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{h}');pg.goto('file://'+os.path.abspath(f));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
        tr=pg.evaluate("()=>[...document.querySelectorAll('.p')].filter(p=>p.scrollHeight>p.clientHeight+1||[...p.querySelectorAll('.c')].some(c=>c.scrollHeight>c.clientHeight+1)).length")
        ten='Unit 6. '+re.sub(r"[^\w .-]",'',d[k]['en'])+(' - Big book' if k=='bb' else '');w,c=('297mm','210mm') if kho=='a4' else ('148mm','210mm')
        pg.pdf(path=f'{RA}/{ten}.pdf',width=w,height=c,print_background=True);print(ten,len(d[k]['p'])+1,'trang, tràn',tr,round(os.path.getsize(f'{RA}/{ten}.pdf')/1e6,1),'MB')
    br.close()
