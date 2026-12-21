"""Ghép track nghe cho QR của workbook Canopy từ giọng ĐÃ CÓ trong kho (không tốn khoá, không gọi mạng).
Chạy: python3 wb_tracks.py   → nghe/t/<mã>.mp3  (+ in danh sách câu thiếu giọng nếu có)
Mỗi track: tiếng 'ding' báo số câu, câu nghe 2 lần (đề), khoảng nghỉ để con viết. Gọi lại được nhiều lần."""
import json, os, subprocess, wave, struct, math, io, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUTDIR = os.path.join(REPO, 'nghe', 't')
CL = json.load(open(os.path.join(HERE, 'out', 'clips.json'), encoding='utf-8'))
_EX = os.path.join(HERE, 'audio_zh', 'extra_clips.json')          # câu Trung mới đọc cho 2 trang Trung mỗi buổi (cùng giọng web)
if os.path.exists(_EX):
    for _t, _v in json.load(open(_EX, encoding='utf-8')).items(): CL['zh'].setdefault(_t, _v)
SR = 24000
MISSING = []

def clip(l, t):
    v = CL[l].get(t)
    if not v:
        MISSING.append((l, t)); return None
    return v[0]

def pcm_from_mp3(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(REPO, path), '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'],
                       capture_output=True, check=True)
    return r.stdout

def silence(sec): return b'\x00\x00' * int(SR * sec)

def ding(n=1):
    out = b''
    for _ in range(n):
        N = int(SR * 0.16)
        buf = bytearray()
        for i in range(N):
            env = min(1, i / 300) * min(1, (N - i) / 1200)
            buf += struct.pack('<h', int(9000 * env * math.sin(2 * math.pi * 988 * i / SR)))
        out += bytes(buf) + silence(0.12)
    return out + silence(0.35)

def build(code, ops):
    pcm = b''
    for op in ops:
        k = op[0]
        if k == 'c':
            if op[1]: pcm += pcm_from_mp3(op[1])
        elif k == 'g': pcm += silence(op[1])
        elif k == 'd': pcm += ding(op[1])
    os.makedirs(OUTDIR, exist_ok=True)
    out = os.path.join(OUTDIR, code + '.mp3')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-18:TP=-2:LRA=9',
                    '-ar', '24000', '-codec:a', 'libmp3lame', '-b:a', '48k', out], input=pcm, check=True)
    return out, len(pcm) / 2 / SR

def en(t): return ('c', clip('en', t))
def zh(t): return ('c', clip('zh', t))
G = lambda s: ('g', s)

def words(pairs, gap=0.7):
    """nghe ngấm từ: Anh rồi Trung, nghỉ giữa các từ"""
    ops = []
    for e, z in pairs:
        if e: ops += [en(e), G(0.5)]
        if z: ops += [zh(z), G(gap)]
    return ops

def listening_item(n, parts, times=2, pause=5.0, between=1.2):
    ops = [('d', n)]
    for t in range(times):
        for p in parts: ops += [p, G(0.4)]
        ops.append(G(between))
    ops.append(G(pause))
    return ops

TR = {}
# ---- nghe ngấm từ theo buổi ----
TR['u1-tu'] = words([('Monday', '星期一'), ('Friday', '星期五'), ('weekend', '周末'), ('January', '一月'), ('October', '十月'), ('calendar', '日历'),
                     ('clock', '钟'), ('year', '年'), ("seven o'clock", '七点'), ("twelve o'clock", '十二点'), ('what time', '几点'),
                     ('Look at the calendar.', '你看日历。')])
TR['u1-b3-tu'] = words([('Monday', '星期一'), ('Tuesday', '星期二'), ('Wednesday', '星期三'), ('Thursday', '星期四'), ('Friday', '星期五'),
                        ('Saturday', '星期六'), ('Sunday', '星期天'), ('weekend', '周末'), ('pool', '游泳池'), ('beach', '沙滩'), ('shell', '贝壳')]) + \
    [G(1.0), en('What day is it today?'), G(0.8), zh('今天星期几？'), G(1.2), en("It's Saturday."), G(0.8), zh('今天星期六。')]
TR['u1-b4-tu'] = words([('January', '一月'), ('March', '三月'), ('June', '六月'), ('October', '十月'), ('December', '十二月'), ('month', None), ('year', '年'),
                        ('calendar', '日历'), ('clock', '钟')]) + \
    [G(1.0), en('What month is it?'), G(0.8), zh('现在是几月？'), G(1.2), en('My birthday is in June.'), G(0.8), zh('我的生日是六月。')]
TR['u1-b5-tu'] = words([("seven o'clock", '七点'), ("twelve o'clock", '十二点'), ("one o'clock", '一点钟'), ("two o'clock", '两点'), ('what time', '几点')]) + \
    [G(1.0), en('What time is it?'), G(0.8), zh('现在几点？'), G(1.2), en("It's two o'clock now."), G(0.8), zh('现在两点。')]
TR['u1-b6-tu'] = [en('What day is it today?'), G(0.8), zh('今天星期几？'), G(1.4), en('What month is it?'), G(0.8), zh('现在是几月？'), G(1.4),
                  en('What time is it?'), G(0.8), zh('现在几点？'), G(1.4), en('Look at the calendar.'), G(0.8), zh('你看日历。'), G(1.4),
                  en('How many months?'), G(0.8), zh('一年有几个月？'), G(0.8), en('Twelve months!'), G(0.8), zh('一年有十二个月。')]
# ---- Starters Nghe phần 2: nghe và viết số (mỗi câu nghe 2 lần) ----
TR['u1-b5-nghe'] = ([('d', 2), en("It's seven o'clock."), G(3.0)] +
                    listening_item(1, [en("It's two o'clock now.")]) +
                    listening_item(2, [en("At twelve o'clock, we have some cake.")]) +
                    listening_item(3, [en("It's not two o'clock. It's one o'clock.")]) +
                    listening_item(4, [en('How many months?'), G(0.5), en('Twelve months!')]) +
                    listening_item(5, [en("Seven o'clock? Oh no! Five minutes, Bông! Time for school!")]) + [('d', 1), G(0.3)])
# ---- YCT 2 Nghe phần 1: nghe, đúng ✓ sai ✗ (mỗi câu nghe 2 lần) ----
TR['u1-b5-yct'] = ([('d', 2), zh('七点'), G(3.0)] +
                   listening_item(1, [zh('十二点')], pause=4.0) + listening_item(2, [zh('一点钟')], pause=4.0) +
                   listening_item(3, [zh('两点')], pause=4.0) + listening_item(4, [zh('一点钟')], pause=4.0) +
                   listening_item(5, [zh('星期三')], pause=4.0))
# ---- YCT 口试 phần 1: nghe và nói theo ----
TR['u1-b6-noi'] = []
for i, t in enumerate(['今天星期六。', '现在两点。', '你看日历。', '我的生日是六月。'], 1):
    TR['u1-b6-noi'] += [('d', i), zh(t), G(4.0), zh(t), G(3.0)]
# ---- Check-up 1: chính tả đôi bạn ----
TR['u1-check'] = ([('d', 1), en('Saturday'), G(0.8), en('Saturday'), G(6.0), ('d', 2), en('October'), G(0.8), en('October'), G(6.0)])

# ---- băng mới cho 2 trang Trung mỗi buổi: dữ liệu ở wb_zh.py (nghe: ding + 2 lần; nói: nghe-nói theo; trả lời: câu hỏi 2 lần) ----
def _zh_tracks():
    import wb_zh
    for code, sp in wb_zh.audio_specs().items():
        if sp['kind'] == 'listen':
            ops = [('d', 2)]
            for t in sp['ex']: ops += [zh(t), G(0.7)]
            ops.append(G(2.5))
            for n, parts in enumerate(sp['items'], 1):
                ops.append(('d', n))
                for rep in range(2):
                    for t in parts: ops += [zh(t), G(0.7 if len(parts) > 1 else 0.4)]
                    ops.append(G(1.2))
                ops.append(G(sp['pause']))
            ops += [('d', 1), G(0.3)]
        elif sp['kind'] == 'repeat':
            ops = []
            for i, t in enumerate(sp['items'], 1): ops += [('d', i), zh(t), G(4.0), zh(t), G(3.0)]
        else:                                             # answer: câu hỏi, nghỉ cho con trả lời, hỏi lại
            ops = []
            for i, t in enumerate(sp['items'], 1): ops += [('d', i), zh(t), G(6.0), zh(t), G(3.0)]
        TR[code] = ops
_zh_tracks()

# ---- băng nghe của trang Bridge (英中桥): mỗi dòng chỉ một ngôn ngữ; dữ liệu ở wb_br.py ----
def _br_tracks():
    import wb_br
    for code, sp in wb_br.audio_specs().items():
        say = en if sp['lang'] == 'en' else zh
        ops = [('d', 2)]
        for t in sp['ex']: ops += [say(t), G(0.7)]
        ops.append(G(2.5))
        for n, parts in enumerate(sp['items'], 1):
            ops.append(('d', n))
            for rep in range(2):
                for t in parts: ops += [say(t), G(0.4)]
                ops.append(G(1.2))
            ops.append(G(sp['pause']))
        ops += [('d', 1), G(0.3)]
        TR[code] = ops
_br_tracks()

if __name__ == '__main__':
    only = sys.argv[1:]
    tot = 0
    for code, ops in TR.items():
        if only and code not in only: continue
        out, dur = build(code, ops)
        sz = os.path.getsize(out); tot += sz
        print(f'{code:12s} {dur:5.1f}s {sz/1024:5.0f} KB')
    print('Tổng', round(tot / 1024), 'KB')
    if MISSING:
        print('THIẾU GIỌNG:', sorted(set(MISSING)))
