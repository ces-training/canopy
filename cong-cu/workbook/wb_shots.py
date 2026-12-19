"""Chụp từng trang HTML ra PNG để soi: python3 wb_shots.py out/wb_u1_con.html out/shots [dpi-scale]"""
import sys, os
from playwright.sync_api import sync_playwright
src, d = sys.argv[1], sys.argv[2]; sc = float(sys.argv[3]) if len(sys.argv) > 3 else 1.3
os.makedirs(d, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 800, 'height': 1130}, device_scale_factor=sc)
    pg.goto('file://' + os.path.abspath(src)); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(500)
    for i, el in enumerate(pg.query_selector_all(sys.argv[4] if len(sys.argv) > 4 else '.page'), 1):
        el.screenshot(path=os.path.join(d, f'p{i:02d}.png'))
    b.close()
