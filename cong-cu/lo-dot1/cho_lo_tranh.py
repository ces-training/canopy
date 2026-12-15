"""Chờ và lấy kết quả các lô tranh. Khoá chỉ đọc từ biến môi trường (gem_common). Dừng ngay nếu gặp 402.
python3 -I cho_lo_tranh.py <file_ten_lo> <thu_muc_ra> [so_phut_toi_da]"""
import sys, time, os, json
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools')
from gem_common import call, find_key
from gem_batch import parse_results
names = [l.split()[1] for l in open(sys.argv[1]) if l.startswith('BATCH')]
out = sys.argv[2]; limit = float(sys.argv[3]) if len(sys.argv) > 3 else 90
done = {}; t0 = time.time()
while len(done) < len(names) and time.time() - t0 < limit * 60:
    for n in names:
        if n in done: continue
        r = call('GET', n, timeout=900)
        st = str(find_key(r, 'state') or '')
        if 'SUCCEEDED' in st:
            d = f'{out}/{n.split("/")[-1]}'
            saved = parse_results(r, d); done[n] = len(saved)
            print('XONG', n, len(saved), 'ảnh ->', d, flush=True)
        elif any(x in st for x in ('FAILED', 'CANCELLED', 'EXPIRED')):
            done[n] = -1; print('LỖI', n, st, str(r)[:400], flush=True)
    if len(done) < len(names): time.sleep(60)
print('TỔNG KẾT', json.dumps(done), 'sau', round((time.time() - t0) / 60, 1), 'phút', flush=True)
