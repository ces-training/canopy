# -*- coding: utf-8 -*-
"""Vẽ tranh reader, big book Canopy. Tờ 4×4 cỡ 4K theo lô. Khoá CHỈ đọc từ biến môi trường GEMINI_API_KEY.
  python3 ve_sach.py dung canh-u6.txt   dựng lời lệnh + hai tờ mẫu cho từng tờ (0 đồng)
  python3 ve_sach.py mohinh             liệt kê mô hình vẽ mà khoá gọi được (0 đồng)
  python3 ve_sach.py gui u6r1 u6r2      gửi lô (tốn tiền, có trần TRAN)
  python3 ve_sach.py lay                lấy ảnh;   cat <tờ…>  cắt ô"""
import sys,os,re,json,base64,time,io
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','tranh-truyen'))
import ve as V
from PIL import Image,ImageDraw
LV=os.environ.get('SACH_VE','/tmp/claude-0/s/250010202848/scratchpad/ve-sach');os.makedirs(LV,exist_ok=True);V.LV=LV;V.N=4
MODEL=os.environ.get('MO_HINH','gemini-nano-banana-2.1');GIA={'gemini-nano-banana-2.1':.0567}.get(MODEL,.076);TRAN=float(os.environ.get('TRAN','0.20'))
NG={ # mô tả cố định, chèn nguyên văn vào từng ô
'BONG':"the light-skinned girl of about eight with a high dark brown ponytail tied with a red band, a short-sleeved red t-shirt with one big yellow star, blue jeans and red sneakers",
'MUM':"the light-skinned woman with long straight black hair in a coral-coloured dress",
'MUM_NURSE':"the light-skinned woman with black hair in a low bun, in a white nurse dress and a small white nurse cap",
'MUM_BARE':"the light-skinned woman with black hair in a low bun, in a white nurse dress, with nothing on her head",
'DAD_BARE':"the light-skinned man with short black hair and square glasses in a dark green shirt and navy trousers, with nothing on his head",
'DAD':"the light-skinned man with short black hair and square glasses in a dark green shirt and navy trousers",
'DAD_DRIVER':"the light-skinned man with short black hair and square glasses in a dark green shirt, navy trousers and a navy driver's cap",
'GRANDPA':"the old light-skinned man with short grey hair, no glasses and no beard, in a beige polo shirt and brown trousers",
'GRANDPA_FARMER':"the old light-skinned man with short grey hair, no glasses and no beard, in a beige polo shirt, brown trousers and a cone-shaped straw hat",
'CHEF':"the light-skinned man with short blond hair and a short blond beard in a white chef's jacket and a tall white chef's hat",
'NAM':"the young man with short black hair and no glasses in a light blue shirt and navy trousers",
'DENTIST':"the young light-skinned woman with long brown hair in a low ponytail, in a mint-green dentist dress",
'MUM_LUNG':"the woman with black hair in a low bun, in a white nurse dress and brown shoes, with nothing on her head",
'CHEF_LUNG':"the man with short blond hair, in a white chef's jacket and dark trousers, with nothing on his head",
'GRANDPA_LUNG':"the old man with short grey hair, in a beige polo shirt and brown trousers, with nothing on his head",
'DAD_LUNG':"the man with short black hair, in a dark green shirt and navy trousers, with nothing on his head",
'PUPPY':"the small light-brown puppy with dark brown floppy ears, one brown patch around one eye and a red collar with a gold tag",
'GIRL_BED':"a little girl of about five with short black hair and a fringe in a light yellow hospital gown",
'OLD_LADY':"one old woman with curly white hair in a pink cardigan"}
TEP={'BONG':'kids_bong','MUM':'fam_bong_me','DAD':'fam_bong_bo','GRANDPA':'fam_bong_ong','NAM':'cp/','CHEF':"leo",'PUPPY':'pets_cun_dung'}
goc=lambda k:f'{LV}/{k}.png' if k[:2]=='o/' else os.path.join(H,'..','tranh-truyen','goc','tr_%s-%s.webp'%(k.split('/')[0].replace('.','_'),k[-1]))
def doc(f):
    T={};k=None
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if l.startswith('@to '): _,_,k,m=l.split(' ',3);T[k]={'mau':m.split(':')[1].split(),'o':[]}
        elif l and l[0]!='#': a,b=l.split(' = ',1);T[k]['o'].append((a,b))
    return T
def nguoi(o): 
    s=[]
    for _,t in o:
        for x in re.findall(r'\{(\w+)\}',t):
            x=x.split('_')[0]
            if x in TEP and x not in s:s.append(x)
    return s
def to_nguoi(ds,ra):
    w=1600//len(ds);B=Image.new('RGB',(1600,620),'white')
    for i,n in enumerate(ds):
        G=os.path.join(H,'..','..','tai-nguyen')
        p=os.path.join(G,'cp/nhan-vat/thay_nam_a.webp') if n=='NAM' else os.path.join(G,'nhan-vat',{'CHEF':'fam_leo_bo'}.get(n,TEP[n])+'_a.webp')
        im=Image.open(p).convert('RGBA')
        if n=='CHEF': im=im.crop((0,0,im.width,int(im.height*.27)))
        im.thumbnail((w-14,(330 if n=='PUPPY' else 600)),Image.LANCZOS);B.paste(im,(i*w+(w-im.width)//2,610-im.height),im)
    B.save(ra,quality=92)
def to_canh(ks,ra):
    B=Image.new('RGB',(1536,1024),'white')
    for i,k in enumerate(ks): B.paste(Image.open(goc(k)).convert('RGB').resize((504,504),Image.LANCZOS),(i%3*512+4,i//3*512+4))
    B.save(ra,quality=92)
TA={'BONG':'the ponytail girl','MUM':'the woman with long black hair','DAD':'the man with square glasses','GRANDPA':'the old man','NAM':'the young teacher','CHEF':'the blond man with a beard (head only)','PUPPY':'the puppy'}
def lenh(t):
    o=t['o'];n=round(len(o)**.5);assert n*n==len(o) and n in(2,4),len(o);ds=nguoi(o)
    s=("A 4x4 grid of 16 separate children's picture-book illustrations on one square sheet, 4 rows and 4 columns, separated by thin plain white gutters, no borders and no frames, every panel a square of the same size. "
    "Two reference images are attached. Reference image one is the character sheet. From left to right it shows "+', '.join(TA[n] for n in ds)+". Copy their faces, hair, skin colour, body shape and clothes exactly. "
    "Reference image two shows six finished pictures from the same book series. Copy their drawing style exactly, the clean dark outline, the flat bright colours, the soft simple shading, the face style, the head size and the amount of background detail, and reuse their places. Do not copy their people into other panels. "
    "Every person and animal looks the same in all 16 panels. Draw exactly the people and animals named in the panel, each one once, and nobody else. The number at the end of each panel description is the exact total. "
    "Every person has two arms, two hands with five fingers and two legs. The puppy has four legs and one tail. Every duck has two wings and two legs. "
    "Every panel is one complete scene with a full background, seen from a medium distance, with the main characters large, whole and near the middle, and never cut by the edge of the panel. Read each panel description to the end and show its own action, its own objects and its own faces, even when two panels share a place. Eyes are open unless the panel says asleep. Panels that name the same place show the same room, the same furniture and the same colours. "
    "No text, no letters, no numbers, no speech bubbles, no question marks and no panel numbers anywhere. All signs, books, papers, boards and badges are blank. ")
    if n==2: s=s.replace('A 4x4 grid of 16','A 2x2 grid of 4').replace('4 rows and 4 columns','2 rows and 2 columns').replace('all 16 panels','all 4 panels')
    for i,(k,x) in enumerate(o):
        s+='Panel %d (row %d, column %d): %s '%(i+1,i//n+1,i%n+1,re.sub(r'\{(\w+)\}',lambda m:NG[m[1]],x))
    return re.sub(r'(\. )([a-z])',lambda m:m[1]+m[2].upper(),s).strip()
def dung(f):
    J={}
    for k,t in doc(f).items():
        L=lenh(t);open(f'{LV}/lenh-{k}.txt','w').write(L);to_nguoi(nguoi(t['o']),f'{LV}/nguoi-{k}.jpg');to_canh(t['mau'],f'{LV}/canh-{k}.jpg');J[k]={'o':[a for a,_ in t['o']]}
        loi=re.findall(r'"|\bcircle|\bring\b|highlight|quack|meow|\{',L)
        print(k,len(t['o']),'ô, người:',nguoi(t['o']),'dài',len(L),'từ dễ gây lỗi:',loi)
    p=f'{LV}/to.json';C=json.load(open(p)) if os.path.exists(p) else {};C.update(J);json.dump(C,open(p,'w'))
def so(): p=f'{H}/chi-tieu.json';return json.load(open(p)) if os.path.exists(p) else []
def gui(ds):
    co=os.environ.get('CO','4K');gia={('gemini-nano-banana-2.1','2K'):.0252,('gemini-3.1-flash-image','2K'):.05}.get((MODEL,co),GIA)
    if sum(x['usd_uoc_tinh'] for x in so())+gia*len(ds)>TRAN: sys.exit('Vượt trần chi, dừng')
    anh=lambda f:{'inlineData':{'mimeType':'image/jpeg','data':base64.b64encode(open(f,'rb').read()).decode()}}
    R=[{'request':{'contents':[{'role':'user','parts':[anh(f'{LV}/nguoi-{k}.jpg'),anh(f'{LV}/canh-{k}.jpg'),{'text':open(f'{LV}/lenh-{k}.txt').read()}]}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':'1:1','imageSize':co}}},'metadata':{'key':k}} for k in ds]
    r=V.goi('POST',f'models/{MODEL}:batchGenerateContent',{'batch':{'display_name':'canopy-sach-'+'-'.join(ds),'input_config':{'requests':{'requests':R}}}})
    json.dump(so()+[{'t':time.strftime('%d/%m %H:%M'),'viec':f'{MODEL} lô tờ '+' '.join(ds),'usd_uoc_tinh':round(gia*len(ds),4)}],open(f'{H}/chi-tieu.json','w'),ensure_ascii=False,indent=1)
    p=f'{LV}/lo.json';L=json.load(open(p)) if os.path.exists(p) else {};L[r['name']]=ds;json.dump(L,open(p,'w'));print(r['name'],ds)
if __name__=='__main__':
    v,d=(sys.argv+[''])[1],sys.argv[2:]
    if v=='dung': dung(d[0])
    elif v=='gui': gui(d)
    elif v=='lay': V.lay()
    elif v=='cat': V.to=lambda:json.load(open(f'{LV}/to.json'));V.cat(d)
    elif v=='mohinh': print([m['name'] for m in V.goi('GET','models?pageSize=1000')['models'] if 'image' in m['name'] or 'banana' in m['name']])
    else: print(__doc__)
