"""Chốt bản giọng cuối từng đoạn -> giong_wav_cuoi/<key>.wav. Quy tắc:
- gốc (a) đạt máy nghe (lite chấm mới, hoặc mô hình mạnh) -> giữ gốc
- gốc không đạt, bản làm lại r1 đạt -> dùng r1
- cả hai không đạt, biến thể vòng 2 đạt mô hình mạnh -> dùng biến thể đó (ưu tiên a,b,c,d)
- còn lại giữ gốc và ghi vào danh sách nghi."""
import json, os, shutil, wave, contextlib, collections
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
S = json.load(open(f'{K}/seg_list.json'))['segs']; redo = set(json.load(open(f'{K}/redo_keys.json')))
bad = {b[0]: b for b in json.load(open(f'{K}/asr_bad.json'))}
SER = ('chữ lệch cả 2 lần', 'thanh điệu lệch cả 2 lần')
def serious(k): b = bad.get(k); return bool(b) and (b[4] in SER or b[4].startswith('lệch') or b[4] == 'thiếu kết quả')
R3 = json.load(open(f'{K}/asr3_ket_qua.json')); R4 = json.load(open(f'{K}/asr4_ket_qua.json')) if os.path.exists(f'{K}/asr4_ket_qua.json') else {}
out = f'{K}/giong_wav_cuoi'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
chon = collections.Counter(); con_nghi = []
TAY = {'zh_zh-c_3848a1064ae1': 'zh_zh-c_3848a1064ae1__r2b'}   # 脏 zāng: máy nghe mạnh nghe đúng zāng; cờ THANH là do bảng pinyin chuẩn ghi sai zàng
for k in S:
    if '__' in k: continue
    pick = k
    if k in TAY: shutil.copy(f'{K}/giong_wav/{TAY[k]}.wav', f'{out}/{k}.wav'); chon['chọn tay'] += 1; continue
    if k in redo or k in R3:
        a_ok = (R3[k]['a'][0] == 'OK') if k in R3 and 'a' in R3[k] else not serious(k)
        b_ok = (R3[k]['b'][0] == 'OK') if k in R3 and 'b' in R3[k] else not serious(k + '__r1')
        if a_ok: chon['gốc đạt'] += 1
        elif b_ok and os.path.exists(f'{K}/giong_wav/{k}__r1.wav'): pick = k + '__r1'; chon['dùng bản làm lại 1'] += 1
        else:
            v = [t for t in 'abcd' if R4.get(f'{k}__r2{t}', ('',))[0] == 'OK']
            if v: pick = f'{k}__r2{v[0]}'; chon['dùng biến thể vòng 2'] += 1
            else: chon['vẫn nghi, giữ gốc'] += 1; con_nghi.append((k, S[k][2], S[k][3][:40]))
    shutil.copy(f'{K}/giong_wav/{pick}.wav', f'{out}/{k}.wav')
ngan = []
for k in S:
    if '__' in k: continue
    with contextlib.closing(wave.open(f'{out}/{k}.wav')) as w: d = w.getnframes() / w.getframerate()
    if d < 0.3: ngan.append((k, round(d, 2), S[k][3]))
json.dump({'chon': dict(chon), 'con_nghi': con_nghi, 'ngan': ngan}, open(f'{K}/chon_cuoi.json', 'w'), ensure_ascii=False, indent=0)
print(dict(chon)); print('còn nghi:', len(con_nghi), '| quá ngắn <0.3s:', len(ngan))
