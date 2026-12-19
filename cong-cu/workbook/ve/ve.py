# -*- coding: utf-8 -*-
"""Chạy vẽ lưới tranh cảnh Canopy Unit 1. Khoá chỉ đọc từ biến môi trường GEMINI_API_KEY (không in, không ghi file).
  python3 ve.py test            vẽ lưới A giá thường (chạy thử)
  python3 ve.py submit B C      gửi lô các lưới (rẻ hơn 50%)
  python3 ve.py fetch batches/X tên_thư_mục    lấy kết quả lô
  python3 ve.py cut A           cắt lưới A thành 9 ô
Trần chi: 0,50 USD; dừng khi 402."""
import sys, os, json, time, base64
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools')
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); MODEL = 'gemini-3.1-flash-image'; CAP = 0.50
STD, BAT = 0.101, 0.050   # USD mỗi lưới 2K (trang giá ai.google.dev xem 18/12/2026)
def spent():
    p = os.path.join(HERE, 'spend.json'); return json.load(open(p)) if os.path.exists(p) else []
def log(what, usd):
    L = spent(); L.append({'t': time.strftime('%d/%m %H:%M'), 'what': what, 'usd_uoc_tinh': usd})
    json.dump(L, open(os.path.join(HERE, 'spend.json'), 'w'), ensure_ascii=False, indent=1)
def total(): return sum(x['usd_uoc_tinh'] for x in spent())
def body(k):
    P = json.load(open(os.path.join(HERE, 'prompts.json'))); ref = base64.b64encode(open(os.path.join(HERE, 'ref_u1.jpg'), 'rb').read()).decode()
    return {'contents': [{'role': 'user', 'parts': [{'text': P[k]}, {'inlineData': {'mimeType': 'image/jpeg', 'data': ref}}]}],
            'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': '1:1', 'imageSize': '2K'}}}
def need(usd):
    if total() + usd > CAP: sys.exit(f'Dừng: đã/ sẽ chi {total() + usd:.2f} > trần {CAP}')
def cmd_test():
    from gem_common import call; from gem_batch import parse_results
    need(STD); r = call('POST', f'models/{MODEL}:generateContent', body('A'), timeout=600); log('lưới A thử giá thường', STD)
    out = os.path.join(HERE, 'out'); os.makedirs(out, exist_ok=True)
    got = 0
    for c in r.get('candidates', []):
        for p in (c.get('content') or {}).get('parts', []):
            d = p.get('inlineData') or p.get('inline_data')
            if d: open(os.path.join(out, 'A.png'), 'wb').write(base64.b64decode(d['data'])); got += 1
    print('ảnh', got, 'usage', json.dumps(r.get('usageMetadata'))[:300])
def cmd_submit(ks):
    from gem_common import call, find_key
    need(BAT * len(ks))
    reqs = [{'request': body(k), 'metadata': {'key': k}} for k in ks]
    b = {'batch': {'display_name': 'canopy-u1-canh-' + ''.join(ks), 'input_config': {'requests': {'requests': reqs}}}}
    r = call('POST', f'models/{MODEL}:batchGenerateContent', b, timeout=900); log('lô ' + ' '.join(ks), BAT * len(ks))
    print('BATCH', r.get('name') or find_key(r, 'name'))
def cmd_fetch(name, d):
    from gem_common import call, find_key; from gem_batch import parse_results
    r = call('GET', name, timeout=900); st = find_key(r, 'state') or ''; print('state', st)
    if 'SUCCEEDED' in str(st): print('đã lưu', parse_results(r, os.path.join(HERE, d)))
def gutters(a, axis):
    white = (a > 244).all(axis=2); frac = white.mean(axis=1 - axis) if axis == 0 else white.mean(axis=0)
    # axis=0: theo hàng; axis=1: theo cột
    n = len(frac); runs = []; i = 0
    while i < n:
        if frac[i] > 0.96:
            j = i
            while j < n and frac[j] > 0.96: j += 1
            if 0.08 * n < (i + j) / 2 < 0.92 * n: runs.append((i, j))
            i = j
        else: i += 1
    runs = sorted(sorted(runs, key=lambda r: r[1] - r[0], reverse=True)[:2])
    if len(runs) != 2: runs = [(int(n / 3) - 2, int(n / 3) + 2), (int(2 * n / 3) - 2, int(2 * n / 3) + 2)]
    return [(0, runs[0][0]), (runs[0][1], runs[1][0]), (runs[1][1], n)]
def cmd_cut(k, src=None):
    p = src or os.path.join(HERE, 'out', k + '.png'); im = Image.open(p).convert('RGB'); a = np.asarray(im)
    rows = gutters(a, 0); cols = gutters(a, 1); od = os.path.join(HERE, 'cells', k); os.makedirs(od, exist_ok=True); n = 0
    for ri, (y0, y1) in enumerate(rows):
        for ci, (x0, x1) in enumerate(cols):
            n += 1; im.crop((x0 + 2, y0 + 2, x1 - 2, y1 - 2)).save(os.path.join(od, f'{k}{n}.png'))
    print('cắt', n, 'ô', rows, cols)
if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c == 'test': cmd_test()
    elif c == 'submit': cmd_submit(sys.argv[2:])
    elif c == 'fetch': cmd_fetch(sys.argv[2], sys.argv[3])
    elif c == 'cut': cmd_cut(sys.argv[2])
    else: print(__doc__)
