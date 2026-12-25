"""Seven Days / 一个星期七天 – buổi 3. Giai điệu Oh My Darling, Clementine (dân gian Mỹ, hết bản quyền), Rê trưởng, 3/4.
Mỗi mục: (chữ hiện, âm cho máy hát, [(nốt, phách)...]). Âm Anh: ARPAbet nối bằng '-'; âm Trung: pinyin + số thanh (ghi thanh như từ điển, biến điệu ghi thanh đọc thật; máy không có ge5 nên dùng ge4)."""
D4, A3, FS4, A4, G4, E4, CS4 = 62, 57, 66, 69, 67, 64, 61
EN = [
 [("Mon", 'M-AH1-N', [(D4, .5)]), ("day, ", 'D-EY2', [(D4, .5)]), ("Tues", 'T-UW1-Z', [(D4, 1)]), ("day, ", 'D-EY2', [(A3, 1)]), ("Wednes", 'W-EH1-N-Z', [(FS4, .5)]), ("day, ", 'D-EY2', [(FS4, .5)]), ("Thurs", 'TH-ER1-Z', [(FS4, 1)]), ("day,", 'D-EY2', [(D4, 1)])],
 [("Fri", 'F-R-AY1', [(D4, .5)]), ("day, ", 'D-EY2', [(FS4, .5)]), ("Sat", 'S-AE1', [(A4, 1)]), ("ur", 'T-ER0', [(A4, .5)]), ("day ", 'D-EY2', [(A4, .5)]), ("and ", 'AE1-N-D', [(G4, .5), (FS4, .5)]), ("Sun", 'S-AH1-N', [(E4, 1)]), ("day,", 'D-EY2', [(E4, 1)])],
 [("sev", 'S-EH1', [(E4, .5)]), ("en ", 'V-AH0-N', [(FS4, .5)]), ("days ", 'D-EY1-Z', [(G4, 1)]), ("and ", 'AE1-N-D', [(G4, 1)]), ("then ", 'DH-EH1-N', [(FS4, .5)]), ("a", 'AH0', [(E4, .5)]), ("gain:", 'G-EH1-N', [(FS4, 1), (D4, 1)])],
 [("What ", 'W-AH1-T', [(D4, .5)]), ("day ", 'D-EY1', [(FS4, .5)]), ("is ", 'IH1-Z', [(E4, 1)]), ("it? ", 'IH1-T', [(A3, 1)]), ("It ", 'IH1-T', [(CS4, .5)]), ("is ", 'IH1-Z', [(E4, .5)]), ("Mon", 'M-AH1-N', [(D4, 1)]), ("day!", 'D-EY2', [(D4, 1)])]]
ZH = [
 [("星", 'xing1', [(D4, .5)]), ("期", 'qi1', [(D4, .5)]), ("一", 'yi1', [(D4, 1)]), ("二", 'er4', [(A3, 1)]), ("三", 'san1', [(FS4, .5)]), ("四", 'si4', [(FS4, .5)]), ("五，", 'wu3', [(FS4, 1), (D4, 1)])],
 [("星", 'xing1', [(D4, .5)]), ("期", 'qi1', [(FS4, .5)]), ("六", 'liu4', [(A4, 1)]), ("和", 'he2', [(A4, 1)]), ("星", 'xing1', [(G4, .5)]), ("期", 'qi1', [(FS4, .5)]), ("天，", 'tian1', [(E4, 2)])],
 [("一", 'yi2', [(E4, .5)]), ("个", 'ge4', [(FS4, .5)]), ("星", 'xing1', [(G4, 1)]), ("期", 'qi1', [(G4, 1)]), ("有", 'you3', [(FS4, .5)]), ("七", 'qi1', [(E4, .5)]), ("天，", 'tian1', [(FS4, 1), (D4, 1)])],
 [("今", 'jin1', [(D4, .5)]), ("天", 'tian1', [(FS4, .5)]), ("星", 'xing1', [(E4, .5)]), ("期", 'qi1', [(E4, .5)]), ("几？", 'ji3', [(A3, 1)]), ("星", 'xing1', [(CS4, .5)]), ("期", 'qi1', [(E4, .5)]), ("一！", 'yi1', [(D4, 2)])]]
PYZ = ["Xīngqī yī èr sān sì wǔ,", "xīngqīliù hé xīngqītiān,", "yí ge xīngqī yǒu qī tiān,", "jīntiān xīngqī jǐ? Xīngqīyī!"]
CHORD = ['D', 'D', 'D', 'A', 'A', 'D', 'A', 'D']
BAI = dict(ma='u1-seven-days', bpm=100, ten=dict(en='Seven Days', zh='一个星期七天'),
  tu=[(e, z, 'cp/tu/' + (e.lower() if e != 'Sunday' else 'on_sunday')) for e, z in zip('Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(), '星期一 星期二 星期三 星期四 星期五 星期六 星期天'.split())]
     + [('week', '星期', 'cp/tu/week'), ('What day is it today?', '今天星期几？', 'cp/tu/what_day')])
