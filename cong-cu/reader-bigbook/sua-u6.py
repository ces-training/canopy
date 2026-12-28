import cv2,numpy as np,runpy
S='/tmp/claude-0/s/250010202848/scratchpad/ve-sach/'
G=lambda k:cv2.imread(S+'o_goc/%s.png'%k);W=lambda k,i:cv2.imwrite(S+'o/%s.png'%k,i)
def cong(p0,p1,p2,p3,n=80):
    t=np.linspace(0,1,n)[:,None];return (1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t*t*np.array(p2)+t**3*np.array(p3)
def lam(k,P,cap,duoi,box):
    i=G(k);d=i.copy();x0,y0,x1,y1=box;hs=tuple(int(v) for v in np.median(i[box[3]-25:box[3]-8,x0+90:x0+150].reshape(-1,3),0))
    cm=np.zeros(i.shape[:2],np.uint8);cv2.fillPoly(cm,[np.array(cap,np.int32)],255);ref=cv2.GaussianBlur(i[60:74].mean(0)[None],(41,1),0)[0]
    for x in range(i.shape[1]):
        c=cm[:,x]>0
        if c.any(): d[c,x]=ref[x]
    n=6;crop=cv2.resize(d[y0:y1,x0:x1],None,fx=n,fy=n,interpolation=cv2.INTER_CUBIC);T=lambda p:((np.array(p)-[x0,y0])*n).astype(np.int32)
    C=cong(*P);cv2.fillPoly(crop,[np.vstack([T(C),T(duoi)])],hs,cv2.LINE_AA);cv2.polylines(crop,[T(C)],False,(24,14,40),int(4.2*n),cv2.LINE_AA)
    d[y0:y1,x0:x1]=cv2.resize(crop,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA);return d
d=lam('r2-05',[(320,176),(362,120),(472,112),(523,184)],[(306,138),(340,88),(430,84),(530,98),(536,130),(518,197),(512,200),(342,207),(334,200)],[(519,196),(512,215),(345,215),(330,190)],(290,80,560,222));W('r2-05',d)
e=lam('r2-06',[(384,161),(428,104),(538,96),(589,166)],[(368,123),(400,70),(498,66),(598,84),(604,116),(584,180),(578,184),(405,192),(397,186)],[(584,178),(576,200),(408,200),(394,176)],(350,62,625,206))
e[150:212,637:657]=G('r2-06')[212:274,637:657]
for x in range(657,712): e[150:278,x]=G('r2-06')[285:297,x].mean(0)
W('r2-06',e)
# bb-01: toà nhà xa: tô phẳng, mép gọn
z=G('bb-01');m=z.copy();mau=z[630,690].copy();z[528:616,645:716]=mau;z[505:530,645:716]=np.where(np.abs(z[505:530,645:716].astype(int)-mau).sum(2,keepdims=True)<90,z[500:501,650:651],z[505:530,645:716]);W('bb-01',z)
a=cv2.imread(S+'o/bb-09.png')
def c(k,b): i=cv2.imread(S+'o/%s.png'%k)[b[1]:b[3],b[0]:b[2]];return cv2.resize(i,(600,600))
cv2.imwrite(S+'sua.jpg',np.vstack([np.hstack([c('r2-05',(200,40,600,440)),c('r2-06',(330,30,730,430))]),np.hstack([c('bb-01',(400,350,800,750)),c('bb-09',(0,200,400,600))])]))
def vet(k,ds):
    i=cv2.imread(S+'o/%s.png'%k);hs=tuple(int(v) for v in i[210,(450 if k=='r2-05' else 480)]) if k=='r2-05' else tuple(int(v) for v in i[198,470])
    for a,b,t in ds: cv2.line(i,a,b,hs,t,cv2.LINE_AA)
    W(k,i)
vet('r2-05',[((330,188),(340,208),7),((519,190),(515,200),6)]);vet('r2-06',[((395,174),(405,196),7),((585,174),(579,188),6)])
i=cv2.imread(S+'o/bb-09.png');xanh=tuple(int(v) for v in np.median(i[330:440,70:120].reshape(-1,3),0));cv2.line(i,(27,309),(71,452),xanh,15,cv2.LINE_AA);W('bb-09',i)
i=cv2.imread(S+'o/bb-01.png');x=i[505:530,645:716];x[:]=i[498:499,600:601];W('bb-01',i)
cv2.imwrite(S+'sua.jpg',np.vstack([np.hstack([c('r2-05',(200,40,600,440)),c('r2-06',(330,30,730,430))]),np.hstack([c('bb-01',(400,350,800,750)),c('bb-09',(0,290,260,550))])]))
i=cv2.imread(S+'o/bb-09.png');cv2.line(i,(24,300),(71,448),xanh,24,cv2.LINE_AA)
b=i[440:520,72:108].astype(int);m=(b[...,2]>120)&(b[...,2]-b[...,0]>55)&(b[...,2]<215)&(b[...,1]<150);k=cv2.dilate((m*255).astype(np.uint8),np.ones((2,2)))>0
g=b.copy();g[k]=[238,240,244];i[440:520,72:108]=g.astype(np.uint8)
W('bb-09',i);vet('r2-06',[((388,166),(396,182),6)])
cv2.imwrite(S+'sua.jpg',np.hstack([c('bb-09',(0,290,260,550)),c('r2-06',(330,30,730,430))]))
# r1-07: thêm con vịt thứ ba, chép con bên trái, thu nhỏ, lật, đặt phía sau
i=G('r1-07');b=i[590:960,30:350];h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);xanh_=((h[...,0]>28)&(h[...,0]<75)&(h[...,1]>70)).astype(np.uint8)
m=1-xanh_;n_,lb,st,_=cv2.connectedComponentsWithStats(m,connectivity=4);j=1+np.argmax(st[1:,4]);m=(lb==j).astype(np.uint8)
s=.62;b2=cv2.flip(cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),1);m2=cv2.flip(cv2.GaussianBlur(cv2.resize(m.astype(np.float32),None,fx=s,fy=s,interpolation=cv2.INTER_AREA),(3,3),0),1)[...,None]
y,x=560,690
H_,W_=b2.shape[:2];r=i.copy();r[y-0:y+H_,x:x+W_]=(b2*m2+r[y:y+H_,x:x+W_]*(1-m2)).astype(np.uint8)
# giữ con vịt to bên phải ở phía trước
f=i[590:960,660:1000];hf=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);mf=1-((hf[...,0]>28)&(hf[...,0]<75)&(hf[...,1]>70)).astype(np.uint8);n_,lb,st,_=cv2.connectedComponentsWithStats(mf,connectivity=4);j=1+np.argmax(st[1:,4]);mf=cv2.dilate((lb==j).astype(np.uint8),np.ones((3,3)))[...,None]
r[590:960,660:1000]=np.where(mf>0,f,r[590:960,660:1000]);W('r1-07',r)
cv2.imwrite(S+'sua.jpg',np.hstack([cv2.resize(r,(700,700)),cv2.resize(cv2.imread(S+'o/r1-01.png')[500:1000,0:500],(700,700)),c('bb-09',(0,250,350,600)).repeat(1,0)[:600].copy() if 0 else cv2.resize(cv2.imread(S+'o/bb-09.png')[250:600,0:350],(700,700))]))

# chốt: r1-07 giữ hai con vịt; ông giữ que ngắn, chỉ xoá phần que dài
W('r1-07',G('r1-07'))
import subprocess
