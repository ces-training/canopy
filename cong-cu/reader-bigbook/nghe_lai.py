# -*- coding: utf-8 -*-
"""Máy nghe lại mọi câu bằng Whisper chạy tại chỗ, 0 đồng: ghép câu thành khúc ≤ 26 giây, chép lời, so với sách (tiếng Trung so theo âm). python3 nghe_lai.py [khoá…]"""
import json,os,re,sys,difflib
import numpy as np
import giong_sach as g
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
F=g.W+'/nghe.json';R={}
if os.path.exists(F): R={k:v for k,v in json.load(open(F)).items() if 'ok' in v}
J=g.moi();m=WhisperModel('small',compute_type='int8',cpu_threads=2,local_files_only=True)
SO=dict(zip(map(str,range(21)),'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()))
SZ=dict(zip('0123456789','零一二三四五六七八九'))
def tu(l,s):
    if l=='en':
        s=s.lower().replace('’',"'").replace('bông','bong').replace('cuội','cuoi');s=re.sub(r'(\d+):00',r"\1 o'clock",s);s=re.sub(r'\b(\d+)\b',lambda x:SO.get(x[1],x[1]),s);s=re.sub(r'\b\d+(st|nd|rd|th)\b',lambda x:{'1st':'first','2nd':'second','3rd':'third','4th':'fourth','5th':'fifth','8th':'eighth'}.get(x[0],x[0]),s)
        return re.findall(r"[a-z']+",s.replace('mr ','mister ').replace('mom','mum'))
    s=re.sub(r'\b20\b|20(?!\d)','二十',s);s=re.sub(r'1(\d)',lambda x:'十'+('' if x[1]=='0' else SZ[x[1]]),s);s=re.sub(r'\d',lambda x:SZ[x[0]],s);return lazy_pinyin(''.join(re.findall('[一-鿿]',s)))
def chep(l,x):
    from scipy.signal import resample_poly
    s,_=m.transcribe(resample_poly(x,2,3).astype(np.float32),language=l,beam_size=3,condition_on_previous_text=False,initial_prompt='以下是普通话的句子。' if l=='zh' else 'Bông, Leo, Anna, Xiaomei, Mr Nam, Puppy.');return ''.join(y.text for y in s)
def loi(l,ks,n):
    A=[];C=[]
    for k in ks: w=tu(l,J[k]['t']);A+=w;C+=[k]*len(w)
    B=tu(l,n);bad={}
    for o,i,j,p,q in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if o!='equal':
            for k in set(C[i:j] or C[max(0,i-1):i+1]): bad.setdefault(k,[]).append((' '.join(A[i:j]),' '.join(B[p:q])))
    return bad
for l in('en','zh'):
    L=[k for k,j in J.items() if j['l']==l and os.path.exists(f'{g.W}/wav/{k}.wav') and (k in sys.argv[1:] or k not in R)];kh=[];d=0
    def lam():
        x=np.concatenate([np.concatenate([g.cat(g.doc(f'{g.W}/wav/{k}.wav')),g.im(.55)]) for k in kh]);n=chep(l,x);b=loi(l,kh,n)
        for k in kh: R[k]={'ok':k not in b,'l':b.get(k,[])}
        json.dump(R,open(F,'w'),ensure_ascii=False)
    for k in L:
        t=len(g.cat(g.doc(f'{g.W}/wav/{k}.wav')))/g.SR+.55
        if d+t>25 and kh: lam();kh=[];d=0
        kh.append(k);d+=t
    if kh: lam()
print('đã nghe',len(R),'nghi lệch',sum(not v['ok'] for v in R.values()))
