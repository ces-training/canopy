import sys, time
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools')
from gem_common import call, find_key
names = [l.split()[1] for l in open(sys.argv[1]) if l.startswith('BATCH')]
t0 = time.time(); done = set()
while len(done) < len(names) and time.time() - t0 < 25 * 60:
    for n in names:
        if n in done: continue
        st = str(find_key(call('GET', n, timeout=900), 'state') or '')
        if 'SUCCEEDED' in st: done.add(n); print('XONG', n, flush=True)
        elif any(x in st for x in ('FAILED', 'CANCELLED', 'EXPIRED')): done.add(n); print('LỖI', n, st, flush=True)
    time.sleep(20)
print('HET', len(done), '/', len(names))
