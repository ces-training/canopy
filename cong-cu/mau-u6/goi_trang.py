"""Gói bản mẫu thành ít tệp để đăng trang riêng: python3 goi_trang.py <ban-mau> <ra>
index.html gộp css + js; tranh của từng ngày nằm chung gói với giọng ngày đó (mau/am-<n>.js)."""
import sys, re, os, json, base64, shutil
A, B = sys.argv[1:3]; os.makedirs(B + '/mau', exist_ok=True); rd = lambda f: open(f'{A}/{f}', encoding='utf8').read()
h = rd('index.html'); s = rd('canopy-data.js'); D = json.loads(s[s.index('=') + 1:-1])
uri = lambda f: 'data:image/' + {'svg': 'svg+xml', 'jpg': 'jpeg'}.get(f.split('.')[-1], f.split('.')[-1]) + ';base64,' + base64.b64encode(open(f'{A}/{f}', 'rb').read()).decode()
day = set()
for n, d in D['days'].items():
    im = {x for x in re.findall(r'"([^"]+\.(?:webp|png|jpg|svg))"', json.dumps(d['steps'], ensure_ascii=False)) if os.path.exists(f'{A}/{x}')}; day |= im
    open(f'{B}/mau/am-{n}.js', 'w').write('Object.assign(window.GOI_ANH=window.GOI_ANH||{},' + json.dumps({x: uri(x) for x in sorted(im)}, ensure_ascii=False) + ');\n' + rd(f'mau/am-{n}.js'))
    d['hero'] = uri(d['hero'])
shutil.copy(f'{A}/mau/am-chung.js', B + '/mau/')
def js(m):
    f = m[1]
    if f == 'mau/am-chung.js': return m[0]
    t = 'window.SD=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';' if f == 'canopy-data.js' else rd(f)
    return '<script>' + t.replace('</script', '<\\/script') + '</script>'
h = re.sub(r'<script src="([^"]+)"></script>', js, h)
def css(m):
    f = m[1]; t = rd(f); g = os.path.dirname(f)
    return '<style>' + re.sub(r'url\((["\']?)(?!data:|https?:|#)([^"\')]+)\1\)', lambda u: 'url("' + os.path.normpath(os.path.join(g, u[2])) + '")', t) + '</style>'
h = re.sub(r'<link rel="stylesheet" href="((?!http)[^"]+)">', css, h)
open(B + '/index.html', 'w', encoding='utf8').write(h)
h2 = h.replace(json.dumps(D['days'], ensure_ascii=False, separators=(',', ':')), '')
dung = []   # tranh giao diện còn dùng dạng tệp
for r, _, fs in os.walk(A):
    for f in fs:
        p = os.path.relpath(os.path.join(r, f), A)
        if p.split('.')[-1] in ('webp', 'png', 'svg', 'jpg') and not p.startswith('mau/') and (p not in day or p in h2): dung.append(p)
for p in dung: os.makedirs(os.path.dirname(f'{B}/{p}'), exist_ok=True); shutil.copy(f'{A}/{p}', f'{B}/{p}')
print(len(dung), 'tranh giao diện'); print(json.dumps(sorted(dung)))
