"""Làm lại vòng 2 cho các đoạn từ đơn lẻ còn nghi: 4 biến thể (lite/flash x có/không dấu câu cuối)."""
import json, os
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
D = json.load(open(f'{K}/seg_list.json')); S = D['segs']; R = json.load(open(f'{K}/asr3_ket_qua.json'))
LITE, FLASH = 'gemini-3.8-flash-lite-tts', 'gemini-3.8-flash-tts'
keys = []
for k, row in R.items():
    if any(v[0] == 'OK' for v in row.values()): continue
    voice, model, lang, text = S[k]
    if voice == 'Puck' or lang == 'vi': continue            # lời thầy Nam: nghi do máy nghe thiên lệch, không làm lại
    if lang == 'en' and k not in ('en_desp_a217d17bc7a8', 'en_desp_ce87f9d590c2'): continue   # các từ đồng âm (bee/tea/buy/by...) giữ nguyên
    keys.append(k)
reqs = {LITE: [], FLASH: []}; new = {}
for k in keys:
    voice, model, lang, text = S[k]
    for tag, mdl, dot in (('a', LITE, False), ('b', FLASH, False), ('c', LITE, True), ('d', FLASH, True)):
        t = text + ('。' if lang == 'zh' else '.') if dot and not text.rstrip().endswith(('。', '？', '！', '.', '?', '!')) else text
        if dot and t == text: continue
        kk = f'{k}__r2{tag}'; new[kk] = [voice, mdl, lang, t]
        reqs[mdl].append({'key': kk, 'contents': [{'role': 'user', 'parts': [{'text': t}]}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}}}})
S.update(new); json.dump(D, open(f'{K}/seg_list.json', 'w'), ensure_ascii=False)
os.makedirs(f'{K}/req_redo2', exist_ok=True)
for i, (m, rq) in enumerate(reqs.items(), 1):
    json.dump({'model': m, 'display_name': f'canopy-dot1-redo2-{i}', 'requests': rq}, open(f'{K}/req_redo2/req_redo2_{i:02d}.json', 'w'), ensure_ascii=False)
json.dump(keys, open(f'{K}/redo2_keys.json', 'w'))
print(len(keys), 'đoạn;', {m: len(r) for m, r in reqs.items()}); print([S[k][3] for k in keys])
