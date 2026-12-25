"""Tạo giọng mẫu cho hat_may.py từ giọng máy Kokoro. Chạy trong thư mục có kokoro-v1.0.int8.onnx, voices-v1.0.bin, sherpa-onnx-sense-voice…: python3 mau_giong.py zf_xiaoyi af_heart"""
import sys,json,numpy as np,pickle,re,glob
from kokoro_onnx import Kokoro
from misaki import zh as mzh
import sherpa_onnx,pyworld as pw,soundfile as sf
from scipy.signal import resample_poly
M='.';SR=24000;K=Kokoro(M+'/kokoro-v1.0.int8.onnx',M+'/voices-v1.0.bin');Z=mzh.ZHG2P()
D=glob.glob(M+'/sherpa-onnx-sense*/')[0];R=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D+'model.int8.onnx',tokens=D+'tokens.txt',language='zh',use_itn=False)
chu='我们一起唱歌，大家都很高兴，一起来吧';py='wo3 men5 yi4 qi3 chang4 ge1 da4 jia1 dou1 hen3 gao1 xing4 yi4 qi3 lai2 ba5'.split()
for v in sys.argv[1:]:
    r=Z(chu);r=r[0] if isinstance(r,tuple) else r
    a,_=K.create(r,voice=v,speed=.8,is_phonemes=True);a=a.astype(float);i=np.where(abs(a)>.01)[0];a=np.r_[np.zeros(4800),a[i[0]:i[-1]],np.zeros(4800)];a=a/abs(a).max()*.7
    s=R.create_stream();s.accept_waveform(16000,resample_poly(a,2,3).astype(np.float32));R.decode_stream(s);T=[(x,y) for x,y in zip(s.result.tokens,s.result.timestamps) if x not in '，。'];print(v,s.result.text,len(T),len(py),round(len(a)/SR,1))
    T=T[-len(py):];f,_=pw.harvest(a,SR,f0_floor=80,f0_ceil=600);m=[max(.2,y-.06) for _,y in T]+[len(a)/SR-.2]
    ph=['<SP>'];du=[m[0]];no=[0];ty=[1]
    for k,p in enumerate(py):
        x,y=m[k],m[k+1]; w=f[int(x/.005):int(y/.005)];nz=np.where(w>0)[0];z=y
        if len(nz) and (len(w)-nz[-1])*.005>.15 and k+1<len(py): z=x+nz[-1]*.005
        h=np.median(w[w>0]) if len(nz) else 200
        ph.append('zh_'+p);du.append(z-x);no.append(int(round(69+12*np.log2(h/440))));ty.append(2)
        if z<y:ph.append('<SP>');du.append(y-z);no.append(0);ty.append(1)
    ph.append('<SP>');du.append(.2);no.append(0);ty.append(1);print(no)
    sf.write(f'mau_{v}.wav',a,SR,subtype='FLOAT');json.dump(dict(phoneme=' '.join(ph),duration=' '.join(map(str,du)),note_pitch=' '.join(map(str,no)),note_type=' '.join(map(str,ty))),open(f'mau_{v}.json','w'))
