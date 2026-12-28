# -*- coding: utf-8 -*-
"""Dàn cả 42 quyển. 0 đồng.  python3 dan_ca.py <thư mục ra> [quyển…]
Reader từng trang A5 đúng thứ tự đọc (không xếp trang sẵn: chị mở ra thấy lung tung). Big book in A4 ngang từng trang."""
import os,re,sys,html,io
from PIL import Image,ImageDraw
import segno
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
    im=them.sua(f'{k}-{n:02}',im,nhan)
    if not b['big']: w,h=im.size;c=round(w*.008);im=im.crop((c,c,w-c,h-c))   # bỏ viền nhạt sát mép ô vẽ
    return im.resize((1010,1010),Image.LANCZOS)
CSS=open(os.path.join(WB,'wb.css'),encoding='utf-8').read().replace('url(fonts/','url(file://'+F).replace('@page{size:A4;margin:0}','')
for w_ in(400,600):
    for r_,u_ in(('latin',''),('latin-ext','unicode-range:U+0100-02AF,U+1E00-1EFF;'),('vietnamese','unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+1EA0-1EF9;')): CSS+=f"@font-face{{font-family:'Be Vietnam Pro';font-weight:{w_};{u_}src:url(file://{F}be-vietnam-pro-{r_}-{w_}-normal.woff2)}}"
CSS+='''*{box-sizing:border-box}body{margin:0}.p{position:relative;overflow:hidden;break-after:page;background:#fff;color:#2a1a1c}.p:last-child{break-after:auto}
.a5{width:148mm;height:210mm;padding:9.5mm 9.5mm 0;background:#fef8ec;color:#3a2a22}.a5 .t{width:129mm;height:129mm;border-radius:4.5mm;display:block}.e{font:700 18pt/1.28 Andika}.z{font:500 17pt/1.4 'Noto Sans CJK SC',Andika}.y{font:400 11pt/1.35 Andika;color:#6b5558}
.a5 .kh{width:129mm;height:129mm}.a5 .c{height:56mm;padding-top:5mm;text-align:center}.a5 .e{font:700 var(--fe,17pt)/1.24 Poppins,Andika;text-wrap:balance;min-height:calc(var(--le,1)*1.24em)}.a5 .c hr{width:37mm;border:0;border-top:.25mm solid #dcc9a8;margin:2.6mm auto 2.2mm}.y span{-webkit-text-stroke:0!important;font-family:inherit!important}.vi{font-family:'Be Vietnam Pro','Noto Sans CJK SC'!important}.a5 .y{font:400 11pt/1.35 Andika,'Noto Sans CJK SC';color:#85766c;text-wrap:balance}.a5 .z{font:700 var(--fz,16pt)/1.35 'Noto Sans CJK SC',Poppins;text-wrap:balance;margin-top:.8mm}.so{position:absolute;bottom:4mm;font:700 10pt Andika;color:#9b8689}.a5 .so{left:0;right:0;text-align:center;bottom:5mm;font:400 9pt Poppins;color:#85766c}
.a4{width:297mm;height:210mm;display:flex;gap:9mm;align-items:center;padding:7mm 9mm 7mm 7mm}.a4 .t{width:196mm;height:196mm;border-radius:5mm;flex:none}.a4 .c{flex:1;min-width:0;display:flex;flex-direction:column;gap:5mm}.a4 .e{font-size:23pt}.a4 .z{font-size:22pt;}.a4 .y{font-size:14pt}.a4 .so{right:9mm}
.bia{background:#fff6e2;text-align:center}.bia.a5{background:#fef8ec;padding-top:6mm}.bia.a5 .k{font:400 9.5pt/1 'Noto Sans CJK SC';color:#85766c;height:12.5mm;padding-top:4mm}.bia.a5 .n{font:700 27pt/1.12 Poppins;color:#3a2a22;margin-top:6mm;text-wrap:balance}.bia.a5 .n.dai{font-size:23pt}.bia.a5 .y{font-size:12pt;margin-top:2mm}.bia.a5 .zz{font:700 20pt/1.3 'Noto Sans CJK SC',Poppins;margin-top:.6mm}.bia.a5 .t{border:0}.kh{position:relative;flex:none}.lg{position:absolute;left:4mm;top:4mm;width:15mm;background:#fff;border-radius:3mm;padding:1mm}.a5 .lg{left:1.5mm;top:1.5mm;width:21mm;border-radius:2mm;padding:.8mm}
.ten{font:400 12pt Andika;display:flex;gap:3mm;align-items:flex-end;width:110mm;margin-top:auto;margin-bottom:9mm}.ten i{flex:1;border-bottom:.35mm solid #666;height:6mm}
.bia.a4 .c{align-items:center;text-align:center;gap:4mm}.bia.a4 .n{font-size:38pt}.bia.a4 .n.dai{font-size:31pt}.bia.a4 .zz{font-size:25pt}.bia.a4 .ten{width:80mm;margin:12mm 0 0}.bia.a4 .lg{width:19mm}
.sau{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:5mm;text-align:center;background:#fff6e2}.sau svg{width:46mm;height:46mm}.sau .n{font:800 20pt/1.1 'Baloo 2';color:#e3262e}.sau .zz{font:500 15pt 'Noto Sans CJK SC',Andika}.sau .k{font:700 12pt 'Baloo 2','Noto Sans CJK SC'}.sau.a5{background:#fef8ec;gap:0;justify-content:flex-start;padding-top:46mm}.sau.a5 .n{font:700 17pt/1.25 Poppins,'Noto Sans CJK SC';color:#3a2a22}.sau.a5 .y{margin-top:2mm}.sau.a5 .qr{margin:14mm 0 5mm;padding:3mm;border:.3mm solid #dcc9a8;border-radius:3mm;background:#fff}.sau.a5 .qr svg{display:block;width:36mm;height:36mm}.sau.a5 .lg{left:9.5mm;top:9.5mm}.sau.a5 .cuoi{position:absolute;bottom:14mm;left:0;right:0;font:400 9pt 'Noto Sans CJK SC';color:#85766c}.trang{background:#fff}.w{white-space:nowrap}'''
def cong(s):
    o_='';m=False
    for ch in s:
        if ch=='"': m=not m;o_+='“' if m else '”'
        else:o_+=ch
    return o_.replace("'",'’').replace("“’","“‘").replace(" ’It’s"," ‘It’s")
def chu(s,big):
    s=cong(s)
    if big: s=re.sub(r'(?<=[.!?。！？”])\s*(?=[^\s.!?。！？”])','\n',s) if not re.search('_',s) else re.sub(r'(?<=[.!?。！？])\s*(?=[^\s.!?。！？”])','\n',s)
    return E(s).replace('Cuội','<span style="font-family:Be Vietnam Pro,Poppins;-webkit-text-stroke:.28mm">Cuội</span>').replace('\n','<br>').replace('___','<span style="display:inline-block;width:2.6em;border-bottom:.4mm solid #333"></span>').replace('&quot;','"')
def tu(h):
    """giữ nguyên từ tiếng Trung và dấu câu đi liền, chỉ xuống dòng giữa hai từ"""
    import jieba,logging;jieba.setLogLevel(logging.ERROR);o=[]
    for m in re.split(r'(<[^>]+>|&[a-z]+;)',h):
        if m[:1] in '<&' and m: o.append((m,0));continue
        for t in jieba.cut(m):
            if o and o[-1][1] and (re.match(r'^[，。！？：；、…”’\s]+$',t) or re.search(r'[“‘]$',o[-1][0])): o[-1]=(o[-1][0]+t,1)
            else: o.append((t,1))
    return ''.join(f'<span class="w">{t}</span><wbr>' if w else t for t,w in o)
def doc_a5(k,b,A,dai):
    """reader: từng trang A5 đúng thứ tự đọc, cùng kiểu với reader Seedling chị Duyên đang in; nhà in tự ghim giữa"""
    lg='<img class="lg" src="logo.png">';ten=E(cong(b['en']))
    P=[f'<div class="p bia a5"><div class="k">Canopy &nbsp;•&nbsp; Reader &nbsp;•&nbsp; {b["nhan"]}</div><div class="kh"><img class="t" src="i/{k}-bia.jpg">{lg}</div><div class="n{dai}">{ten}</div><div class="y">{E(b["tpy"])}</div><div class="zz">{tu(E(b["zh"]))}</div></div>']
    for i,((e,z),y) in enumerate(zip(b['p'],b['py'])):
        P.append(f'<div class="p a5"><div class="kh"><img class="t" src="{A[i]}">{lg}</div><div class="c"><div class="e">{chu(e,False)}</div><hr><div class="y">{chu(y,False)}</div><div class="z">{tu(chu(z,False))}</div></div><div class="so">{i+1}</div></div>')
    P.append(f'<div class="p sau a5">{lg}<div class="n">{ten}<br>{E(b["zh"])}</div><div class="y">Canopy &nbsp;•&nbsp; Reader &nbsp;•&nbsp; {b["nhan"]}</div><div class="qr">{ma(b)}</div><div class="y vi">Quét mã để nghe truyện<br>Scan to listen &nbsp;•&nbsp; 扫码听故事</div><div class="cuoi vi">CES Việt Nam &nbsp;•&nbsp; Anh – Trung – Kids</div></div>')
    return P
def ma(b): q=io.BytesIO();segno.make(LINK%b['so'],error='m').save(q,kind='svg',xmldecl=False,svgns=True,border=2,dark='#2a1a1c',light='#ffffff',omitsize=True);return q.getvalue().decode()
def sach(k,b):
    A=[]
    for n in range(1,len(b['p'])+1): f=f'i/{k}-{n:02}.jpg';anh(k,n,b).save(f'{RA}/{f}',quality=90);A.append(f)
    anh(k,them.BIA[k],b,False).save(f'{RA}/i/{k}-bia.jpg',quality=90)
    big=b['big'];kho='a4' if big else 'a5';dai=' dai' if len(b['en'])>17 else ''
    im=f'<div class="kh"><img class="t" src="i/{k}-bia.jpg"><img class="lg" src="logo.png"></div>'
    n=f'<div class="k">ANH – TRUNG – KIDS · CANOPY<br>{b["nhan"]} · {"Big book" if big else "Reader"}</div><div class="n{dai}">{E(cong(b["en"]))}</div><div class="zz">{tu(E(b["zh"]))}</div><div class="y">{E(b["tpy"])}</div>';t='<div class="ten">My name: <i></i></div>'
    if not big: return doc_a5(k,b,A,dai),kho
    P=[f'<div class="p bia {kho}">'+(f'{im}<div class="c">{n}{t}</div>' if big else n+im+t)+'</div>']
    for i,((e,z),y) in enumerate(zip(b['p'],b['py'])):
        P.append(f'<div class="p {kho}{" chan" if i%2 else ""}"><img class="t" src="{A[i]}"><div class="c"><div class="e">{chu(e,big)}</div><div><div class="z">{tu(chu(z,big))}</div><div class="y">{chu(y,False)}</div></div></div><div class="so">{i+1}</div></div>')
    P.append(f'<div class="p sau {kho}"><div class="n">{E(cong(b["en"]))}</div><div class="zz">{E(b["zh"])}</div>{ma(b)}<div class="k">Listen · 听一听</div></div>')
    return P,kho
CO='''()=>{const R=document.documentElement.style,D=(c)=>Math.max(...[...document.querySelectorAll('.a5 .c '+c)].map(x=>Math.round(x.scrollHeight/parseFloat(getComputedStyle(x).lineHeight))));
let e=18.5,z=17.5;R.setProperty('--le',1);while(e>13){R.setProperty('--fe',e+'pt');if(D('.e')<=2)break;e-=.5}while(z>13){R.setProperty('--fz',z+'pt');if(D('.z')<=2)break;z-=.5}
const T=document.createElement('span');T.style.cssText='position:absolute;visibility:hidden;white-space:nowrap';
document.querySelectorAll('.a5 .c .e,.a5 .c .z,.a5 .c .y').forEach(x=>{const h=x.innerHTML.replaceAll('<span class="w">','').replaceAll('</span>','').replaceAll('<wbr>',''),re=/[.!?。！？…][”’]*(?=\\s*[^\\s.!?。！？…”’])/g,W=x.clientWidth;x.appendChild(T);
 const D=t=>{T.innerHTML=t;return T.getBoundingClientRect().width};let m,best=null;
 if(D(h)>W) while(m=re.exec(h)){const c=m.index+m[0].length,A=h.slice(0,c),B=h.slice(c).trim();if(/^(says|asks|say )/.test(B)||(/”/.test(m[0])&&/^[^“]{0,14}(说|问|shuō|wèn)/.test(B)))continue;
  const v=Math.max(D(A),D(B));if(v<=W&&(!best||v<best[0]))best=[v,A+'<br>'+B]}
 T.remove();if(best)x.innerHTML=best[1]});window.CO=[e,z]}'''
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
                if kho=='a5': pg.evaluate(CO)
                tr=pg.evaluate("()=>[...document.querySelectorAll('.p')].map((p,i)=>{const r=p.getBoundingClientRect(),t=p.querySelector('.t')?.getBoundingClientRect(),a5=p.classList.contains('a5');return [...p.querySelectorAll('.e,.z,.y,.n,.ten')].some(x=>{const q=x.getBoundingClientRect();return q.bottom>r.bottom-(a5&&!p.classList.contains('bia')?18:8)||q.right>r.right-4||q.left<r.left||x.scrollWidth>x.clientWidth+2||(a5&&!p.classList.contains('bia')&&t&&q.top<t.bottom)})?i:-1}).filter(i=>i>=0)")
                pg.pdf(path=f,width=w,height=c,print_background=True);return tr
            tr=ra(P,f"{RA}/{b['tep']}.pdf")
            print(k,b['tep'],len(P),'trang','TRÀN '+str(tr) if tr else '',round(os.path.getsize(f"{RA}/{b['tep']}.pdf")/1e6,1),'MB',flush=True)
        br.close()
if __name__=='__main__': main(sys.argv[2:])
