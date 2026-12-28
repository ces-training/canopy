# -*- coding: utf-8 -*-
"""Máy nghe lại file đã ghép, chép lời để so với sách.  python3 nghe_kiem.py u2r1 …"""
import sys,base64,json,re,difflib
import giong_sach as g
def mot(k):
    b=base64.b64encode(open(f'{g.W}/mp3/{k}.mp3','rb').read()).decode()
    r=g.goi('POST','models/gemini-3.1-flash-lite:generateContent',{'contents':[{'parts':[{'inlineData':{'mimeType':'audio/mp3','data':b}},{'text':'This picture book is read first in English, then in Mandarin Chinese. Transcribe every spoken word verbatim, English part in English, Chinese part in simplified Chinese characters. Do not translate or repeat. Output only the transcript.'}]}],'generationConfig':{'temperature':0}})
    t=g.tim(r,'text') or '';u=r.get('usageMetadata',{});json.dump(t,open(f'{g.W}/mp3/{k}.nghe.json','w'),ensure_ascii=False)
    D=g.doan(k,g.tat()[k]);E=' '.join(x for l,n,o in D if l=='en' for _,x in o);Z=''.join(x for l,n,o in D if l=='zh' for _,x in o)
    so={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','10':'ten','11':'eleven','12':'twelve'}
    we=lambda s:re.findall(r"[a-zàáâôũ']+",re.sub(r'\b(\d+)\b(st|nd|rd|th)?',lambda m:so.get(m[1],m[1]),re.sub(r'(\d+):00',r"\1 o'clock",s.lower())).replace('bông','bong').replace('cuội','cuoi'))
    wz=lambda s:re.findall('[一-鿿]',s)
    for ten,a,c in(('EN',we(E),we(t)),('ZH',wz(Z),wz(t))):
        L=[(' '.join(a[i:j]),' '.join(c[p:q])) for o,i,j,p,q in difflib.SequenceMatcher(None,a,c,autojunk=False).get_opcodes() if o!='equal'];print(k,ten,len(a),'khác',len(L),L[:14])
    print(u.get('promptTokenCount'),u.get('candidatesTokenCount'),flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]: mot(k)
