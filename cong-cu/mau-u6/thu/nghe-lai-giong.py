"""Máy nghe lại mọi tệp giọng dùng trong 8 ngày, so với chữ hiện trên màn hình (Trung so theo pinyin không dấu)."""
import json,subprocess,re,numpy as np,sys
W=sys.argv[1];js='''const fs=require("fs");const SD={days:{}};for(let i=49;i<57;i++)SD.days[i]={};eval(fs.readFileSync(process.argv[1]+"/canopy-sach-data.js","utf8"));const T={};
const P=(t,l,a)=>{if(t&&a)T[a+"|"+l]=T[a+"|"+l]||t;if(t&&a&&T[a+"|"+l]!==t)T[a+"|"+l+"|"+t]=t};const di=x=>{if(Array.isArray(x))return x.forEach(di);if(!x||typeof x!="object")return;P(x.en,"en",x.a_en);P(x.zh,"zh",x.a_zh);if(x.t&&x.l)P(x.t,x.l,x.a);if(x.cau)P(x.cau,x.L,x.a);if(x.q&&x.a_q){P(x.q,x.L||"zh",x.a_q);P(x.a,x.L||"zh",x.a_a)}for(const k in x)di(x[k])};
for(let n=49;n<57;n++)SD.days[n].steps.forEach(di);console.log(JSON.stringify(T))'''
T=json.loads(subprocess.run(['node','-e',js,W],capture_output=True,text=True).stdout)
from faster_whisper import WhisperModel;from pypinyin import lazy_pinyin
M=WhisperModel('small',compute_type='int8')
import os
G='/home/claude/ces-training/canopy/'
def ch(l,s):
    if l=='zh': return re.sub(r'[^a-z]','',''.join(lazy_pinyin(re.sub(r'[A-Za-zÔôĐđ]+','',s))))
    return re.sub(r"[^a-z]",'',s.lower())
import difflib
n=0
for k,t in T.items():
    a,l=k.split('|')[:2];f=W+'/'+a if os.path.exists(W+'/'+a) else G+a
    if not os.path.exists(f): print('THIẾU TỆP',a,t);continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ar','16000','-ac','1','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    r=''.join(s.text for s in M.transcribe(x,language=l,initial_prompt=None)[0]);n+=1
    q=difflib.SequenceMatcher(None,ch(l,t),ch(l,r)).ratio()
    if q<.86: print(round(q,2),l,round(len(x)/16000,1),'s',t,'→',r,a[-22:],flush=True)
print('đã nghe',n)
