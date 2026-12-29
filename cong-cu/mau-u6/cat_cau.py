"""Cắt câu lẻ từ clip sách đã thu (0 đồng), nghe lại bằng faster-whisper. Dùng: cat_cau.lam(thư mục ra) -> {(l, câu): tệp}"""
import json, os, re, wave, subprocess, numpy as np
W = os.environ.get('GS', '/tmp/claude-0/s/250010202848/scratchpad/giong-sach')
# (clip gốc, số câu trong clip, câu thứ mấy, lời câu lẻ)
C = [('en_H_969ba47c15', 2, 0, 'He is a driver!'), ('zh_H_65a1ba78b3', 2, 0, '他是司机！'), ('en_H_41bc9f5f8b', 2, 0, 'He is a chef!'), ('en_H_41bc9f5f8b', 2, 1, 'He works at the restaurant.'),
     ('zh_H_5de726a64a', 2, 0, '他是厨师！'), ('en_H_ea48e46548', 2, 0, 'He is a farmer!'), ('en_H_ea48e46548', 2, 1, 'He works with the ducks.'), ('zh_H_0c2e8f93a3', 2, 0, '他是农民！'), ('zh_H_0c2e8f93a3', 2, 1, '他和鸭子一起工作。'),
     ('en_H_b57e1577fd', 2, 0, 'She is a nurse!'), ('zh_H_42849537e7', 2, 0, '她是护士！'), ('en_H_4f71c1812f', 2, 0, 'She is a dentist!'),
     ('en_H_9aa58cf831', 3, 2, 'What does he do?'), ('en_H_1792b104f5', 3, 2, 'What does she do?'), ('zh_H_a7dc0404ca', 3, 2, '她做什么工作？'),
     ('en_D_2b6fcb491c', 3, 2, "This isn't my bag!"), ('zh_H_447afd168b', 1, 0, '这不是我的包！'),
     ('en_D_2b6fcb491c', 1, 0, "Oh dear! A white hat! This isn't my bag!"), ('zh_D_19b292200b', 1, 0, '哎呀！白色的帽子！这不是我的包！'), ('en_M_82f440cfa2', 1, 0, "Oh dear! Books and pencils! This isn't my bag!"), ('zh_M_8bc4fa8609', 1, 0, '哎呀！书和铅笔！这不是我的包！')]
# cắt từ câu dài đã thu trên web (F:ngôn ngữ:tệp)
C += [('F:en:en_a991a7673e', 3, 1, 'My older brother is a student.'),
      ('F:zh:zh_d6dec21a94', 4, 3, '我哥哥是学生。'),
      ('F:en:en_7539960241', 4, 0, 'He is a doctor.'),
      ('F:en:en_71bcbedfae', 3, 2, 'On Monday morning, my dad goes to the hospital to work.'),
      ('F:zh:zh_8907bf88dc', 3, 2, '星期一早上，我爸爸去医院工作，他是医生。'),
      ('F:en:en_7539960241', 4, 3, 'My older sister is a chef.'),
      ('F:en:en_d8cb88ea01', 2, 0, 'She works at a restaurant.'),
      ('F:zh:zh_67e6a3bea8', 2, 1, '我姐姐是厨师，她在饭店工作。'),
      ('F:zh:zh_801c410ed5', 2, 1, '我哥哥走路去公园。')]
GHEP = [('en', 'On Monday morning, my dad goes to the hospital to work. He is a doctor.', ['On Monday morning, my dad goes to the hospital to work.', 'He is a doctor.']),
        ('en', 'My older sister is a chef. She works at a restaurant.', ['My older sister is a chef.', 'She works at a restaurant.'])]
def mo_mp3(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ar', '24000', '-ac', '1', '-'], capture_output=True, check=True).stdout, np.int16).astype(float)
def mo(k):
    if k[:2] == 'F:':
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tai-nguyen/cp/giong', k[5:] + '.mp3'), '-f', 's16le', '-ar', '24000', '-ac', '1', '-'], capture_output=True, check=True).stdout
        return 24000, np.frombuffer(r, np.int16).astype(float)
    w = wave.open(f'{W}/wav/{k}.wav'); return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
def lam(ra, nghe=False):
    o = {}; os.makedirs(ra, exist_ok=True); M = None; loi = []
    for k, n, i, t in C:
        sr, a = mo(k); h = int(.01 * sr)
        e = np.array([np.sqrt((a[j:j + h] ** 2).mean()) for j in range(0, len(a) - h, h)]); im = e < max(e.max() * .03, 40); act = np.where(~im)[0]; s, z = act[0], act[-1]; g = []; j = s
        while j <= z:
            if im[j]:
                q = j
                while im[q]: q += 1
                g.append((q - j, j, q)); j = q
            else: j += 1
        g = sorted(sorted(g, reverse=True)[:n - 1], key=lambda x: x[1]); cut = [s] + sum([[x[1], x[2]] for x in g], []) + [z + 1]
        b = a[max(0, (cut[2 * i] - 6) * h):min(len(a), (cut[2 * i + 1] + 14) * h)]; l = k[2:4] if k[:2] == 'F:' else k[:2]; f = f'{ra}/c-{l}-{C.index((k, n, i, t)):02}.mp3'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', 'afade=t=in:d=0.02,areverse,afade=t=in:d=0.05,areverse', '-b:a', '64k', f], input=b.astype(np.int16).tobytes(), check=True); o[l, t] = f
        if nghe:
            if M is None: from faster_whisper import WhisperModel; M = WhisperModel('small', compute_type='int8')
            r = ''.join(x.text for x in M.transcribe(np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ar', '16000', '-ac', '1', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768, language=l)[0]).strip(); c = lambda s: re.sub(r'[^\w\u4e00-\u9fff]', '', s.lower())
            print(l, round(len(b) / sr, 2), t, '→', r, '' if c(r) == c(t) else '  <<<')
    for n, (l, t, P) in enumerate(GHEP):   # ghép hai câu đã cắt, cách nhau 0,35 giây
        f = f'{ra}/c-{l}-g{n}.mp3'; a = np.concatenate([np.concatenate([mo_mp3(o[l, x]), np.zeros(8400)]) for x in P])[:-8400]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', '-', '-b:a', '64k', f], input=a.astype(np.int16).tobytes(), check=True); o[l, t] = f
    return o
if __name__ == '__main__': lam('/tmp/claude-0/s/250010202848/scratchpad/cau-le', True)