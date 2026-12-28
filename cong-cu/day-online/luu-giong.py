# -*- coding: utf-8 -*-
"""Cắt lặng hai đầu, cân âm lượng về mức chung của web rồi ghi mp3 cho giọng vừa thu (thu-giong.py). python3 luu-giong.py"""
import json, os, subprocess, sys, importlib.util as u
from concurrent.futures import ThreadPoolExecutor
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv; sys.argv = ['x']; sp = u.spec_from_file_location('tg', H + '/thu-giong.py'); tg = u.module_from_spec(sp); sp.loader.exec_module(tg)
G = os.path.join(H, '..', '..', 'tai-nguyen/cp/giong/'); R = 24000
def mot(x):
    k, l, t = x; f = G + k + '.mp3'
    if os.path.exists(f): return 0
    a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f'{tg.W}/wav/{k}.wav', '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
    n = 240; e = np.sqrt([np.mean(a[i:i + n] ** 2) for i in range(0, len(a) - n, n)]); on = np.where(e > .006)[0]; a = a[max(0, on[0] * n - 1200):min(len(a), on[-1] * n + n + 3600)]
    v = a[abs(a) > .02]; g = .171 / np.sqrt(np.mean(v ** 2)); a = a * min(g, .95 / abs(a).max(), 4); m = min(len(a) // 4, 480); a[:m // 4] *= np.linspace(0, 1, m // 4); a[-m:] *= np.linspace(1, 0, m)
    af = ['-af', 'atempo=0.8'] if t == '目' else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', '-'] + af + ['-b:a', '64k', f], input=a.astype(np.float32).tobytes(), check=True, timeout=60); return 1
with ThreadPoolExecutor(6) as ex: print('đã ghi', sum(ex.map(mot, tg.ds())))
