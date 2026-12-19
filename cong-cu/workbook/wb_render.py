"""Chạy: python3 wb_render.py out/wb_u1_con.html out/Canopy_Workbook_U1_mau.pdf  → PDF + báo trang tràn + ảnh xem thử."""
import sys, os, asyncio
from playwright.sync_api import sync_playwright
src, dst = sys.argv[1], sys.argv[2]
FMT = sys.argv[3] if len(sys.argv) > 3 else 'A4'     # A4 (mặc định) hoặc A5 cho reader
SEL = sys.argv[4] if len(sys.argv) > 4 else '.page'   # reader dùng .rp
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto('file://' + os.path.abspath(src)); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(600)
    pg.evaluate('document.fonts.ready')
    res = pg.evaluate('''(sel) => [...document.querySelectorAll(sel)].map((p,i)=>{
        const over=[...p.children].filter(c=>c.getBoundingClientRect().bottom>p.getBoundingClientRect().bottom-14).map(c=>c.className);
        const kids=[...p.querySelectorAll('.ex')].map(e=>Math.round(e.getBoundingClientRect().height/3.78));
        return {i:i+1, sh:p.scrollHeight, ch:p.clientHeight, over, exh:kids};})''', SEL)
    bad = 0
    for r in res:
        flag = 'TRÀN' if (r['sh'] > r['ch'] + 1 or r['over']) else 'ok'
        if flag != 'ok': bad += 1
        print(r['i'], flag, 'scroll', r['sh'], 'client', r['ch'], 'ex(mm)', r['exh'], r['over'])
    pg.pdf(path=dst, format=FMT, print_background=True, margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'}, prefer_css_page_size=True)
    b.close()
print('trang tràn:', bad)
