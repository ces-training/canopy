# -*- coding: utf-8 -*-
"""Vẽ tranh truyện Canopy theo lô, tờ 4×4 ô cỡ 4K (mỗi ô ~1000 px). Khoá CHỈ đọc từ biến môi trường GEMINI_API_KEY, không in, không ghi tệp.
  python3 ve.py kiem                 kiểm danh sách cảnh, dựng câu lệnh + tờ mẫu (không tốn tiền)
  python3 ve.py gui 1 2 3            gửi lô các tờ số 1 2 3 (rẻ hơn 50%)
  python3 ve.py lay                  hỏi mọi lô, lô nào xong thì lấy ảnh về
  python3 ve.py cat [tờ…]            cắt tờ thành ô
  python3 ve.py lai khoá khoá…       gom các ô cần vẽ lại thành tờ mới (rồi gui số tờ đó)
Trần chi TRAN; lỗi 402/403 thì dừng ngay."""
import sys, os, re, json, time, base64, io, urllib.request, urllib.error
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(H, '..', '..'); LV = os.environ.get('CANOPY_VE', '/tmp/claude-0/s/250010202848/scratchpad/ve'); os.makedirs(LV, exist_ok=True)
MODEL = 'gemini-3.1-flash-image'; TRAN = 2.50; N = int(os.environ.get('LUOI', 4)); CO, GIA = ('4K', 0.076) if N > 2 else ('2K', 0.050)   # LUOI=2: tờ 2×2 cỡ 2K cho vài ô vẽ lại
NV = {  # tên trong mô tả: (tệp mẫu, mô tả cố định)
 "Bong's mum": ('fam_bong_me', "a woman with long straight black hair in a coral-coloured dress"),
 "Bong's dad": ('fam_bong_bo', "a man with short black hair and square glasses in a dark green shirt and navy trousers"),
 "Bong's brother": ('fam_bong_anh_trai', "a boy of about eleven with short black hair in a blue t-shirt and dark blue shorts"),
 "Bong's grandma": ('fam_bong_ba', "an old woman with a grey hair bun in a purple cardigan and black trousers"),
 "Bong's grandpa": ('fam_bong_ong', "an old man with short grey hair in a beige polo shirt and brown trousers"),
 "Leo's mum": ('fam_leo_me', "a woman with wavy blond hair in a navy blouse and navy trousers"),
 "Leo's dad": ('fam_leo_bo', "a man with short blond hair and a short blond beard"),
 "Leo's sister": ('fam_leo_chi_gai', "a girl with a long blond ponytail in a pink hoodie and blue jeans"),
 "Anna's mum": ('fam_anna_me', "a woman with long straight black hair in a yellow dress"),
 "Anna's dad": ('fam_anna_bo', "a man with dark brown skin and very short black hair in a light blue shirt and beige trousers"),
 "Anna's sister": ('fam_anna_chi_gai', "a teenage girl with a brown skin tone and curly dark brown hair in a high bun with an orange hair band"),
 "Anna's grandpa": ('fam_anna_ong', "an old man with dark brown skin, grey hair and a grey beard in a brown cardigan"),
 "Xiaomei's mum": ('fam_xiaomei_me', "a woman with black hair in a low bun in a light blue blouse and navy trousers"),
 "Xiaomei's dad": ('fam_xiaomei_bo', "a man with short black hair in a grey suit jacket and white shirt"),
 "Xiaomei's brother": ('fam_xiaomei_anh_trai', "a boy with short black hair in a white shirt, a red scarf and navy trousers"),
 "Vu's brother": ('nv_anh_vu', "a tall boy with messy black hair in a green t-shirt and grey trousers"),
 "Mr Nam": ('cp/thay_nam', "a young man with short black hair in a light blue shirt and navy trousers, no glasses"),
 "Bong": ('kids_bong', "a girl with long dark brown hair in a high ponytail with a red band, a red t-shirt with one yellow star, blue jeans and red sneakers"),
 "Leo": ('kids_leo', "a boy with curly light-brown hair, an olive-green jacket, dark grey trousers and grey sneakers, never in yellow"),
 "Anna": ('kids_anna', "a girl with long wavy brown hair, a red flower clip, a red coat with a white lace collar and dark blue jeans"),
 "Xiaomei": ('kids_xiaomei', "a girl with two black hair buns with red flowers, a red Chinese-style dress and black leggings"),
 "Vu": ('nv_vu', "a boy with short black hair, a yellow t-shirt and blue shorts"),
}
NGAN = {  # (nhận dạng, quần áo) chèn ngay trong từng ô: không chèn thì máy lẫn người (tờ thử 28/12 lẫn 8/16 ô)
 "Bong's mum": ("the light-skinned woman with long straight black hair", "a coral-coloured dress"), "Bong's dad": ("the light-skinned man with short black hair and square glasses, no beard", "a dark green shirt and navy trousers"),
 "Bong's brother": ("the older boy with short straight black hair", "a blue t-shirt and dark blue shorts"), "Bong's grandma": ("the old woman with a grey hair bun", "a purple cardigan and black trousers"), "Bong's grandpa": ("the old light-skinned man with short grey hair, no beard", "a beige polo shirt and brown trousers"),
 "Leo's mum": ("the light-skinned woman with long wavy blond hair", "a navy blouse and navy trousers"), "Leo's dad": ("the light-skinned man with light hands, short blond hair and a short blond beard", "a blue shirt and grey trousers"), "Leo's sister": ("the teenage girl with a long blond ponytail", "a pink hoodie and blue jeans"),
 "Anna's mum": ("the light-skinned woman with long straight black hair", "a yellow dress"), "Anna's dad": ("the man with dark brown skin and very short black hair", "a light blue shirt and beige trousers"), "Anna's sister": ("the teenage girl with brown skin and a curly dark brown bun", "an orange sweater and jeans"), "Anna's grandpa": ("the old man with dark brown skin, grey hair and a grey beard", "a brown cardigan"),
 "Xiaomei's mum": ("the light-skinned woman with black hair in a low bun", "a light blue blouse and navy trousers"), "Xiaomei's dad": ("the light-skinned man with short black hair, no glasses", "a grey suit jacket and white shirt"), "Xiaomei's brother": ("the boy with short black hair", "a white shirt with a red scarf"),
 "Vu's brother": ("the tall older boy with messy black hair", "a green t-shirt and grey trousers"), "Mr Nam": ("the young man with short black hair, no glasses", "a light blue shirt and navy trousers"),
 "Bong": ("the light-skinned girl with a high dark brown ponytail tied up with a red band and no flower", "a short-sleeved red t-shirt with one big yellow star and blue jeans"), "Leo": ("the boy with curly light-brown hair", "an olive-green jacket and dark grey trousers"), "Anna": ("the brown-skinned girl with long loose wavy brown hair and a red flower clip", "a long-sleeved red coat with a white lace collar and dark blue jeans"),
 "Xiaomei": ("the girl with two black hair buns with red flowers", "a red Chinese-style dress"), "Vu": ("the boy with short black hair", "a yellow t-shirt and blue shorts")}
KHAC = re.compile(r"^,? (?:who wears |wears |in |with [a-z ]{3,30} in |and [A-Z][\w' ]+ in )(?:a |an |new |her |his )*[\w' -]*(pyjamas|uniform|coat|cap|jacket|costume|ao dai|shirt|scarves|apron)")
def ro(mt):
    """chèn nhận dạng sau lần nhắc đầu của mỗi người trong ô"""
    chung = 'all in helmets' in mt and '' ; ds = ai(mt); ra = mt
    for n in ds:
        m = re.search(rf"\b{re.escape(n)}\b(?!'s )", ra)
        if not m: continue
        a, b = NGAN[n]; khac = any(KHAC.match(ra[x.end():]) for x in re.finditer(rf"\b{re.escape(n)}\b", ra)) or bool(re.search(rf"\b{re.escape(n)}\b[^.]*\b(wears|in) (a|an|her|his)? ?[^.,]*(pyjamas|costume|uniform|ao dai|white coat)", ra) and len(ds) == 1)
        ra = ra[:m.end()] + f" ({a}{'' if khac else ', in ' + b})" + ra[m.end():]
    return ra
LAI = {"Bong": "the ponytail girl", "Anna": "the girl with the flower clip", "Leo": "the curly-haired boy", "Xiaomei": "the girl with two hair buns", "Mr Nam": "the teacher", "Vu": "the boy in yellow"}
def tenbo(mt):
    """bỏ hẳn tên người, chỉ còn mô tả (dùng cho tờ vẽ lại: máy hay gán nhầm tên Bông và Anna)"""
    ra = re.sub(r"\b(Bong|Leo|Anna|Xiaomei)'s (living room|bedroom|home|hands)", lambda m: {'hands': 'the hands of ' + m[1]}.get(m[2], 'a ' + m[2]), mt); ds = ai(ra); R = ro(ra)
    for n in ds:
        a, b = NGAN[n]; R = R.replace(f"{n} ({a}, in {b})", f"{a} in {b}", 1).replace(f"{n} ({a})", a, 1)
        R = re.sub(rf"\b{re.escape(n)}\b(?!'s)", LAI.get(n, a.split(' with ')[0]), R)
    return re.sub(r'(^|[.] )([a-z])', lambda m: m[1] + m[2].upper(), R)
DOI = "Everyone keeps the same clothes in every panel unless the panel names other clothes such as pyjamas, a uniform, a doctor's coat, a chef's jacket or a costume."
def doc():
    T, C, k = {}, {}, None
    for l in open(os.path.join(H, 'canh.txt'), encoding='utf8'):
        l = l.rstrip()
        if l.startswith('## '): k = l[3:].strip(); T[k] = {}
        elif l[:3] in ('E: ', 'Z: '): T[k][l[0]] = [x if '/' in x else f'{k}/{x}' for x in l[3:].split()]
        elif re.match(r'^[a-e]: ', l): C[f'{k}/{l[0]}'] = l[3:]
    for l in open(os.path.join(H, 'tu.txt'), encoding='utf8'):
        m = re.match(r'^(.+?) = (\w+): (.+)$', l.strip())
        if m and l[0] != '#': C['tu/' + m[2]] = m[3]
    return T, C
def ai(mt):
    t, r = mt, []
    for n in NV:   # tên dài trước, xoá đi để "Bong's mum" không tính thành "Bong"
        if re.search(rf"\b{re.escape(n)}\b", t): r.append(n); t = re.sub(rf"\b{re.escape(n)}\b", ' ', t)
    return r
def mau(ten, ra):
    W, h1 = 1500, 380; cot = min(8, max(1, len(ten))); hang = -(-len(ten) // cot); B = Image.new('RGB', (W, hang * h1 + 300), 'white'); w = W // cot
    for i, n in enumerate(ten):
        f = NV[n][0]; p = os.path.join(G, 'tai-nguyen', 'cp/nhan-vat/thay_nam_a.webp' if f.startswith('cp/') else f'nhan-vat/{f}_a.webp'); im = Image.open(p).convert('RGBA')
        if n == "Leo's dad": im = im.crop((0, 0, im.width, int(im.height * .27)))   # chỉ lấy đầu: áo blouse trong tranh mẫu dễ làm nhầm thành bác sĩ
        im.thumbnail((w - 12, h1 - 16), Image.LANCZOS); B.paste(im, (i % cot * w + (w - im.width) // 2, i // cot * h1 + h1 - 8 - im.height), im)
    for i, f in enumerate(('trang/ls_class', 'trang/ls_school', 'trang/ls_park')):
        im = Image.open(os.path.join(G, 'tai-nguyen', f + '.webp')).convert('RGB'); im = im.resize((round(im.width * 285 / im.height), 285)); B.paste(im, (8 + i * 420, hang * h1 + 8))
    B.save(ra, quality=90)
def lenh(ks, C, bo=False):
    ten = [n for n in NV if any(n in ai(C[k]) for k in ks)]; ten.sort(key=lambda n: ["Bong", "Leo", "Anna", "Xiaomei", "Mr Nam"].index(n) if n in ("Bong", "Leo", "Anna", "Xiaomei", "Mr Nam") else 9)
    t = f"A {N}x{N} grid of {N * N} separate children's picture-book illustrations on one square sheet, {N} rows and {N} columns, separated by thin plain white gutters, no borders, no frames, every panel a square of the same size. Same flat colourful clean-outline cartoon style and the same characters in every panel, matching the reference image exactly. The reference image shows these people in reading order: {', '.join(ten)}; and in its bottom row a classroom, a school yard and a park to reuse as backgrounds. "
    if bo: t = t.replace(', '.join(ten), '; '.join(NGAN[n][0] for n in ten)) + "The ponytail girl and the girl with the flower clip are two different girls and never swap hair, skin or clothes. "
    else: t += ' '.join(f"{n} is {NV[n][1]}." for n in ten) + ' '
    t += DOI + " The children look about eight years old. Every person has exactly two arms, two legs and five fingers on each hand, and every four-legged animal has exactly four legs and one tail. Draw only the people and animals named in the panel. Every panel is a complete scene with a full background, seen from a medium distance so that faces and actions are large and clear. The people in one panel must match the descriptions in brackets of that same panel exactly, with the same skin colour on face and hands. All shop, zoo, library and book signs are plain and empty. No text, no letters, no numbers, no speech bubbles and no panel numbers anywhere. A calendar is a grid of small empty squares with one yellow star on one square. "
    for i, k in enumerate(ks): t += f"Panel {i + 1} (row {i // N + 1}, column {i % N + 1}): {(tenbo if bo else ro)(C[k])}{' Every sign, gate and shop front is blank, with no words.' if re.search('shop|zoo gate|library|cinema|restaurant|street|station|airport|school gate|town', C[k]) else ''} "
    return t.strip(), ten
def to():
    p = os.path.join(H, 'to.json'); return json.load(open(p)) if os.path.exists(p) else {}
def ghi(T): json.dump(T, open(os.path.join(H, 'to.json'), 'w'), ensure_ascii=False, indent=0)
def so(): p = os.path.join(H, 'chi-tieu.json'); return json.load(open(p)) if os.path.exists(p) else []
def cong(viec, usd): L = so() + [{'t': time.strftime('%d/%m %H:%M'), 'viec': viec, 'usd_uoc_tinh': usd}]; json.dump(L, open(os.path.join(H, 'chi-tieu.json'), 'w'), ensure_ascii=False, indent=1)
def goi(m, duong, b=None):
    q = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/' + duong, method=m, data=json.dumps(b).encode() if b else None, headers={'Content-Type': 'application/json', 'x-goog-api-key': os.environ['GEMINI_API_KEY']})
    try: return json.load(urllib.request.urlopen(q, timeout=900))
    except urllib.error.HTTPError as e: sys.exit(f'LỖI {e.code}: ' + e.read().decode()[:400].replace(os.environ['GEMINI_API_KEY'], '***'))
def kiem():
    T, C = doc(); B = json.load(open(os.environ.get('BODO', '/tmp/claude-0/s/250010202848/scratchpad/bodo.json')))['B']; loi = 0; dung = set()
    for b in range(1, 61):
        if 3 <= b <= 6: continue
        for i, t in enumerate(B[str(b)]['truyen']):
            k = f'{b}.{i}'
            for l in 'EZ':
                L = T.get(k, {}).get(l, []); dung |= set(L)
                if len(L) != len(t[l]): print('lệch số cảnh', k, l, len(L), len(t[l])); loi += 1
                for x in L:
                    if x not in C and not (x.startswith('u1/') and os.path.exists(f'{G}/tai-nguyen/canh/{x}.webp')): print('không có cảnh', k, x); loi += 1
    for k in C:
        if k not in dung and k[:3] != 'tu/': print('cảnh không dùng', k); loi += 1
        if len(ai(C[k])) > 4: print('trên 4 người', k)
        if re.search(r'"|\bcircle|\bring\b|highlight', C[k]): print('từ dễ thành chữ/vòng', k)
    print(len(C), 'cảnh; lỗi', loi); return C
def nhom(ks, C):
    """xếp ô thành tờ sao cho mỗi tờ ít nhân vật nhất (tờ đông người thì máy lẫn mặt)"""
    from collections import Counter
    L = list(ks); ra = []; A = {k: set(ai(C[k])) for k in L}
    while L:
        dem = Counter(n for k in L for n in A[k]); s = min(L, key=lambda k: (min([dem[n] for n in A[k]] or [999]), -len(A[k]))); to_ = [s]; L.remove(s); U = set(A[s])
        while len(to_) < N * N and L:
            k = min(L, key=lambda k: (len(A[k] - U), min([dem[n] for n in A[k]] or [999]), L.index(k))); to_.append(k); L.remove(k); U |= A[k]
        ra.append(sorted(to_, key=ks.index))
    return ra
def dung_to(ks, C, so_to, bo=False):
    T = to(); ks = ks + [ks[-1]] * 0
    t, ten = lenh(ks, C, bo); mau(ten, os.path.join(LV, f'mau-{so_to}.jpg')); open(os.path.join(LV, f'lenh-{so_to}.txt'), 'w').write(t); T[str(so_to)] = {'o': ks, 'ai': ten}; ghi(T)
def gui(ds):
    if sum(x['usd_uoc_tinh'] for x in so()) + GIA * len(ds) > TRAN: sys.exit('Vượt trần chi')
    for i in range(0, len(ds), 4):
        n = ds[i:i + 4]; R = []
        for s in n:
            r = base64.b64encode(open(os.path.join(LV, f'mau-{s}.jpg'), 'rb').read()).decode()
            R.append({'request': {'contents': [{'role': 'user', 'parts': [{'text': open(os.path.join(LV, f'lenh-{s}.txt')).read()}, {'inlineData': {'mimeType': 'image/jpeg', 'data': r}}]}], 'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': '1:1', 'imageSize': CO}}}, 'metadata': {'key': str(s)}})
        r = goi('POST', f'models/{MODEL}:batchGenerateContent', {'batch': {'display_name': 'canopy-truyen-' + '-'.join(n), 'input_config': {'requests': {'requests': R}}}})
        cong('lô tờ ' + ' '.join(n), GIA * len(n)); p = os.path.join(LV, 'lo.json'); L = json.load(open(p)) if os.path.exists(p) else {}; L[r['name']] = n; json.dump(L, open(p, 'w')); print(r['name'], n)
def tim(o, k):
    if isinstance(o, dict):
        if k in o: return o[k]
        o = list(o.values())
    for x in o if isinstance(o, list) else []:
        r = tim(x, k)
        if r is not None: return r
def lay():
    L = json.load(open(os.path.join(LV, 'lo.json')))
    for ten, n in L.items():
        if all(os.path.exists(os.path.join(LV, f'to-{s}.png')) for s in n): continue
        r = goi('GET', ten); print(ten, n, tim(r, 'state')); D = tim(r, 'inlinedResponses')
        if isinstance(D, dict): D = tim(D, 'inlinedResponses')
        for i, x in enumerate(D or []):
            s = (x.get('metadata') or {}).get('key') or n[i]; d = tim(x, 'inlineData')
            if d: im = Image.open(io.BytesIO(base64.b64decode(d['data']))); im.save(os.path.join(LV, f'to-{s}.png')); print('tờ', s, im.size)
            else: print('tờ', s, 'không có ảnh:', json.dumps(x)[:300])
def ranh(a, n):
    """tìm khe trắng gần vị trí chia đều"""
    L = len(a); r = [0]
    for i in range(1, n):
        c = L * i / n; v = range(int(c - L * .035), int(c + L * .035)); t = max(a[j] for j in v); G_ = [j for j in v if a[j] >= t - .02]; r.append((G_[0], G_[-1]))
    return r + [L]
def cat(ds):
    import numpy as np
    global N
    for s in ds or [x for x in to() if os.path.exists(os.path.join(LV, f'to-{x}.png'))]:
        im = Image.open(os.path.join(LV, f'to-{s}.png')).convert('RGB'); N = round(len(to()[s]['o']) ** .5); w = (np.asarray(im) > 243).all(2); Y, X = ranh(w.mean(1), N), ranh(w.mean(0), N); os.makedirs(os.path.join(LV, 'o'), exist_ok=True)
        g = lambda R, i: ((R[i][1] if i else 0) + 3, (R[i + 1][0] if i < N - 1 else R[N]) - 3)
        for i, k in enumerate(to()[s]['o']):
            y, x = g(Y, i // N), g(X, i % N); o = im.crop((x[0], y[0], x[1], y[1])); m = min(o.size); o = o.crop(((o.width - m) // 2, (o.height - m) // 2, (o.width + m) // 2, (o.height + m) // 2)); o.save(os.path.join(LV, 'o', k.replace('/', '-') + '.png'))
        print('cắt tờ', s, m)
if __name__ == '__main__':
    v, d = (sys.argv + [''])[1], sys.argv[2:]
    if v == 'kiem':
        C = kiem(); ks = list(C)
        for i in range(0, len(ks), N * N): dung_to(ks[i:i + N * N], C, i // (N * N) + 1)
        print(len(to()), 'tờ ≈', round(len(to()) * GIA, 2), 'USD'); [print(s, x['ai']) for s, x in to().items()]
    elif v == 'gui': gui(d)
    elif v == 'lay': lay()
    elif v == 'cat': cat(d)
    elif v == 'nhom':   # nhom <tệp danh sách ô>: xếp phần còn lại thành các tờ mới
        C = doc()[1]; ks = open(d[0]).read().split(); T = {s: x for s, x in to().items() if os.path.exists(os.path.join(LV, f'to-{s}.png'))}; ghi(T); n = max(map(int, T)) + 1
        for g in nhom(ks, C): dung_to(g, C, n, len(d) > 1); print(n, len(g), to()[str(n)]['ai']); n += 1
    elif v == 'lai': dung_to(d, doc()[1], max(map(int, to())) + 1); print('tờ', max(map(int, to())))
    else: print(__doc__)
