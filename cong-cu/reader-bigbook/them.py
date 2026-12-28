# -*- coding: utf-8 -*-
"""Phần ghép, sửa bằng chương trình (chữ biển hiệu, đồng hồ, tờ lịch, nến, bánh, vịt con, xoá vết). 0 đồng. Toạ độ theo khung 1000×1000."""
import math,os
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
O=os.environ.get('SACH_VE','/tmp/claude-0/s/250010202848/scratchpad/ve-sach')+'/o/'
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','workbook','fonts')
NAU=(66,24,30)
THAY={'t10-05':'t10-04','u1bb-06':'u1bb-06~','u1bb-11':'u1bb-11~','u1bb-12':'u1bb-12~','u11bb-13':'u11bb-13~','t29-02':'t29-02~'}
BIA=dict(t01=5,u1r1=3,u1r2=4,u1bb=5,u2r1=3,u2r2=3,u2bb=1,u3r1=4,u3r2=2,u3bb=1,u4r1=6,u4r2=1,u4bb=1,t10=3,u5r1=4,u5r2=1,u5bb=1,u6r1=4,u6r2=1,u6bb=1,u7r1=1,u7r2=6,u7bb=3,u8r1=1,u8r2=2,u8bb=1,t19=1,u9r1=4,u9r2=2,u9bb=1,u10r1=1,u10r2=2,u10bb=2,u11r1=5,u11r2=2,u11bb=1,u12r1=2,u12r2=2,u12bb=1,t28=2,t29=1,t30=2)
def phong(c,ten=None):
    for f in ([ten] if ten else [])+['Baloo2-ExtraBold.ttf','baloo2.woff2']:
        for g in (os.path.join(F,f),'/usr/share/fonts/truetype/google-fonts/'+f):
            if os.path.exists(g) and g.endswith('ttf'): return ImageFont.truetype(g,c)
    return ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',c)
def k1(im): return im.convert('RGB').resize((1000,1000),Image.LANCZOS)
def xoa(*hop,toi=150):
    """xoá nét tối trong hộp rồi vá nền"""
    def f(im):
        a=np.array(k1(im));m=np.zeros(a.shape[:2],np.uint8)
        for x0,y0,x1,y1 in hop: m[y0:y1,x0:x1]=(a[y0:y1,x0:x1].min(2)<toi)*255
        m=cv2.dilate(m,np.ones((9,9)));return Image.fromarray(cv2.inpaint(a,m,5,cv2.INPAINT_TELEA))
    return f
def va(*hop):
    """vá trọn cả hộp bằng nền xung quanh"""
    def f(im):
        a=np.array(k1(im));m=np.zeros(a.shape[:2],np.uint8)
        for x0,y0,x1,y1 in hop: m[y0:y1,x0:x1]=255
        return Image.fromarray(cv2.inpaint(a,m,7,cv2.INPAINT_TELEA))
    return f
def noi(*F_): 
    def f(im):
        for g in F_: im=g(im)
        return im
    return f
def chu(dong,q,co=92,mau=(200,36,46),nghieng=0,tyle=(1000,1300)):
    """viết chữ lên biển: q = 4 góc trên trái, trên phải, dưới phải, dưới trái"""
    def f(im):
        w,h=tyle;L=Image.new('RGBA',(w,h),(0,0,0,0));D=ImageDraw.Draw(L);c=phong(co*2);H=len(dong)*co*2*1.02;y=(h-H)/2
        for s in dong: D.text((w/2,y+co),s,font=c,fill=mau+(255,),anchor='mm');y+=co*2*1.02
        a=np.array(k1(im)).astype(np.float32);M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(q));z=cv2.warpPerspective(np.array(L),M,(1000,1000),flags=cv2.INTER_AREA).astype(np.float32);al=z[...,3:]/255
        return Image.fromarray((a*(1-al)+z[...,:3]*al).clip(0,255).astype(np.uint8))
    return f
def vat(k):
    im=Image.open(O+k+'.png').convert('RGB');a=np.array(im);m=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8);b=a.copy()
    for p in((3,3),(a.shape[1]-4,3),(3,a.shape[0]-4),(a.shape[1]-4,a.shape[0]-4)): cv2.floodFill(b,m,p,(0,0,0),(7,)*3,(7,)*3,4|cv2.FLOODFILL_FIXED_RANGE|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    al=255-m[1:-1,1:-1];al=cv2.erode(al,np.ones((3,3)));al=cv2.GaussianBlur(al,(3,3),0);z=Image.fromarray(np.dstack([a,al]),'RGBA');return z.crop(z.getchannel('A').point(lambda v:255*(v>40)).getbbox())
_V={}
def lay(k,cat_bong=None):
    if k not in _V:
        z=vat(k)
        if cat_bong: z=z.crop((0,0,z.width,int(z.height*cat_bong)));z=z.crop(z.getchannel('A').getbbox())
        _V[k]=z
    return _V[k]
def dan(z,cho,cao=None,rong=None,bong=False):
    """dán vật: cho = [(x giữa, y đáy)…]"""
    def f(im):
        im=k1(im).convert('RGBA');s=(cao/z().height) if cao else rong/z().width;t=z().resize((round(z().width*s),round(z().height*s)),Image.LANCZOS)
        for x,y in cho:
            if bong:
                L=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(L).ellipse([x-t.width*.42,y-t.height*.09,x+t.width*.42,y+t.height*.05],fill=(60,30,20,60));im.alpha_composite(L)
            im.alpha_composite(t,(round(x-t.width/2),round(y-t.height)))
        return im.convert('RGB')
    return f
def mat_dongho(gio,phut,r,mat=None,vien=(214,52,60),so=True):
    """đồng hồ tròn; mat: 'ngu' | 'cuoi' | None"""
    s=4;R=r*s;W=2*R+8*s;L=Image.new('RGBA',(W,W),(0,0,0,0));D=ImageDraw.Draw(L);c=W/2
    e=lambda q,**k:D.ellipse([c-q,c-q,c+q,c+q],**k)
    e(R,fill=NAU+(255,));e(R-r*.03*s,fill=vien+(255,));e(R*.83,fill=NAU+(255,));e(R*.80,fill=(255,253,247,255))
    for i in range(1,13):
        a=math.radians(i*30-90)
        if so: D.text((c+math.cos(a)*R*.64,c+math.sin(a)*R*.64),str(i),font=phong(int(R*.2)),fill=NAU+(255,),anchor='mm')
    if mat:
        for dx in(-1,1):
            x=c+dx*R*.24;y=c+R*.12;q=R*.10
            if mat=='ngu': D.arc([x-q,y-q,x+q,y+q],20,160,fill=NAU+(255,),width=int(R*.035))
            else: D.ellipse([x-q*.62,y-q*.8,x+q*.62,y+q*.8],fill=NAU+(255,));D.ellipse([x-q*.1,y-q*.55,x+q*.35,y-q*.1],fill='white')
            D.ellipse([x+dx*q*.4-q*.8,y+q*.9,x+dx*q*.4+q*.8,y+q*1.9],fill=(255,170,160,255))
        D.arc([c-R*.12,c+R*.2,c+R*.12,c+R*.38],20 if mat=='cuoi' else 200,160 if mat=='cuoi' else 340,fill=NAU+(255,),width=int(R*.035))
    for g,d,w in((phut*6,.52,.045),((gio%12+phut/60)*30,.34,.07)):
        a=math.radians(g-90);D.line([c,c,c+math.cos(a)*R*d,c+math.sin(a)*R*d],fill=NAU+(255,),width=int(R*w*1.4));x,y=c+math.cos(a)*R*d,c+math.sin(a)*R*d;q=R*w*.7;D.ellipse([x-q,y-q,x+q,y+q],fill=NAU+(255,))
    e(R*.06,fill=vien+(255,),outline=NAU+(255,),width=3*s);return L.resize((W//s,W//s),Image.LANCZOS)
def dongho(x,y,r,gio,phut=0,mat=None,vien=(214,52,60)):
    def f(im): im=k1(im).convert('RGBA');z=mat_dongho(gio,phut,r,mat,vien);im.alpha_composite(z,(round(x-z.width/2),round(y-z.height/2)));return im.convert('RGB')
    return f
def goc_gio(gio,phut=0,x=112,y=112):
    def f(im):
        im=k1(im).convert('RGBA');L=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(L).ellipse([x-104,y-104,x+104,y+104],fill=(255,255,255,235));im.alpha_composite(L);return dongho(x,y,96,gio,phut,vien=(36,128,196))(im)
    return f
def lich(dau,so,x=26,y=26,w=176,h=186):
    def f(im):
        s=4;L=Image.new('RGBA',((w+8)*s,(h+8)*s),(0,0,0,0));D=ImageDraw.Draw(L);b=lambda q,**k:D.rounded_rectangle([v*s for v in q],14*s,**k)
        b((2,2,w+2,h+2),fill='white',outline=NAU+(255,),width=5*s);b((2,2,w+2,58),fill=(214,52,60,255),outline=NAU+(255,),width=5*s);D.rectangle([5*s,46*s,(w-1)*s,56*s],fill=(214,52,60,255));D.line([2*s,58*s,(w+2)*s,58*s],fill=NAU+(255,),width=4*s)
        c=34
        while phong(c*s).getlength(dau)>(w-20)*s: c-=1
        D.text(((w/2+2)*s,31*s),dau,font=phong(c*s),fill='white',anchor='mm');c=88
        while phong(c*s).getlength(so)>(w-24)*s: c-=2
        D.text(((w/2+2)*s,122*s),so,font=phong(c*s),fill=NAU+(255,),anchor='mm');im=k1(im).convert('RGBA');im.alpha_composite(L.resize((w+8,h+8),Image.LANCZOS),(x,y));return im.convert('RGB')
    return f
def viet(x,y,t,c,mau):
    def f(im): im=k1(im);ImageDraw.Draw(im).text((x,y),t,font=phong(c),fill=mau,anchor='mm');return im
    return f
def bo_duoi(im):
    im=k1(im);a=np.array(im);D=ImageDraw.Draw(im);D.polygon([(818,794),(912,794),(912,918),(709,918)],fill=tuple(int(v) for v in np.median(a[920:940,730:800].reshape(-1,3),0)));D.line([(818,794),(709,918)],fill=NAU,width=5);return im
def bay_banh(im):
    """bỏ hai cái bánh thừa ở hàng trước, còn đúng bảy"""
    im=k1(im);g=im.copy();a=np.array(im);c=tuple(int(v) for v in np.median(a[735:760,470:560].reshape(-1,3),0));D=ImageDraw.Draw(im)
    D.polygon([(108,700),(125,683),(166,683),(166,718),(225,726),(228,800),(62,800),(62,756),(88,738),(96,700)],fill=c)
    D.polygon([(797,726),(853,718),(853,683),(890,683),(906,690),(921,712),(955,752),(955,800),(797,800)],fill=c)
    for h,d in(((430,684,461,730),-295),((430,708,502,730),-295),((556,684,588,730),299),((520,708,588,730),299)): im.paste(g.crop(h),(h[0]+d,h[1]))
    return im
def cua_trong(im):
    a=np.array(k1(im));h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);m=np.zeros(a.shape[:2],np.uint8);z=((h[...,0]>98)&(h[...,0]<135)&(h[...,1]>40));m[120:800,660:992]=z[120:800,660:992]*255;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)))
    al=cv2.GaussianBlur(m,(3,3),0)[...,None]/255.;y=np.linspace(0,1,1000)[:,None,None];n=np.where(y<.66,np.array([[[250,226,190]]]),np.array([[[214,170,130]]]));return Image.fromarray((a*(1-al)+n*al).astype(np.uint8))
def doi_mau(hop,h0,h1,mau,smin=60,v=1.0):
    """đổi màu vùng áo: hue cũ h0..h1 (OpenCV) sang mau=(hue,sat)"""
    def f(im):
        a=np.array(k1(im));h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int);z=np.zeros(a.shape[:2],bool)
        for x0,y0,x1,y1 in(hop if isinstance(hop[0],tuple) else [hop]): z[y0:y1,x0:x1]=True
        m=(h[...,0]>=h0)&(h[...,0]<=h1)&(h[...,1]>smin)&(h[...,2]>70)&z;q=h.copy();q[...,0]=mau[0];q[...,1]=np.clip(h[...,1]*mau[1],0,255);q[...,2]=np.clip(h[...,2]*v,0,255)
        al=cv2.GaussianBlur(m.astype(np.float32),(3,3),0)[...,None];return Image.fromarray((a*(1-al)+cv2.cvtColor(q.astype(np.uint8),cv2.COLOR_HSV2RGB)*al).astype(np.uint8))
    return f
def bot_do(x0,y0,x1,y1):
    def f(im):
        a=np.array(k1(im)).astype(np.float32);R,Gx,B=a[...,0],a[...,1],a[...,2];w=np.clip((R-Gx-62)/50,0,1)*(R>150);m=np.zeros(w.shape,np.float32);m[y0:y1,x0:x1]=w[y0:y1,x0:x1];m=cv2.GaussianBlur(m,(3,3),0)[...,None]*.62
        return Image.fromarray((a*(1-m)+np.float32([254,186,160])*m).astype(np.uint8))
    return f
def bung_trang(im):
    a=np.array(k1(im));h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);m=np.zeros(a.shape[:2],np.uint8);cv2.ellipse(m,(547,612),(84,74),0,0,360,255,-1);z=(h[...,1]>40)&(h[...,2]>200);m=((m>0)&z).astype(np.uint8)*255;m=cv2.dilate(m,np.ones((5,5)));m[cv2.dilate((h[...,2]<175).astype(np.uint8),np.ones((9,9)))>0]=0;al=cv2.GaussianBlur(m,(5,5),0)[...,None]/255.
    return Image.fromarray((a*(1-al)+np.float32([254,241,231])*al).astype(np.uint8))
def meo_nau(im):
    im=k1(im);c=im.crop((228,808,384,930));a=np.array(c);m=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8);b=a.copy()
    for p in [(x,y) for x in range(0,a.shape[1],6) for y in(0,a.shape[0]-1)]+[(x,y) for y in range(0,a.shape[0],6) for x in(0,a.shape[1]-1)]:
        if a[p[1],p[0]].min()>175: cv2.floodFill(b,m,p,(0,0,0),(34,)*3,(34,)*3,4|cv2.FLOODFILL_FIXED_RANGE|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    al=(255-m[1:-1,1:-1]);al[:,152:]=0;n,l,s,_=cv2.connectedComponentsWithStats((al>0).astype(np.uint8));t=1+int(np.argmax(s[1:,4]));al=((l==t)*255).astype(np.uint8);col=(a.astype(np.float32)*np.float32([.72,.52,.36])).astype(np.uint8);z=Image.fromarray(np.dstack([col,al]),'RGBA').transpose(Image.FLIP_LEFT_RIGHT)
    im=im.convert('RGBA');im.alpha_composite(z,(396,842));return im.convert('RGB')
def che_la(ds):
    def f(im):
        s=3;im=k1(im).convert('RGBA');L=Image.new('RGBA',(1000*s,1000*s),(0,0,0,0));D=ImageDraw.Draw(L)
        for x,y,g,d,r,mau in ds:
            t=math.radians(g);u=(math.cos(t),math.sin(t));v=(-u[1],u[0]);P=[]
            for i in range(41): q=i/40;w=math.sin(math.pi*q**.8)*r/2;P.append((x+u[0]*d*q+v[0]*w,y+u[1]*d*q+v[1]*w))
            for i in range(40,-1,-1): q=i/40;w=-math.sin(math.pi*q**.8)*r/2;P.append((x+u[0]*d*q+v[0]*w,y+u[1]*d*q+v[1]*w))
            P=[(a*s,b*s) for a,b in P];D.polygon(P,fill=mau+(255,));D.line(P+P[:1],fill=NAU+(255,),width=4*s,joint='curve');D.line([(x*s,y*s),((x+u[0]*d*.8)*s,(y+u[1]*d*.8)*s)],fill=NAU+(255,),width=3*s)
        im.alpha_composite(L.resize((1000,1000),Image.LANCZOS));return im.convert('RGB')
    return f
def cun_nau(im):
    a=np.array(k1(im));h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);m=np.zeros(a.shape[:2],bool);m[768:990,455:725]=True;z=m&(h[...,2]>165)&(((h[...,0]>=13)&(h[...,0]<=26)&(h[...,1]>95))|((h[...,0]>=6)&(h[...,0]<=26)&(h[...,1]>158)));b=a.astype(np.float32);t=np.float32([226,178,122])*(.55+.45*b.max(2)[...,None]/245);al=cv2.GaussianBlur(z.astype(np.float32),(3,3),0)[...,None];return Image.fromarray((b*(1-al)+t*al).clip(0,255).astype(np.uint8))
def dem_cua(im):
    a=np.array(k1(im));h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);m=np.zeros(a.shape[:2],bool);m[128:640,704:900]=True;z=(m&(h[...,0]>=35)&(h[...,0]<=125)&(h[...,1]>25)&(h[...,2]>90)).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(z);k=np.zeros_like(z)
    for i in range(1,n):
        if s[i,4]>400: k[l==i]=1
    k=cv2.dilate(k,np.ones((3,3)));al=cv2.GaussianBlur(k.astype(np.float32),(3,3),0)[...,None];b=a.astype(np.float32);return Image.fromarray((b*(1-al)+(b*np.float32([.16,.2,.42])+np.float32([6,10,28]))*al).clip(0,255).astype(np.uint8))
nen=lambda:lay('vat-nen',.93);cheo=lambda:lay('vat-cheo');vit=lambda:lay('vat-vit',.945)
def hang(n,x0,dx,ys,lech=0): return [(x0+i%5*dx+(lech if i//5%2 else 0),ys[i//5]) for i in range(n)]
nenhang=lambda n:[(292+i%5*92+(i//5)*(28 if n==15 else 21),(630 if n==15 else 618)+i//5*(34 if n==15 else 27)) for i in range(n)]
B1=[(656,512),(887,515),(859,845),(629,832)];B4=[(420,467),(626,466),(645,826),(425,830)];B6=[(415,500),(610,500),(655,788),(426,793)];B12=[(80,489),(257,484),(290,730),(98,745)]
CAKE=['Cake','for you','tomorrow!']
SUA={'u1r1-01':bay_banh,'u1r1-02':cua_trong,'t01-10':xoa((575,140,625,215)),'u3r2-12':xoa((580,195,628,270)),'u1bb-12':xoa((500,440,590,505)),'u1bb-11':bo_duoi,
'u12r2-06':va((502,850,542,886)),'u4r2-06':va((955,960,995,995)),'u4r2-08':va((955,960,995,995)),
'u2r1-01':chu(CAKE,B1,78),'u2r1-04':chu(CAKE,B4,72),'u2r1-06':chu(CAKE,B6,74),'u2r1-12':chu(['Cake for','everyone','today!'],B12,80),
'u2r1-10':noi(chu(['Yesterday:','the 3rd'],[(150,360),(490,428),(490,870),(160,810)],70,NAU,tyle=(1000,1150)),chu(['Now:','the 4th'],[(510,428),(845,360),(840,810),(510,870)],84,tyle=(1000,1150))),
't10-04':dan(nen,nenhang(15),cao=118),'t10-05':dan(nen,nenhang(20),cao=112),
'u12bb-07':dan(cheo,hang(20,506,88,[148,222,296,370]),rong=80),'t28-12':dan(vit,[(385,832)]+hang(10,395,118,[912,995],30),cao=84,bong=True),
'u1r2-01':dongho(330,300,165,12,0,'ngu'),'u1r2-03':dongho(300,300,165,12,0,'ngu'),'u1r2-05':dongho(300,300,165,12,0,'ngu'),'u1r2-09':dongho(300,300,165,12,0,'ngu'),'u1r2-11':dongho(515,650,105,12,0,'ngu'),
'u8bb-10':doi_mau((0,0,1000,1000),70,98,(107,.45),50,1.75),'u9r2-06':bung_trang,'u5r1-11':meo_nau,'u12bb-13':cun_nau,'u4r1-09':dem_cua,'u10bb-12':doi_mau((60,620,320,830),72,98,(107,.42),45,1.8),
'u8bb-06':che_la([(150,452,-38,120,60,(76,140,66)),(290,352,150,140,62,(98,165,84)),(300,460,190,140,60,(76,140,66)),(170,345,42,125,58,(110,176,92))]),
't10-07':bot_do(120,130,480,400),'t10-10':bot_do(200,150,800,700)}
NHAN={'u2r1-02':lich('Today','1st',x=806),'u2r1-03':lich('Today','2nd',x=806),'u2r1-05':lich('Today','3rd',x=806),'u2r1-08':lich('Today','4th',x=806),'u2r2-01':lich('October','3',x=470),'u2r2-06':lich('December','4',x=215),
'u2bb-03':lich('December','4'),'u2bb-05':lich('June','8'),'u2bb-07':lich('March','1'),'u2bb-09':lich('January','2'),'u2bb-11':noi(viet(797,172,'October',44,'white'),viet(797,365,'5',190,NAU)),'u2bb-12':lich('October','5'),
'u3r1-01':goc_gio(7,x=560),'u3r1-11':goc_gio(8,x=898),**{f'u3r2-{n:02}':goc_gio(g,x=x) for n,g,x in((1,7,600),(2,8,898),(3,12,898),(4,4,310),(5,6,898),(7,9,320),(11,7,898))},**{f'u3bb-{n:02}':goc_gio(g) for n,g in{3:7,5:8,7:12,9:3,11:6}.items()},'u7bb-01':goc_gio(8),'u7r2-10':goc_gio(1,x=505)}
# reader có logo CES góc trên trái ở mọi trang nên đồng hồ, lịch đặt sang chỗ trống khác (x)
def sua(k,im,nhan=True):
    if k in SUA: im=SUA[k](im)
    if nhan and k in NHAN: im=NHAN[k](im)
    return im
