# -*- coding: utf-8 -*-
"""File nghe 42 quyển: cả quyển tiếng Anh rồi cả quyển tiếng Trung, mỗi nhân vật một giọng cố định (vai.txt). Khoá CHỈ đọc từ biến môi trường.
  python3 giong_sach.py dem | gui [n] | lay | kiem | thulai khoá… | ghep [quyển…]      Tạm ở $GS; mp3 ra $GS/mp3"""
import json,os,re,sys,hashlib,base64,subprocess,time,importlib.util as u
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from dulieu import tat
H=os.path.dirname(os.path.abspath(__file__));W=os.environ.get('GS','/tmp/claude-0/s/250010202848/scratchpad/giong-sach');os.makedirs(W+'/wav',exist_ok=True);os.makedirs(W+'/mp3',exist_ok=True)
a_=sys.argv;sys.argv=['x'];os.environ['GIONG_TAM']=W;sp=u.spec_from_file_location('tg',H+'/../day-online/thu-giong.py');tg=u.module_from_spec(sp);sp.loader.exec_module(tg);sys.argv=a_;goi,tim=tg.goi,tg.tim
LITE='gemini-3.8-flash-lite-tts';ZM='gemini-3.1-flash-tts-preview'
G={'B':('Leda',1),'L':('Fenrir',1),'A':('Laomedeia',1.15),'X':('Aoede',1.15),'M':('Despina',1),'D':('Charon',1),'G':('Rasalgethi',1),'N':('Vindemiatrix',1),'T':('Puck',1),'O':('Orus',1.07),
 'P':('Achird',1.15),'Z':('Iapetus',1.15),'C':('Umbriel',1),'W':('Callirrhoe',1),'Y':('Algenib',1),'S':('Alnilam',1),'R':('Pulcherrima',1),'J':('Gacrux',1),'H':('Despina',1)}
SPZ='用标准普通话给七岁的小朋友读绘本，像故事里的人物在说话，慢而清楚，声调准确。拉丁字母的人名按原语言读音。只朗读下面这一句，不要读出这段要求：\n'
V={l.split()[0].lower():{int(x.split(':')[0]):x.split(':')[1] for x in l.split()[1:]} for l in open(H+'/vai.txt',encoding='utf8') if l[0]!='#'}
def sach(t,l):
    t=re.sub(r'___','',t).replace('–',',')
    if l=='zh': t=t.replace('Xiaomei','小美').replace('Puppy','小狗').replace('Zzz','呼呼')
    else: t=t.replace('Zzz…','Zzzz.').replace('…','...')
    return re.sub(r'\s+',' ',t).strip()
def doan(k,b):
    """[(tiếng, trang, [(vai, lời)])]"""
    R=[]
    for l,i in(('en',0),('zh',1)):
        R.append((l,0,[('H',b[l])]))
        for n,p in enumerate(b['p'],1):
            t=p[i].replace('“','"').replace('”','"');c=list(V.get(k,{}).get(n,''));o=[]
            if b['big'] and n==len(b['p']):   # trang của con: chỉ đọc câu hỏi, bỏ phần chỗ trống
                t=' '.join(x for x in re.findall(r'[^.!?。！？]+[.!?。！？]+',t) if '_' not in x)
            for j,s in enumerate(t.split('"')):
                s=sach(s,l)
                if not re.search(r'\w',s): continue
                o.append((c.pop(0) if j%2 else 'H',re.sub(r'^[,，\s.。]+','',s) if j%2==0 else s))
            assert not c,(k,n,c);R.append((l,n,o))
        R.append((l,99,[('H','The end.' if l=='en' else '故事讲完了。')]))
    return R
NHOM=['B','L','A']
def viec(l,v,t):
    g=G[v][0] if not(l=='zh' and v=='H') else 'zh-cn-techagent-1'
    if l=='en' and v=='H': g='despina'
    m=ZM if l=='zh' and v!='H' else LITE
    return dict(key=f"{l}_{v}_{hashlib.md5((l+g+t).encode()).hexdigest()[:10]}",l=l,v=v,g=g,m=m,t=t)
def moi():
    J={}
    for k,b in tat().items():
        for l,n,o in doan(k,b):
            for v,t in o:
                for x in(NHOM if v=='K' else [v]): j=viec(l,x,t);J[j['key']]=j
    return J
def giay(l,t): return .35+.436*len(re.findall(r"[A-Za-zÀ-ỹ']+",t)) if l=='en' else .32+.3*(len(re.findall('[一-鿿]',t))+1.5*len(re.findall(r'[A-Za-zÀ-ỹ]+',t)))
def yc(j): return {'contents':[{'role':'user','parts':[{'text':(SPZ if j['m']==ZM else '')+j['t']}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':j['g']}}}}}
def ghi(b64,mime,f):
    b=base64.b64decode(b64)
    if b[:4]==b'RIFF': subprocess.run(['ffmpeg','-v','error','-y','-i','-','-ac','1','-ar','24000',f],input=b,check=True)
    else: subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar','24000','-ac','1','-i','-',f],input=b,check=True)
def gui(L,ten):
    P=W+'/lo.json';lo=json.load(open(P)) if os.path.exists(P) else {}
    for m in(LITE,ZM):
        X=[j for j in L if j['m']==m]
        for i in range(0,len(X),300):
            r=goi('POST',f'models/{m}:batchGenerateContent',{'batch':{'display_name':f'canopy-rb-{ten}-{i}','input_config':{'requests':{'requests':[{'request':yc(j),'metadata':{'key':j['key']}} for j in X[i:i+300]]}}}})
            lo[r['name']]=[j['key'] for j in X[i:i+300]];json.dump(lo,open(P,'w'));print(r['name'],m,len(X[i:i+300]),flush=True)
def lay():
    P=W+'/lo.json';lo=json.load(open(P));X=json.load(open(W+'/xong.json')) if os.path.exists(W+'/xong.json') else {}
    for n,ks in lo.items():
        if n in X: continue
        r=goi('GET',n);s=tim(r,'state');D=tim(r,'inlinedResponses');D=tim(D,'inlinedResponses') if isinstance(D,dict) else D;tk=ok=0
        for i,x in enumerate(D or []):
            d=tim(x,'inlineData');tk+=tim(x,'candidatesTokenCount') or 0;k=(x.get('metadata') or {}).get('key') or ks[i]
            if d: ghi(d['data'],d.get('mimeType',''),f'{W}/wav/{k}.wav');ok+=1
        if D: X[n]=tk;json.dump(X,open(W+'/xong.json','w'))
        print(s,ok,'/',len(ks),'token',tk,flush=True)
    print('tổng token tiếng',sum(X.values()))
SR=24000
def doc(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
def cat(x):
    """bỏ lặng hai đầu và đoạn ồn máy gắn ở cuối (0,16–0,2 giây, đứng rời sau lời)"""
    n=240;m=len(x)//n;e=20*np.log10(np.sqrt(np.mean(x[:m*n].reshape(m,n)**2,1))+1e-9);on=e>max(e.max()-38,-55);S=[];i=0
    while i<m:
        if on[i]:
            j=i
            while j<m and(on[j] or (j+9<m and on[j:j+9].any())): j+=1
            S.append((i,j));i=j
        else:i+=1
    while len(S)>1 and S[-1][1]-S[-1][0]<26 and S[-1][1]>=m-8 and S[-1][0]-S[-2][1]>5:   # mẩu ngắn sát đuôi tệp: chỉ bỏ khi rất ngắn hoặc rất nhỏ, kẻo mất chữ cuối (是！, 咚！, âm t của short)
        p,r=S[-1];h=e[p:r].max()-e.max()
        if r-p<=3 or h<-30 or(p-S[-2][1]>=20 and h<-22): S.pop()
        else: break
    if not S: return x
    y=x[max(0,S[0][0]*n-1200):min(len(x),S[-1][1]*n+1600)].copy();y[:200]*=np.linspace(0,1,200);y[-900:]*=np.linspace(1,0,900);return y
def loc(x,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ac','1','-ar',str(SR),'-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
def muc(x,g=.12): v=x[abs(x)>.02];y=x*(g/np.sqrt(np.mean(v**2))) if len(v) else x;p=abs(y).max();return y*(.93/p) if p>.93 else y
im=lambda s:np.zeros(int(s*SR),np.float32)
def not_(f,d,a=.16): t=np.arange(int(d*SR))/SR;return (a*np.exp(-t*4.2)*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.minimum(1,t/.004)).astype(np.float32)
def chuoi(F,b=.22):
    y=im(b*len(F)+1)
    for i,f in enumerate(F): z=not_(f,1);o=int(i*b*SR);y[o:o+len(z)]+=z[:len(y)-o]
    return y
MO,KET,LAT=chuoi([523.25,659.25,783.99]),chuoi([783.99,659.25,523.25]),not_(1318.5,.7,.09)
NHIP={'en':.47,'zh':.36}   # giây mỗi từ, mỗi chữ: nhanh hơn Seedling (0,63 / 0,46) một chút vì con 7–10 tuổi
def cau(l,v,t):
    x=cat(doc(f"{W}/wav/{viec(l,v,t)['key']}.wav"));p=G[v][1] if not(v=='H') else 1
    if p!=1: x=loc(x,f'rubberband=pitch={p}:pitchq=quality')
    n=len(re.findall(r"[A-Za-zÀ-ỹ']+",t)) if l=='en' else len(re.findall('[一-鿿]',t))+1.5*len(re.findall(r'[A-Za-zÀ-ỹ]+',t));m=.25+NHIP[l]*max(n,1)+.25*len(re.findall(r'[,，、]',t))+.35*max(0,len(re.findall(r'[.!?。！？]+',t))-1)
    r=float(np.clip(len(x)/SR/m,.85,1.12));return muc(loc(x,f'atempo={r:.3f}') if abs(r-1)>.02 else x)
def trang(l,o):
    s=[]
    for v,t in o:
        if v=='K':
            X=[cau(l,w,t) for w in NHOM];L0=len(X[0]);X=[X[0]]+[loc(x,f'atempo={np.clip(len(x)/L0,.7,1.4):.3f}') for x in X[1:]];y=im(max(map(len,X))/SR+.07)
            for i,x in enumerate(X): q=int(i*.03*SR);y[q:q+len(x)]+=x*.55
            y=muc(y)
        else: y=cau(l,v,t)
        s+=[im(.28)]*bool(s)+[y]
    return np.concatenate(s)
def ghep(k):
    b=tat()[k];q=[im(.4),MO*1.2,im(.3)];moc=[]
    for l,n,o in doan(k,b):
        if n==0 and l=='zh': q+=[MO*1.2,im(.3)]
        if 0<n<99: q+=[LAT,im(.05)]
        moc.append((l,n,round(sum(map(len,q))/SR,2)));q+=[trang(l,o),im(1.3 if n else 1.1)]
        if b['big'] and n==len(b['p']): q.append(im(3.5))   # chờ con tự nói câu của mình
    q+=[KET*1.2];x=np.concatenate(q);f=f'{W}/mp3/{k}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=11:linear=true,aresample=24000','-c:a','libmp3lame','-b:a','64k','-metadata','title='+b['en']+' · '+b['zh'],'-metadata','artist=CES · Anh – Trung – Kids · Canopy',f],input=x.astype(np.float32).tobytes(),check=True)
    json.dump(moc,open(f'{W}/mp3/{k}.json','w'));return k,round(len(x)/SR)
if __name__=='__main__':
    v,d=(sys.argv+[''])[1],sys.argv[2:];J=moi()
    if v=='dem':
        from collections import Counter
        for m in(LITE,ZM): X=[j for j in J.values() if j['m']==m];print(m,len(X),'câu',round(sum(giay(j['l'],j['t']) for j in X)),'giây')
        print(Counter((j['l'],j['v']) for j in J.values()));json.dump(J,open(W+'/viec.json','w'),ensure_ascii=False,indent=0)
    elif v=='gui': L=[j for j in J.values() if not os.path.exists(f"{W}/wav/{j['key']}.wav")];gui(L[:int(d[0])] if d else L,'a')
    elif v=='lay': lay()
    elif v=='thulai':
        for k in d: r=goi('POST',f"models/{J[k]['m']}:generateContent",yc(J[k]));z=tim(r,'inlineData');ghi(z['data'],z.get('mimeType',''),f'{W}/wav/{k}.wav');time.sleep(4)
    elif v=='kiem':
        for k,j in J.items():
            f=f'{W}/wav/{k}.wav'
            if not os.path.exists(f): print('thiếu',k,j['t'][:50]);continue
            x=cat(doc(f));t=len(x)/SR;e=giay(j['l'],j['t'])
            if t>2.1*e+1.1 or t<.42*e: print(k,'%.1f/%.1f giây'%(t,e),j['t'][:70])
    elif v=='ghep':
        with ThreadPoolExecutor(6) as ex: print(*ex.map(ghep,d or list(tat())))
