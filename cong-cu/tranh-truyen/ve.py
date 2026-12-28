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
MODEL = 'gemini-3.1-flash-image'; GIA = 0.076; TRAN = 2.50; N = 4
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
DOI = "Everyone keeps the same clothes in every panel unless the panel names other clothes such as pyjamas, a uniform, a doctor's coat, a chef's jacket or a costume."
def doc():
    T, C, k = {}, {}, None
    for l in open(os.path.join(H, 'canh.txt'), encoding='utf8'):
        l = l.rstrip()
        if l.startswith('## '): k = l[3:].strip(); T[k] = {}
        elif l[:3] in ('E: ', 'Z: '): T[k][l[0]] = [x if '/' in x else f'{k}/{x}' for x in l[3:].split()]
        elif re.match(r'^[a-e]: ', l): C[f'{k}/{l[0]}'] = l[3:]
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
def lenh(ks, C):
    ten = [n for n in NV if any(n in ai(C[k]) for k in ks)]; ten.sort(key=lambda n: ["Bong", "Leo", "Anna", "Xiaomei", "Mr Nam"].index(n) if n in ("Bong", "Leo", "Anna", "Xiaomei", "Mr Nam") else 9)
    t = f"A {N}x{N} grid of {N * N} separate children's picture-book illustrations on one square sheet, {N} rows and {N} columns, separated by thin plain white gutters, no borders, no frames, every panel a square of the same size. Same flat colourful clean-outline cartoon style and the same characters in every panel, matching the reference image exactly. The reference image shows these people in reading order: {', '.join(ten)}; and in its bottom row a classroom, a school yard and a park to reuse as backgrounds. "
    t += ' '.join(f"{n} is {NV[n][1]}." for n in ten) + ' ' + DOI + " The children look about eight years old. Every person has exactly two arms, two legs and five fingers on each hand, and every four-legged animal has exactly four legs and one tail. Draw only the people and animals named in the panel. Every panel is a complete scene with a full background, seen from a medium distance so that faces and actions are large and clear. No text, no letters, no numbers, no speech bubbles and no panel numbers anywhere. A calendar is a grid of small empty squares with one yellow star on one square. "
    for i, k in enumerate(ks): t += f"Panel {i + 1} (row {i // N + 1}, column {i % N + 1}): {C[k]} "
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
        if k not in dung: print('cảnh không dùng', k); loi += 1
        if len(ai(C[k])) > 4: print('trên 4 người', k)
        if re.search(r'"|\bcircle|\bring\b|highlight', C[k]): print('từ dễ thành chữ/vòng', k)
    print(len(C), 'cảnh; lỗi', loi); return C
def dung_to(ks, C, so_to):
    T = to(); ks = ks + [ks[-1]] * 0
    t, ten = lenh(ks, C); mau(ten, os.path.join(LV, f'mau-{so_to}.jpg')); open(os.path.join(LV, f'lenh-{so_to}.txt'), 'w').write(t); T[str(so_to)] = {'o': ks, 'ai': ten}; ghi(T)
def gui(ds):
    if sum(x['usd_uoc_tinh'] for x in so()) + GIA * len(ds) > TRAN: sys.exit('Vượt trần chi')
    for i in range(0, len(ds), 4):
        n = ds[i:i + 4]; R = []
        for s in n:
            r = base64.b64encode(open(os.path.join(LV, f'mau-{s}.jpg'), 'rb').read()).decode()
            R.append({'request': {'contents': [{'role': 'user', 'parts': [{'text': open(os.path.join(LV, f'lenh-{s}.txt')).read()}, {'inlineData': {'mimeType': 'image/jpeg', 'data': r}}]}], 'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': '1:1', 'imageSize': '4K'}}}, 'metadata': {'key': str(s)}})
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
    for s in ds or [x for x in to() if os.path.exists(os.path.join(LV, f'to-{x}.png'))]:
        im = Image.open(os.path.join(LV, f'to-{s}.png')).convert('RGB'); w = (np.asarray(im) > 243).all(2); Y, X = ranh(w.mean(1), N), ranh(w.mean(0), N); os.makedirs(os.path.join(LV, 'o'), exist_ok=True)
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
    elif v == 'lai': dung_to(d, doc()[1], max(map(int, to())) + 1); print('tờ', max(map(int, to())))
    else: print(__doc__)
