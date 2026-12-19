"""Bài tiếng Anh Canopy Unit 1: MỖI BUỔI 2 TRANG A4, 9–10 bài, khoảng 40 câu (chị Duyên chọn 19/12/2026).
Đủ 5 phần đề Starters Đọc–Viết (P1 tick ✓✗, P2 yes/no, P3 xếp chữ, P4 điền từ trong khung, P5 đọc truyện trả lời 1–3 từ)
cộng bài nâng cao: viết câu từ từ cho sẵn, hoàn thành hội thoại không có khung từ, viết về mình, nối hỏi – đáp.
Một nguồn dữ liệu duy nhất: SESS (đề cho con) và answers() (đáp án cho bản của cô) cùng lấy từ đây nên không thể lệch nhau."""
import os, math
from wb_lib import *
import wb_u1 as U
from wb_u1 import TU, SUN, DAYPIC

SC = lambda c: f'tai-nguyen/canh/u1/sc_{c}.webp'
CAKE = 'tai-nguyen/tranh/cake.webp'
D = DAYPIC

# ------------------------------------------------------------------ dữ liệu 4 buổi
SESS = {
 3: dict(title='Days of the week', sub='Monday – Sunday · weekend · beach · pool', qr='u1-b3-tu', sticker=('bong', 34),
  page1=[
   ('lookwrite', 'Look and write. Choose a word from the box.', dict(
       box=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], ex=(D['Tuesday'], 'Tuesday'),
       items=[(D['Monday'], 'Monday'), (D['Wednesday'], 'Wednesday'), (D['Thursday'], 'Thursday'), (D['Friday'], 'Friday'), (D['Saturday'], 'Saturday')])),
   ('tick', 'Look and read. Put a tick (✓) or a cross (✗) in the box.', dict(
       ex=(D['Tuesday'], "It's Tuesday.", True),
       items=[(TU('beach'), "It's a beach.", True), (TU('pool'), "It's a shell.", False), (D['Thursday'], "It's Friday.", False),
              (D['Saturday'], "It's Saturday.", True), (TU('shell'), "It's a pool.", False)])),
   ('yesno', 'Look at the picture and read. Write yes or no.', dict(
       scene=SC('A6'), ex=("It's a sunny day.", True),
       items=[("They are on the beach.", True), ("There is a pool.", False), ("The boy has curly hair.", True),
              ("There are three children.", False), ("There is an umbrella.", True)])),
   ('letters', 'Look at the letters. Write the words.', dict(
       ex=(TU('pool'), 'pool'), items=[(TU('beach'), 'beach'), (TU('shell'), 'shell'), (TU('weekend'), 'weekend'), (SUN, 'Sunday'), (D['Saturday'], 'Saturday')])),
  ],
  page2=[
   ('gap', 'Read the story. Choose a word from the box.', dict(
       box=['weekend', 'lessons', 'beach', 'shells', 'Sunday', 'pool', 'Monday'], ex='weekend',
       parts=["It's Saturday! It's the ", '{ex}', ". No ", '{}', " today! I play on the ", '{}', " and find ", '{}', " in the sand. On ", '{}',
              ", I play by the ", '{}', "."], answers=['lessons', 'beach', 'shells', 'Sunday', 'pool'])),
   ('qa', 'Look at the pictures and read the story. Write 1, 2 or 3 words.', dict(
       pics=[SC('A4'), SC('A6'), SC('A7')],
       story="It's Saturday. Bông is happy. She and Leo go to the beach. They play with a red bucket and find some shells in the sand. "
             "On Sunday, they play by the pool. Leo says, \"I like the weekend!\"",
       ex=("What day is it?", 'Saturday'),
       items=[("Who goes to the beach with Bông?", 'Leo'), ("What do they play with?", 'a (red) bucket'), ("What do they find in the sand?", 'shells / some shells'),
              ("Where do they play on Sunday?", 'by the pool'), ("What does Leo like?", 'the weekend')])),
   ('order', 'Put the words in order. Write the sentences.', dict(
       ex=(["weekend", "the", "It's", "."], "It's the weekend."),
       items=[(["day", "What", "today", "is", "it", "?"], "What day is it today?"), (["on", "We", "beach", "the", "play", "."], "We play on the beach."),
              (["find", "I", "shells", "can", "."], "I can find shells."), (["by", "Let's", "the", "play", "pool", "."], "Let's play by the pool.")])),
   ('dialogue', 'Read and complete. Write a word on each line.', dict(
       scene=SC('A8'), lines=[('Leo', 'Hello, Bông! What {} is it today?'), ('Bông', "It's {}! It's the weekend!"), ('Leo', "Let's play on the {}."),
                              ('Bông', 'Hooray! See you on {}, Leo!')],
       answers=['day', 'Saturday (or Sunday)', 'beach (or pool)', 'Sunday'])),
   ('about', 'Write about you.', dict(
       prompts=["What day is it today? It's", "At the weekend, I", "My favourite day is"],
       answers=["(tên thứ hôm nay)", "(một việc em làm vào cuối tuần, ví dụ play, read, swim)", "(một thứ trong tuần)"])),
  ]),
 4: dict(title='Months of the year', sub='January · March · June · October · December · calendar · year', qr='u1-b4-tu', sticker=('leo', 34),
  page1=[
   ('lookwrite', 'Look and write. Choose a word from the box.', dict(
       box=['January', 'March', 'June', 'October', 'December', 'calendar', 'clock'], ex=(TU('january'), 'January'),
       items=[(TU('march'), 'March'), (TU('june'), 'June'), (TU('october'), 'October'), (TU('december'), 'December'), (TU('calendar'), 'calendar')])),
   ('tick', 'Look and read. Put a tick (✓) or a cross (✗) in the box.', dict(
       ex=(TU('june'), "It's June.", True),
       items=[(TU('clock'), "It's a clock.", True), (TU('calendar'), "The girl is looking at a clock.", False), (TU('october'), "It's March.", False),
              (TU('year'), "A year has twelve months.", True), (TU('january'), "It's June.", False)])),
   ('yesno', 'Look at the picture and read. Write yes or no.', dict(
       scene=SC('B4'), ex=("There is a calendar.", True),
       items=[("The boy is pointing at the calendar.", True), ("It is a clock.", False), ("There is a leaf on the calendar.", True),
              ("The girl has a red T-shirt.", True), ("The boy has a blue jacket.", False)])),
   ('letters', 'Look at the letters. Write the words.', dict(
       ex=(TU('clock'), 'clock'), items=[(TU('calendar'), 'calendar'), (TU('month'), 'month'), (TU('year'), 'year'), (TU('october'), 'October'), (TU('march'), 'March')])),
  ],
  page2=[
   ('gap', 'Read the story. Choose a word from the box.', dict(
       box=['calendar', 'year', 'months', 'month', 'October', 'June', 'Monday'], ex='calendar',
       parts=["Look at the ", '{ex}', "! A ", '{}', " has twelve ", '{}', ". What ", '{}', " is it now? It's ", '{}', ". Bông's birthday is in ", '{}', "."],
       answers=['year', 'months', 'month', 'October', 'June'])),
   ('qa', 'Look at the pictures and read the story. Write 1, 2 or 3 words.', dict(
       pics=[SC('B2'), SC('B3'), SC('B4')],
       story="Bông and her friends count the months. They hold up a big board with twelve boxes. \"Twelve months!\" they shout. "
             "Then the teacher asks, \"What month is it now?\" Leo points at the calendar. There is a leaf on it. \"It's October!\" says Leo.",
       ex=("How many months are in a year?", 'twelve'),
       items=[("What do the children hold up?", 'a (big) board'), ("Who asks, \"What month is it now?\"", 'the teacher'), ("What month is it now?", 'October'),
              ("Who points at the calendar?", 'Leo'), ("What is on the calendar?", 'a leaf')])),
   ('order', 'Put the words in order. Write the sentences.', dict(
       ex=(["calendar", "the", "at", "Look", "."], "Look at the calendar."),
       items=[(["month", "What", "is", "it", "?"], "What month is it?"), (["October", "It's", "now", "."], "It's October now."),
              (["has", "A", "months", "twelve", "year", "."], "A year has twelve months."), (["many", "How", "months", "?"], "How many months?")])),
   ('dialogue', 'Read and complete. Write a word on each line.', dict(
       scene=SC('B4'), lines=[('Leo', 'Look at the calendar! What {} is it?'), ('Bông', "It's {}."), ('Leo', 'How many {} are in a year?'), ('Bông', '{} months!')],
       answers=['month', 'October', 'months', 'Twelve'])),
   ('about', 'Write about you.', dict(
       prompts=["What month is it now? It's", "My birthday is in", "My favourite month is"],
       answers=["(tên tháng hiện tại)", "(tên một tháng)", "(tên một tháng)"])),
  ]),
 5: dict(title='What time is it?', sub="o'clock · what time · minutes · cake", qr='u1-b5-tu', sticker=('leo', 30),
  page1=[
   ('lookwrite', 'Look and write. Choose a word from the box.', dict(
       box=["seven o'clock", "twelve o'clock", "one o'clock", "two o'clock", 'cake', 'clock', 'minutes'], ex=(TU('clock'), 'clock'),
       items=[(TU('seven_o_clock'), "seven o'clock"), (TU('twelve_o_clock'), "twelve o'clock"), (TU('one_o_clock'), "one o'clock"),
              (TU('two_o_clock'), "two o'clock"), (CAKE, 'cake')])),
   ('listen', 'Listen and write a number.', dict(
       qr='u1-b5-nghe', ex=(TU('what_time'), "It's", "o'clock.", '7'),
       items=[(TU('what_time'), "Now it's", "o'clock.", '2'), (CAKE, 'Cake time: at', "o'clock.", '12'), (TU('clock'), "It's not two o'clock. It's", "o'clock.", '1'),
              (TU('year'), 'A year has', 'months.', '12'), (TU('time'), 'Wait', 'minutes.', '5')])),
   ('tick', 'Look and read. Put a tick (✓) or a cross (✗) in the box.', dict(
       ex=(TU('seven_o_clock'), "It's seven o'clock.", True),
       items=[(TU('twelve_o_clock'), "It's twelve o'clock.", True), (TU('two_o_clock'), "It's one o'clock.", False), (TU('one_o_clock'), "It's two o'clock.", False),
              (TU('what_time'), "They are at school.", True), (CAKE, "It's a clock.", False)])),
   ('yesno', 'Look at the picture and read. Write yes or no.', dict(
       scene=SC('R2'), ex=("There is a clock.", True),
       items=[("It's seven o'clock.", True), ("The mother has short hair.", False), ("Bông is wearing pink pyjamas.", True),
              ("The woman is pointing at a calendar.", False), ("They are in the kitchen.", True)])),
  ],
  page2=[
   ('letters', 'Look at the letters. Write the words.', dict(
       ex=(TU('time'), 'time'), items=[(TU('clock'), 'clock'), (CAKE, 'cake'), (TU('minutes'), 'minutes'), (TU('seven_o_clock'), 'seven'), (TU('twelve_o_clock'), 'twelve')])),
   ('gap', 'Read the story. Choose a word from the box.', dict(
       box=['clock', 'time', 'seven', 'minutes', 'twelve', 'cake', 'Monday'], ex='clock',
       parts=["Bông looks at the ", '{ex}', ". What ", '{}', " is it? It's ", '{}', " o'clock! Oh no! Five ", '{}', ", Bông! At ", '{}', " o'clock, we have some ", '{}', "."],
       answers=['time', 'seven', 'minutes', 'twelve', 'cake'])),
   ('qa', 'Look at the pictures and read the story. Write 1, 2 or 3 words.', dict(
       pics=[SC('R3'), SC('R2'), SC('C3')],
       story="Bông wakes up in her bed. \"What time is it, Mom?\" she asks. \"Look at the clock. It's seven o'clock,\" says Mom. \"Oh no!\" says Bông. "
             "\"Five minutes, Bông! Time for school!\" says Mom. At twelve o'clock, the teacher and the children have some cake at school.",
       ex=("Who does Bông ask?", 'Mom'),
       items=[("What does Mom say to look at?", 'the clock'), ("What time is it?", "seven o'clock"), ("What does Bông say?", 'Oh no!'),
              ("What time do they have the cake?", "twelve o'clock"), ("Where do they have the cake?", 'at school')])),
   ('order', 'Put the words in order. Write the sentences.', dict(
       ex=(["time", "What", "is", "it", "?"], "What time is it?"),
       items=[(["o'clock", "It's", "seven", "."], "It's seven o'clock."), (["at", "Look", "clock", "the", "."], "Look at the clock."),
              (["have", "We", "cake", "some", "."], "We have some cake."), (["is", "two", "It", "o'clock", "."], "It is two o'clock.")])),
   ('dialogue', 'Read and complete. Write a word on each line.', dict(
       scene=SC('R7'), lines=[('Bông', 'What {} is it, Mom?'), ('Mom', 'Look at the {}. It is seven {}.'), ('Bông', 'Oh {}!')],
       answers=['time', 'clock', "o'clock", 'no'])),
  ]),
 6: dict(title='Review · Time & Date 1', sub='days · months · time', qr='u1-b6-tu', sticker=('bong', 34),
  page1=[
   ('tick', 'Look and read. Put a tick (✓) or a cross (✗) in the box.', dict(
       ex=(TU('look_at_the_calendar'), "The boy is looking at the calendar.", True),
       items=[(TU('two_o_clock'), "It's one o'clock.", False), (TU('june'), "It's June.", True), (TU('weekend'), "They are at the beach.", False),
              (D['Friday'], "It's Friday.", True), (TU('calendar'), "The girl is looking at a clock.", False)])),
   ('yesno', 'Look at the picture and read. Write yes or no.', dict(
       scene=SC('R5'), sw=32, ex=("There is a calendar.", True),
       items=[("The woman is pointing at the calendar.", True), ("Bông is wearing a red T-shirt.", False), ("There is a clock.", False),
              ("Bông has a ponytail.", True), ("The woman has long hair.", True)])),
   ('letters', 'Look at the letters. Write the words.', dict(
       ex=(TU('year'), 'year'), items=[(TU('weekend'), 'weekend'), (TU('calendar'), 'calendar'), (TU('minutes'), 'minutes'), (D['Monday'], 'Monday'), (TU('december'), 'December')])),
   ('gap', 'Read the story. Choose a word from the box.', dict(
       box=['Friday', 'weekend', 'clock', 'minutes', 'October', 'year', 'Monday'], ex='Friday',
       parts=["It's ", '{ex}', " today. Tomorrow is the ", '{}', "! Leo looks at the ", '{}', ". It's twelve o'clock. Five ", '{}',
              " to cake time! What month is it? It's ", '{}', ". There are twelve months in a ", '{}', "."],
       answers=['weekend', 'clock', 'minutes', 'October', 'year'])),
   ('match', 'Read and match.', dict(
       pairs=[("What day is it today?", "It's Monday."), ("What month is it?", "It's October."), ("What time is it?", "It's seven o'clock."), ("How many months?", "Twelve months!")],
       order=[2, 0, 3, 1])),
  ],
  page2=[
   ('qa', 'Look at the pictures and read the story. Write 1, 2 or 3 words.', dict(
       pics=[SC('R1'), SC('R5'), SC('R4')],
       story="Bông jumps out of bed. \"It's Sunday! No school!\" she says. Mom points at the calendar. \"No, Bông. It's Monday. Look at the calendar,\" says Mom. "
             "Then Bông looks at the clock. It's seven o'clock. \"Oh no!\" says Bông.",
       ex=("Who jumps out of bed?", 'Bông'),
       items=[("What day does Bông think it is?", 'Sunday'), ("What does Mom point at?", 'the calendar'), ("What day is it?", 'Monday'),
              ("What time is it?", "seven o'clock"), ("What does Bông say at the end?", 'Oh no!')])),
   ('order', 'Put the words in order. Write the sentences.', dict(
       ex=(["calendar", "the", "at", "Look", "."], "Look at the calendar."),
       items=[(["month", "What", "it", "is", "?"], "What month is it?"), (["time", "What", "it", "is", "?"], "What time is it?"),
              (["Monday", "It's", "today", "."], "It's Monday today."), (["has", "A", "year", "twelve", "months", "."], "A year has twelve months.")])),
   ('dialogue', 'Read and complete. Write a word on each line.', dict(
       scene=SC('R1'), lines=[('Bông', 'Mom, what {} is it today?'), ('Mom', 'Look at the {}.'), ('Bông', "Oh, I know! It's {}."), ('Mom', 'Well done! Now look at the {}.')],
       answers=['day', 'calendar', 'Monday', 'clock'])),
   ('about', 'Write about you.', dict(
       prompts=["What day is it today? It's", "What month is it? It's", "What time is it? It's"],
       answers=["(thứ hôm nay)", "(tháng hiện tại)", "(giờ chẵn, ví dụ seven o'clock)"])),
  ]),
}

# ------------------------------------------------------------------ bộ dựng từng dạng bài
def pw(p, sq=14, strip=19):
    return strip if ('/cp/tu/' in p and os.path.basename(p).split('.')[0] in STRIPS) else sq

def num(k): return f'<b style="font:800 10pt Baloo 2;color:#B8141C;margin-right:1mm">{k}</b>'
def exm(): return '<span class="exm">example</span>'
def uline(h=6.8): return f'<div style="border-bottom:.3mm solid #444;height:{h}mm"></div>'

def r_lookwrite(d):
    bank = '<div class="bank">' + ''.join(f'<span>{E(w)}</span>' for w in d['box']) + '</div>'
    cells = ''; k = 0
    for kind, (pic, word) in [('ex', d['ex'])] + [('i', x) for x in d['items']]:
        if kind == 'ex': lab, row = exm(), wrow(word, 'model', w=56, h=9.4)
        else: k += 1; lab, row = num(k), wrow('', 'blank', w=56, h=9.4)
        cells += f'<div class="item"><div style="flex:none;width:11mm;text-align:center">{lab}</div>{img(pic, pw(pic, 14, 19))}<div style="flex:1;min-width:0">{row}</div></div>'
    return bank + f'<div class="g2" style="gap:.8mm 3mm">{cells}</div>'

def r_tick(d):
    cells = ''; k = 0
    for kind, (pic, sent, ok) in [('ex', d['ex'])] + [('i', x) for x in d['items']]:
        if kind == 'ex': lab, box = exm(), tickbox('y' if ok else 'n')
        else: k += 1; lab, box = num(k), tickbox(None)
        cells += f'<div class="item">{img(pic, pw(pic, 13, 18))}<div class="sent" style="flex:1">{lab}{E(sent)}</div>{box}</div>'
    return f'<div class="g2" style="gap:1.6mm 4mm">{cells}</div>'

def r_yesno(d):
    rows = ''; k = 0
    for kind, (s, ok) in [('ex', d['ex'])] + [('i', x) for x in d['items']]:
        if kind == 'ex':
            lab = exm(); line = f'<span style="font:700 10.5pt Andika;color:#0b6e6a;border-bottom:.3mm solid #444;padding:0 3mm">{"yes" if ok else "no"}</span>'
        else:
            k += 1; lab = num(k); line = '<span class="gap s" style="min-width:15mm"></span>'
        rows += f'<div style="display:flex;align-items:center;gap:2mm;margin:.8mm 0"><div class="sent" style="flex:1;font-size:10pt">{lab}{E(s)}</div>{line}</div>'
    return f'<div style="display:flex;gap:4mm;align-items:center">{img(d["scene"], d.get("sw", 41))}<div style="flex:1">{rows}</div></div>'

def r_letters(d):
    cells = ''; k = 0
    for i, (kind, (pic, word)) in enumerate([('ex', d['ex'])] + [('i', x) for x in d['items']]):
        letters = scr_boxes(word, 11 + i)
        if kind == 'ex': lab, ans = exm(), filled_boxes(word)
        else: k += 1; lab, ans = num(k), boxes(len(word.replace(' ', '')))
        cells += (f'<div class="item">{img(pic, pw(pic, 12, 18))}<div style="display:flex;flex-direction:column;gap:1mm">'
                  f'<div style="display:flex;align-items:center">{lab}{letters}</div>{ans}</div></div>')
    return f'<div class="g2" style="gap:1.4mm 4mm">{cells}</div>'

def r_gap(d): return U.fill_gaps(d['box'], d['parts'], d['ex'])

def r_qa(d):
    pics = ''.join(f'<div style="position:relative">{img(p, 20)}<span style="position:absolute;left:.6mm;top:.6mm;width:5mm;height:5mm;border-radius:50%;background:#E3262E;color:#fff;font:800 8pt Baloo 2;display:flex;align-items:center;justify-content:center">{i}</span></div>'
                   for i, p in enumerate(d['pics'], 1))
    top = (f'<div style="display:flex;gap:2.4mm;align-items:center"><div style="display:flex;gap:1.6mm;flex:none">{pics}</div>'
           f'<div class="sent" style="font-size:9.4pt;line-height:1.3;flex:1">{E(d["story"])}</div></div>')
    cells = ''; k = 0
    for kind, (q, a) in [('ex', d['ex'])] + [('i', x) for x in d['items']]:
        if kind == 'ex':
            lab = exm(); ans = f'<div style="border-bottom:.3mm solid #444;height:5.9mm;font:700 10pt Andika;color:#0b6e6a;padding-left:1mm">{E(a)}</div>'
        else:
            k += 1; lab = num(k); ans = uline(5.9)
        cells += f'<div><div class="sent" style="font-size:9.6pt">{lab}{E(q)}</div>{ans}</div>'
    return top + f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:.6mm 5mm;margin-top:1.4mm">{cells}</div>'

def r_order(d):
    def chips(words): return ''.join(f'<span style="border:.3mm solid #c9a227;background:#FFF4CC;border-radius:1.6mm;padding:.3mm 1.8mm;font:700 9.4pt Andika">{E(w)}</span>' for w in words)
    words, sent = d['ex']
    exr = (f'<div style="display:flex;gap:3mm;align-items:center;margin-bottom:1.2mm">{exm()}<div style="display:flex;flex-wrap:wrap;gap:1.1mm">{chips(words)}</div>'
           f'<span style="margin-left:auto;font:700 10pt Andika;color:#0b6e6a;border-bottom:.3mm solid #444;padding:0 2mm">{E(sent)}</span></div>')
    cells = ''
    for k, (words, sent) in enumerate(d['items'], 1):
        cells += (f'<div><div style="display:flex;flex-wrap:wrap;gap:1.1mm;align-items:center;margin-bottom:.4mm">{num(k)}{chips(words)}</div>'
                  f'{wrow("", "blank", w=82, h=8.4)}</div>')
    return exr + f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.2mm 5mm">{cells}</div>'

def r_dialogue(d):
    n = 0; rows = ''
    for who, text in d['lines']:
        parts = text.split('{}'); s = ''
        for i, p in enumerate(parts):
            s += E(p)
            if i < len(parts) - 1: n += 1; s += f'<span class="gap" style="min-width:21mm"><b>{n}</b></span>'
        col = {'Bông': '#E3262E', 'Leo': '#1FA5A0', 'Mom': '#B8741C'}.get(who, '#555')
        rows += (f'<div style="display:flex;gap:2mm;align-items:baseline;margin:1mm 0"><span style="flex:none;width:12mm;font:800 9.6pt Baloo 2;color:{col}">{who}</span>'
                 f'<div class="sent" style="flex:1;line-height:1.7">{s}</div></div>')
    return f'<div style="display:flex;gap:4mm;align-items:center">{img(d["scene"], 25)}<div style="flex:1">{rows}</div></div>'

def r_about(d):
    out = ''.join(f'<div class="sent" style="margin:.6mm 0 .2mm">{E(p)}</div>{wrow("", "blank", w=168, h=8.8)}' for p in d['prompts'])
    return narrow(out, 150)

def r_match(d):
    qa, order = d['pairs'], d['order']; m = ''
    for i, (q, _) in enumerate(qa):
        a = qa[order[i]][1]
        m += (f'<div class="c" style="min-height:7.4mm;justify-content:flex-end"><div class="sent">{E(q)}</div><span class="dot"></span></div>'
              f'<div class="c r" style="min-height:7.4mm"><span class="dot"></span><div class="sent">{E(a)}</div></div>')
    return f'<div class="match" style="column-gap:26mm">{m}</div>'

def r_listen(d):
    rows = ''; k = 0
    for kind, (pic, pre, post, ans) in [('ex', d['ex'])] + [('i', x) for x in d['items']]:
        if kind == 'ex':
            lab = exm(); blank = f'<span class="gap s" style="min-width:11mm;text-align:center;font:700 11pt Andika;color:#0b6e6a">{ans}</span>'
        else:
            k += 1; lab = num(k); blank = '<span class="gap s" style="min-width:11mm"></span>'
        rows += f'<div class="item">{img(pic, 14)}<div class="sent">{lab}{E(pre)} {blank} {E(post)}</div></div>'
    return f'<div class="g2" style="gap:1.2mm 4mm">{rows}</div>'

def r_hands(d):
    hands = ''.join(f'<div class="it-c">{U.clock_blank(24)}<div class="sent" style="font-size:10pt">It\'s {t}.</div></div>' for t in d['times'])
    return f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm">{hands}</div>'

R = {'lookwrite': r_lookwrite, 'tick': r_tick, 'yesno': r_yesno, 'letters': r_letters, 'gap': r_gap, 'qa': r_qa, 'order': r_order,
     'dialogue': r_dialogue, 'about': r_about, 'match': r_match, 'listen': r_listen, 'hands': r_hands}

def en_page(sess, part):
    S = SESS[sess]; key = 'page1' if part == 1 else 'page2'
    first = 1 if part == 1 else len(S['page1']) + 1
    out = ''
    for i, (kind, title, d) in enumerate(S[key]):
        n = first + i; last = (i == len(S[key]) - 1)
        qh = qr(d['qr'], 'Listen', '听一听', 'Part 2') if kind == 'listen' else ''
        body = R[kind](d)
        if kind == 'about':
            out += ex(n, title, body, flex=True, deco=sticker(*S['sticker'], right=7, bottom=1.5))
        else:
            out += ex(n, title, body, qr_html=qh)
    sub = S['sub'] if part == 1 else 'Read and write'
    return page(out, S['title'], sub, sess, qr_html=qr(S['qr'], 'Listen', '听一听') if part == 1 else '', foot=f'Session {sess} · English {part}/2')

def en_pages(sess): return [en_page(sess, 1), en_page(sess, 2)]

# ------------------------------------------------------------------ đáp án cho bản của cô
def answers(sess):
    """[(số bài, tên dạng, [đáp án từng câu])] theo đúng thứ tự trên trang."""
    S = SESS[sess]; out = []; n = 0
    for key in ('page1', 'page2'):
        for kind, title, d in S[key]:
            n += 1
            if kind == 'lookwrite': a = [w for _, w in d['items']]
            elif kind == 'tick': a = ['✓' if ok else '✗' for _, _, ok in d['items']]
            elif kind == 'yesno': a = ['yes' if ok else 'no' for _, ok in d['items']]
            elif kind == 'letters': a = [w for _, w in d['items']]
            elif kind == 'gap': a = d['answers']
            elif kind == 'qa': a = [x for _, x in d['items']]
            elif kind == 'order': a = [s for _, s in d['items']]
            elif kind == 'dialogue': a = d['answers']
            elif kind == 'about': a = d['answers']
            elif kind == 'match': a = [f'{q} → {an}' for q, an in d['pairs']]
            elif kind == 'listen': a = [x[3] for x in d['items']]
            elif kind == 'hands': a = [f"{t}: kim giờ chỉ số {w}, kim phút chỉ 12" for t, w in zip(d['times'], ['5', '10', '3'])]
            out.append((n, kind, a))
    return out

NAMES = {'lookwrite': 'Look and write (chọn từ trong khung)', 'tick': 'Starters Đọc–Viết P1 · tick ✓ ✗', 'yesno': 'Starters Đọc–Viết P2 · yes / no (tranh cảnh)',
         'letters': 'Starters Đọc–Viết P3 · xếp chữ cái', 'gap': 'Starters Đọc–Viết P4 · điền từ trong khung', 'qa': 'Starters Đọc–Viết P5 · đọc truyện, trả lời 1–3 từ',
         'order': 'Nâng cao · sắp xếp từ thành câu', 'dialogue': 'Nâng cao · hoàn thành hội thoại (không có khung từ)', 'about': 'Nâng cao · viết về em',
         'match': 'Nối câu hỏi – câu trả lời', 'listen': 'Starters Nghe P2 · nghe và viết số', 'hands': 'Đọc và vẽ kim đồng hồ'}

if __name__ == '__main__':
    for s in SESS:
        print(s, sum(len(x[2].get('items', [])) + (1 if 'ex' in x[2] else 0) * 0 for k in ('page1', 'page2') for x in SESS[s][k]), 'câu (không tính ví dụ)')
