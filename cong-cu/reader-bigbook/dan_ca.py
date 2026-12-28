# -*- coding: utf-8 -*-
"""Dàn cả 42 quyển. 0 đồng.  python3 dan_ca.py <thư mục ra> [quyển…]
Mỗi quyển: bản xem (từng trang) và bản in. Reader in A4 ngang hai mặt, gấp đôi ghim giữa, trang đệm để trắng. Big book in A4 ngang từng trang."""
import os,re,sys,html,io
from PIL import Image,ImageDraw
import segno,pypdf
from dulieu import tat
import them
H=os.path.dirname(os.path.abspath(__file__));RA=sys.argv[1];os.makedirs(RA+'/i',exist_ok=True)
O=os.environ.get('SACH_VE','/tmp/claude-0/s/250010202848/scratchpad/ve-sach')+'/o'
TN=os.path.join(H,'..','..','tai-nguyen');GOC=os.path.join(H,'..','tranh-truyen','goc');WB=os.path.join(H,'..','workbook');F=os.path.abspath(WB)+'/fonts/'
LINK='https://ces-training.github.io/canopy/nghe/?t=%s'
E=html.escape
def khung():
    B=Image.new('RGBA',(1010,1010),(253,240,214,255));D=ImageDraw.Draw(B);D.rectangle([0,760,1010,1010],fill=(244,217,170,255));D.rounded_rectangle([190,70,820,700],26,fill=(255,199,44,255),outline=(66,24,30,255),width=6);D.rounded_rectangle([236,116,774,654],12,fill='white',outline=(66,24,30,255),width=4)
    for f,x,h in(('kids_bong_a',40,430),('pets_cun_ngoi_a',770,250)):
        im=Image.open(f'{TN}/nhan-vat/{f}.webp').convert('RGBA');im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS);B.alpha_composite(im,(x,975-h))
    return B.convert('RGB')
U6BB={1:'bb-01',2:'q-yta',3:'27.0-b',4:'q-chef',5:'26.1-c',6:'q-nhasi',7:'bb-07b',8:'q-nong',9:'bb-13f',10:'q-laixe',11:'bb-11',12:'bb-12b',13:'r1-02'}
def tep(k,n):
    if k=='u6bb': x=U6BB[n];return f'{GOC}/tr_{x.replace(".","_")}.webp' if x[0].isdigit() else f'{O}/{x}.png'
    if k[:2]=='u6': return f'{O}/{k[2:]}-{n:02}.png'
    x=them.THAY.get(f'{k}-{n:02}',f'{k}-{n:02}');return f'{O}/{x}.png'
def anh(k,n,b,nhan=True):
    if b['big'] and n==len(b['p']): return khung()
    im=Image.open(tep(k,n)).convert('RGB')
    return them.sua(f'{k}-{n:02}',im,nhan).resize((1010,1010),Image.LANCZOS)
CSS=open(os.path.join(WB,'wb.css'),encoding='utf-8').read().replace('url(fonts/','url(file://'+F).replace('@page{size:A4;margin:0}','')
CSS+='''*{box-sizing:border-box}body{margin:0}.p{position:relative;overflow:hidden;break-after:page;background:#fff;color:#2a1a1c}.p:last-child{break-after:auto}
.a5{width:148mm;height:210mm;padding:7mm 7mm 0}.a5 .t{width:134mm;height:134mm;border-radius:4mm;display:block}.e{font:700 18pt/1.28 Andika}.z{font:500 17pt/1.4 'Noto Sans CJK SC',Andika}.y{font:400 11pt/1.35 Andika;color:#6b5558}
.a5 .c{height:58mm;display:flex;flex-direction:column;justify-content:center;gap:1.6mm;text-align:center}.so{position:absolute;bottom:4mm;font:700 10pt Andika;color:#9b8689}.a5 .so{right:8mm}.a5.chan .so{right:auto;left:8mm}
.a4{width:297mm;height:210mm;display:flex;gap:9mm;align-items:center;padding:7mm 9mm 7mm 7mm}.a4 .t{width:196mm;height:196mm;border-radius:5mm;flex:none}.a4 .c{flex:1;min-width:0;display:flex;flex-direction:column;gap:5mm}.a4 .e{font-size:23pt}.a4 .z{font-size:22pt;}.a4 .y{font-size:14pt}.a4 .so{right:9mm}
.bia{background:#fff6e2;text-align:center}.bia.a5{display:flex;flex-direction:column;align-items:center;gap:2.5mm;padding-top:8mm}.bia .k{font:800 11pt 'Baloo 2';color:#b8141c}.bia .n{font:800 29pt/1.05 'Baloo 2';color:#e3262e}.bia .n.dai{font-size:24pt}.bia .zz{font:500 19pt 'Noto Sans CJK SC',Andika}.bia .t{border:1mm solid #ffc72c}.bia.a5 .t{width:122mm;height:122mm}.kh{position:relative;flex:none}.lg{position:absolute;left:4mm;top:4mm;width:15mm;background:#fff;border-radius:3mm;padding:1mm}
.ten{font:400 12pt Andika;display:flex;gap:3mm;align-items:flex-end;width:110mm;margin-top:auto;margin-bottom:9mm}.ten i{flex:1;border-bottom:.35mm solid #666;height:6mm}
.bia.a4 .c{align-items:center;text-align:center;gap:4mm}.bia.a4 .n{font-size:38pt}.bia.a4 .n.dai{font-size:31pt}.bia.a4 .zz{font-size:25pt}.bia.a4 .ten{width:80mm;margin:12mm 0 0}.bia.a4 .lg{width:19mm}
.sau{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:5mm;text-align:center;background:#fff6e2}.sau svg{width:46mm;height:46mm}.sau .n{font:800 20pt/1.1 'Baloo 2';color:#e3262e}.sau .zz{font:500 15pt 'Noto Sans CJK SC',Andika}.sau .k{font:700 12pt 'Baloo 2','Noto Sans CJK SC'}.trang{background:#fff}.w{white-space:nowrap}'''
def cong(s):
    o_='';m=False
    for ch in s:
        if ch=='"': m=not m;o_+='“' if m else '”'
        else:o_+=ch
    return o_.replace("'",'’').replace("“’","“‘").replace(" ’It’s"," ‘It’s")
def chu(s,big):
    s=cong(s)
    if big: s=re.sub(r'(?<=[.!?。！？”])\s*(?=[^\s.!?。！？”])','\n',s) if not re.search('_',s) else re.sub(r'(?<=[.!?。！？])\s*(?=[^\s.!?。！？”])','\n',s)
    return E(s).replace('\n','<br>').replace('___','<span style="display:inline-block;width:2.6em;border-bottom:.4mm solid #333"></span>').replace('&quot;','"')
def tu(h):
    """giữ nguyên từ tiếng Trung và dấu câu đi liền, chỉ xuống dòng giữa hai từ"""
    import jieba,logging;jieba.setLogLevel(logging.ERROR);o=[]
    for m in re.split(r'(<[^>]+>|&[a-z]+;)',h):
        if m[:1] in '<&' and m: o.append((m,0));continue
        for t in jieba.cut(m):
            if o and o[-1][1] and (re.match(r'^[，。！？：；、…”’\s]+$',t) or re.search(r'[“‘]$',o[-1][0])): o[-1]=(o[-1][0]+t,1)
            else: o.append((t,1))
    return ''.join(f'<span class="w">{t}</span><wbr>' if w else t for t,w in o)
def sach(k,b):
    A=[]
    for n in range(1,len(b['p'])+1): f=f'i/{k}-{n:02}.jpg';anh(k,n,b).save(f'{RA}/{f}',quality=90);A.append(f)
    anh(k,them.BIA[k],b,False).save(f'{RA}/i/{k}-bia.jpg',quality=90)
    big=b['big'];kho='a4' if big else 'a5';dai=' dai' if len(b['en'])>17 else ''
    im=f'<div class="kh"><img class="t" src="i/{k}-bia.jpg"><img class="lg" src="logo.png"></div>'
    n=f'<div class="k">ANH – TRUNG – KIDS · CANOPY<br>{b["nhan"]} · {"Big book" if big else "Reader"}</div><div class="n{dai}">{E(cong(b["en"]))}</div><div class="zz">{tu(E(b["zh"]))}</div><div class="y">{E(b["tpy"])}</div>';t='<div class="ten">My name: <i></i></div>'
    P=[f'<div class="p bia {kho}">'+(f'{im}<div class="c">{n}{t}</div>' if big else n+im+t)+'</div>']
    for i,((e,z),y) in enumerate(zip(b['p'],b['py'])):
        P.append(f'<div class="p {kho}{" chan" if i%2 else ""}"><img class="t" src="{A[i]}"><div class="c"><div class="e">{chu(e,big)}</div><div><div class="z">{tu(chu(z,big))}</div><div class="y">{chu(y,False)}</div></div></div><div class="so">{i+1}</div></div>')
    qr=io.BytesIO();segno.make(LINK%b['so'],error='m').save(qr,kind='svg',xmldecl=False,svgns=True,border=2,dark='#2a1a1c',light='#ffffff',omitsize=True)
    P.append(f'<div class="p sau {kho}"><div class="n">{E(cong(b["en"]))}</div><div class="zz">{E(b["zh"])}</div>{qr.getvalue().decode()}<div class="k">Listen · 听一听</div></div>')
    return P,kho
def gap(src,ra):
    """A5 → A4 ngang hai mặt, gấp giữa: tờ i mặt trước (cuối, đầu), mặt sau (đầu, cuối)"""
    R=pypdf.PdfReader(src);n=len(R.pages);assert n%4==0,n;W=pypdf.PdfWriter();w,h=R.pages[0].mediabox.width,R.pages[0].mediabox.height
    for i in range(n//4):
        for a,b in((n-1-2*i,2*i),(2*i+1,n-2-2*i)):
            p=W.add_blank_page(2*w,h)
            for j,x in((0,a),(1,b)): p.merge_transformed_page(R.pages[x],pypdf.Transformation().translate(j*w,0))
    W.compress_identical_objects();W.write(ra)
def main(ds):
    from playwright.sync_api import sync_playwright
    Image.open(os.path.join(H,'..','truyen-web','ces-logo.webp')).save(RA+'/logo.png');T=tat()
    with sync_playwright() as p:
        br=p.chromium.launch();pg=br.new_page()
        for k in ds or list(T):
            b=T[k]
            if not all(os.path.exists(tep(k,n)) for n in range(1,len(b['p'])+(0 if b['big'] else 1))): print('chưa đủ tranh',k);continue
            P,kho=sach(k,b);w,c=('297mm','210mm') if kho=='a4' else('148mm','210mm')
            def ra(X,f):
                open(f'{RA}/_.html','w',encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>'+''.join(X));pg.goto('file://'+os.path.abspath(f'{RA}/_.html'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(250)
                tr=pg.evaluate("()=>[...document.querySelectorAll('.p')].map((p,i)=>{const r=p.getBoundingClientRect(),t=p.querySelector('.t')?.getBoundingClientRect(),a5=p.classList.contains('a5');return [...p.querySelectorAll('.e,.z,.y,.n,.ten')].some(x=>{const q=x.getBoundingClientRect();return q.bottom>r.bottom-(a5&&!p.classList.contains('bia')?18:8)||q.right>r.right-4||q.left<r.left||x.scrollWidth>x.clientWidth+2||(a5&&!p.classList.contains('bia')&&t&&q.top<t.bottom)})?i:-1}).filter(i=>i>=0)")
                pg.pdf(path=f,width=w,height=c,print_background=True);return tr
            tr=ra(P,f"{RA}/{b['tep']}.pdf")
            if kho=='a5': X='<div class="p a5 trang"></div>';ra([P[0],X]+P[1:-1]+[X,P[-1]],f'{RA}/_in.pdf');gap(f'{RA}/_in.pdf',f"{RA}/{b['tep']} (in).pdf")
            print(k,b['tep'],len(P),'trang','TRÀN '+str(tr) if tr else '',round(os.path.getsize(f"{RA}/{b['tep']}.pdf")/1e6,1),'MB',flush=True)
        br.close()
if __name__=='__main__': main(sys.argv[2:])
