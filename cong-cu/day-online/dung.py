#!/usr/bin/env python3
"""Sinh day-online/tu-dien.js (pinyin, giọng có sẵn, nét chữ) và day-online/buoi.js (tên 60 buổi).
Chạy ở gốc kho canopy:  python3 -W ignore cong-cu/day-online/dung.py     (cần: node; pip install jieba pycccedict pypinyin)
Không gọi API, không tạo giọng mới: câu nào chưa có giọng thì web không hiện nút loa, cô đọc."""
import json, os, subprocess, sys, glob, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, 'cong-cu/day-online')
from pinyin_chuan import py
js = r'''
const fs=require('fs'),path=require('path');global.window={};
for(const f of fs.readdirSync('day-online/bai').sort())require(path.resolve('day-online/bai',f));
require(path.resolve('canopy-data.js'));require(path.resolve('quan-tri-lop/khung.js'));
const zh=new Set(),en=new Set(),ch=new Set();
const walk=(o,k)=>{if(Array.isArray(o)){if(k==='zh'&&Array.isArray(o[0])){o.forEach(t=>zh.add(t[0]));return}if(k==='n')return;if(k==='wz'){o.forEach(t=>zh.add(t));return}o.forEach(x=>walk(x,k==='zh'||k==='en'?'':k));return}
 if(o&&typeof o==='object'){for(const kk in o){if(kk==='n'&&typeof o[kk]==='object')continue;const v=o[kk];if(typeof v==='string'){if(/^zh2?$/.test(kk)&&v)zh.add(v);if(/^en2?$/.test(kk)&&v)en.add(v);if(kk==='ch')ch.add(v)}else walk(v,kk)}}};
walk(window.BAI,'');
const D='日 一 二 三 四 五 六 天'.split(' ');D.slice(1).forEach(x=>zh.add('星期'+x));'一 二 三 四 五 六 七 八 九 十 十一 十二'.split(' ').forEach(x=>{zh.add(x+'月');zh.add(x==='二'?'两点':x+'点')});
const extra=JSON.parse(process.argv[1]);extra.forEach(x=>zh.add(x));
const A=window.SD.aumap,au={};
const EX={};for(const k in A)EX[k]=A[k];
const m='January February March April May June July August September October November December Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(' ');m.forEach(x=>en.add(x));
'one two three four five six seven eight nine ten eleven twelve'.split(' ').forEach(x=>en.add(x+" o'clock"));
for(const x of zh)if(EX['zh:'+x])au['zh:'+x]=EX['zh:'+x];for(const x of en)if(EX['en:'+x])au['en:'+x]=EX['en:'+x];
console.log(JSON.stringify({zh:[...zh],en:[...en],ch:[...ch],au,k:window.KHUNG.sd.map(b=>[b.n,b.u,b.vai,b.t,b.days])}));
'''
EXTRA = ['星期', '大家都有一颗星！', '开心', '累', '饿', '很好', '我很开心！', '我很累。', '我很饿。', '我很好！', '看老师！', '大声说', '用手指回答', '写一写', '打字', '站起来', '找一找', '听一听', '看一看', '和朋友说一说', '我们说了', '次', '今天', '现在',
         '你好', '热身', '发现', '玩一玩', '故事', '写字', '我来说', '再见', '再看一看']
SO = '一 二 三 四 五 六 七 八 九 十 十一 十二'.split()
EXTRA += [f'今天星期{x}。' for x in '一二三四五六天'] + [f'现在是{x}月。' for x in SO] + [f"现在{'两' if x == '二' else x}点。" for x in SO]
r = json.loads(subprocess.check_output(['node', '-e', js, json.dumps(EXTRA, ensure_ascii=False)]))
SUA = json.load(open('cong-cu/day-online/pinyin-sua.json')) if os.path.exists('cong-cu/day-online/pinyin-sua.json') else {}
PY = {}
for z in r['zh']:
    p = SUA.get(z) or py(z, noi=True)
    # biến điệu 一 không áp dụng cho thứ, tháng (星期一, 一月); nối âm tiết đúng chính tả; viết hoa đầu câu
    p = re.sub(r"(?<=xīngqī)y[íì]", 'yī', p)
    if '一个月' not in z: p = re.sub(r'\by[íì] yuè', 'yīyuè', p)
    for a, b in (('yí yàng', 'yíyàng'), ('yì qǐ', 'yìqǐ'), ('láijiǎng', 'lái jiǎng'), ('chuángěi', 'chuán gěi'), ('yì diǎnr', 'yìdiǎnr'), ('dìyī', 'dì-yī'), ('xué rì', 'xuérì'), ('yuè fèn', 'yuèfèn'), ('hìbúshì', 'hì bu shì'), ('shìbúshì', 'shì bu shì'), (' ／ ', ' / '), ('…', '……')): p = p.replace(a, b)
    # chữ nhiều âm theo ngữ cảnh và cách viết liền
    for h, a_, b_ in (('弹', 'dàn', 'tán'), ('长高', 'cháng gāo', 'zhǎng gāo'), ('还给', 'huángěi', 'hái gěi'), ('白天鹅', "báitiān é", "bái tiān'é"), ('不好听的话', 'bù hǎo tīng dehuà', 'bù hǎotīng de huà'), ('好听的话', 'dehuà', 'de huà'), ('大海里', 'dà hǎilǐ', 'dàhǎi li'), ('快乐', 'rìkuàilè', 'rì kuàilè'), ('快乐', 'dànkuàilè', 'dàn kuàilè'), ('中国', 'zhōngguó', 'Zhōngguó'), ('北京', 'běijīng', 'Běijīng'), ('上海', 'shànghǎi', 'Shànghǎi'), ('越南', 'yuènán', 'Yuènán'), ('做作业', 'zuòzuo yè', 'zuò zuòyè'), ('做作业', 'Zuòzuo yè', 'Zuò zuòyè'), ('四条', 'sìtiáo', 'sì tiáo'), ('太阳', 'tài yang', 'tàiyáng'), ('太阳', 'Tài yang', 'Tàiyáng')):
        if h in z: p = p.replace(a_, b_)
    p = re.sub(r'([:,.!?]?)" ?([^"]*?) ?"', lambda m: (m[1] + ' ' if m[1] else ' ') + '“' + m[2].strip() + '”', p).replace('  ', ' ').strip()
    p = re.sub(r'([”.,!?])(?=[a-zA-ZÀ-ỹ])', r'\1 ', p)
    if re.search('[。！？…]$', z): p = re.sub(r'(^|[.!?] |/ )([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ])', lambda m: m[1] + m[2].upper(), p)
    PY[z] = p
# giọng lấy lại từ kho khác hoặc cắt từ câu dài có sẵn (giong-them.json ghi rõ nguồn); 0 đồng
THEM = json.load(open('cong-cu/day-online/giong-them.json')) if os.path.exists('cong-cu/day-online/giong-them.json') else {}
co = {'zh:' + z for z in r['zh']} | {'en:' + e for e in r['en']}
r['au'].update({k: v['f'] for k, v in THEM.items() if k in co})
miss = [a for a in r['au'].values() if not os.path.exists(a)]
net = {c: json.load(open(f'cong-cu/workbook/hanzi/{c}.json')) for c in r['ch']}
out = '/* sinh bởi cong-cu/day-online/dung.py, đừng sửa tay. Nét chữ: Make Me a Hanzi / Arphic (cong-cu/workbook/hanzi/ARPHICPL.TXT) */\n'
au = {k: re.sub('^tai-nguyen/', '', v) for k, v in r['au'].items()}
out += 'window.PY=' + json.dumps(PY, ensure_ascii=False, indent=0) + ';\nwindow.AU=' + json.dumps(au, ensure_ascii=False, indent=0) + ';\nwindow.NET=' + json.dumps(net) + ';\n'
open('day-online/tu-dien.js', 'w').write(out)
open('day-online/buoi.js', 'w').write('/* sinh bởi cong-cu/day-online/dung.py từ quan-tri-lop/khung.js */\nwindow.BUOI=' + json.dumps(r['k'], ensure_ascii=False) + ';\n')
print(len(PY), 'câu Trung;', len(au), 'giọng;', 'thiếu file:', miss)
if '-v' in sys.argv:
    for z in PY: print(z, '|', PY[z], '|', '🔊' if 'zh:'+z in au else '')
    print('EN chưa giọng:', [e for e in r['en'] if 'en:'+e not in au])
