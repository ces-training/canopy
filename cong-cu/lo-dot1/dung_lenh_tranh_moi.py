"""Dựng bộ lệnh vẽ tranh đợt 1 theo NHU CẦU THẬT của web (không gọi API).
Đầu vào: web_thieu.json (491 thẻ chưa có tranh), phan_loai_cuoi.json (đã duyệt), img_jobs.json cũ (ô đã có lệnh), ref_canopy.jpg.
Đầu ra: lenh_tranh_moi.json (các tờ 3x3) + bang_ghep_tranh.json (ô -> tên file web sẽ tìm, tai-nguyen/cp/tu/<slug>.webp).
"""
import json, re, hashlib, sys
D = '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1'
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
W = json.load(open(f'{K}/web_thieu.json', encoding='utf8'))
P = json.load(open(f'{K}/phan_loai_cuoi.json', encoding='utf8'))
OLD = json.load(open(f'{D}/img_jobs.json', encoding='utf8'))


def slug(s):  # giống slug() trong build_canopy.py
    s = re.sub(r"[^a-z0-9]+", '_', s.lower()).strip('_')
    return s or hashlib.md5(s.encode()).hexdigest()[:8]


def N(t):
    return re.sub(r'[!.?\s]+$', '', t.lower()).strip()


cards = [x['k'].split('|', 1)[1] for x in W['img']]          # chữ en (hoặc zh) của 491 thẻ
prog = set(P['prog']); draw = list(P['draw']); absr = set(P['abs'])
# 2 thẻ chữ cái: để chương trình dựng chữ A B C cho đúng (AI không vẽ chữ chuẩn)
MOVE_PROG = {'alphabet', 'spell'}
prog |= MOVE_PROG; draw = [d for d in draw if d not in MOVE_PROG]

# tên thẻ sạch cho 4 thẻ web đang lẫn ghi chú soạn bài vào chữ hiển thị (xem ghi chú lỗi)
CLEAN = {'tranh: teach': 'teach', 'will: 我来帮他': 'will', 'very much: 太谢谢你了': 'very much',
         'tranh: eat and have fun · 很开心': 'eat and have fun'}

# --- ô cũ: chữ panel -> mô tả
exec(open(f'{D}/img_jobs.py', encoding='utf8').read().split('STYLE = (')[0].replace("json.load(open('tranh_list.json'))", f"json.load(open('{D}/tranh_list.json'))"))
OLDPANEL = {N(x[1]): x for x in items}                       # items: ('tu'|'cum', tên, mô tả)
STYLE = ("Draw in the approved 'Canopy' style shown in the attached reference sheet (style A, slightly grown-up): the children look about 8 years old, "
         "head about one fifth of body height, faces slightly less round, clean medium-thin dark-brown outline, soft flat colours with gentle cel shading. "
         "When a picture needs one of the cast (Bông, Leo, Anna, Xiaomei, Vũ, Puppy, Mr Nam the teacher), copy hair and outfit exactly from the reference; "
         "when it needs another person (parents, workers, strangers), draw a generic person who does NOT look like any cast member. ")
RULES = ("A 3x3 grid of 9 separate small illustrations on one square sheet, separated by plain pure-white gutters; each picture has a very pale warm background and is centred in its cell. "
         "Correct anatomy: exactly two arms and two legs per person, five fingers on each human hand. "
         "No text, no letters, no numbers, no Chinese characters, no labels, no watermark anywhere. Each picture must clearly show its subject to an 8-year-old. ")

NEW = {  # 75 ô vẽ mới: tên thẻ -> mô tả cảnh
 'Beijing': 'a grand red palace gate tower with yellow tiled roofs and a few red lanterns, clear blue sky',
 'China': 'a giant panda sitting in front of a winding stone wall on green hills, a red lantern hanging at the side',
 'Chinese': 'Xiaomei at a table writing with a calligraphy brush on paper (only abstract brush strokes, no readable characters), ink stone and a small panda toy beside her',
 'English': 'a red double-decker bus beside a clock tower, a small British flag waving',
 'Happy Halloween': 'a smiling carved pumpkin with a candy bucket and a few friendly bats in a night sky',
 'Happy New Year': 'colourful fireworks over a night sky, two children cheering with party hats and confetti falling',
 'Merry Christmas': 'a decorated Christmas tree with a golden star on top and wrapped presents underneath',
 'Miss': 'a friendly young woman teacher (generic, not from the cast) smiling and holding a book, standing in a classroom',
 'Mr': 'Mr Nam the teacher, standing and smiling in a classroom, copy his look exactly from the reference',
 'Shanghai': 'a modern city skyline with a tall tower with round spheres beside a wide river at dusk',
 'a bowl of': 'a steaming bowl of rice held in two child hands at a table, chopsticks resting on the bowl',
 'a cup of': 'a cup of milk on a saucer, a little steam, on a wooden table',
 'a lot of animals': 'a farm yard crowded with many different animals together: cows, sheep, ducks, pigs, a horse and chickens',
 'add': 'Anna dropping a strawberry into a bowl of fruit salad with a spoon, the bowl is already full of other fruit',
 'answer': 'Leo raising his hand in class with a confident smile, Mr Nam looking at him kindly',
 'apple pie': 'a golden apple pie with one slice cut out and steam rising',
 'ask': 'Anna tilting her head and asking, a speech bubble above her containing only a question mark',
 'behind me': 'Bông standing in front, Puppy peeking out from right behind her legs',
 'behind the door': 'an open door and a cat hiding behind it, only its head and tail visible',
 'bicycle': 'a red children bicycle with a basket, parked on grass',
 'bright stars': 'a dark blue night sky full of bright twinkling stars and a thin crescent moon',
 'closed': 'a closed wooden door with a round handle, shut tight, and a puzzled child looking at it',
 'comics': 'a child on a sofa reading a comic book with colourful panels (no readable words), laughing',
 'complete': 'a child placing the last piece into a finished jigsaw puzzle, the whole picture complete, a happy face',
 'cute animals': 'a kitten, a puppy and a bunny sitting close together looking adorable',
 'drawing': 'Xiaomei drawing a picture with crayons on paper at a desk, the paper shows a simple house and a sun',
 'employee': 'an adult worker in a company vest with a blank name badge, holding a folder, standing at an office desk',
 'enjoy': 'Leo happily eating a slice of pizza with eyes half closed in delight',
 'find': 'Leo pointing with surprise at a lost toy car found under a leaf, a magnifying glass in his other hand',
 'games': 'children playing a colourful board game on the floor, dice and pawns on the board',
 "get up at seven o'clock": 'a child waking up in bed, stretching, morning sun through the window, a small alarm clock on the bedside table',
 'give': "Anna handing a wrapped gift to Leo with both hands, both smiling",
 'go to work': 'a generic woman in a coat with a bag walking out of her front door in the morning, waving goodbye',
 'have a birthday': 'Bông with a party hat in front of a birthday cake with candles, balloons behind',
 'help': 'Leo helping Anna carry a big heavy box together, both smiling',
 'in China': 'Xiaomei standing in a street with traditional Chinese buildings, a pagoda and red lanterns',
 'in front of me': 'Bông standing, Puppy sitting right in front of her, facing her',
 'in the barn': 'the inside of a red barn with hay bales, a cow standing in it, seen through the wide open barn doors',
 'in the box': 'Puppy sitting inside a big cardboard box, only its head and front paws over the edge',
 'in the middle': 'a red ball in the middle of a wooden table with a blue cup on its left and a green cup on its right',
 'in the tree': 'a squirrel sitting in the branches of a big green tree',
 'look at': 'Anna looking closely at a ladybird on a leaf through a magnifying glass',
 'lorry': 'a big delivery lorry (truck) loaded with boxes, driving on a road',
 'next to me': 'Bông sitting on a bench, Puppy sitting right next to her',
 'on the floor': 'Bông sitting on a wooden floor playing with a ball and toy blocks',
 'on top of': 'a teddy bear sitting on top of a tall pile of books',
 'reading': 'Leo reading a book under a tree, relaxed',
 'say': 'Anna speaking, her mouth open, an empty speech bubble coming from her',
 'see': 'Bông looking out of a window and pointing at a rainbow with wide eyes',
 'share': 'Bông breaking a cookie in half and giving one half to Leo',
 'soccer': 'a boy kicking a football on a grass pitch with a goal behind him',
 'sport': 'sports gear laid on the grass: a football, a basketball, a tennis racket and a shuttlecock',
 'stars': 'several big shiny golden star shapes floating on a dark blue background',
 'start': 'children crouching at a starting line ready to run, one child raising a flag',
 'study': 'Xiaomei studying at a desk with books and a lamp, writing in a notebook',
 'study English': 'Leo at a desk with an open book that has a small British flag sticker on the cover, a dictionary beside him',
 'take': 'a child reaching out to take a red apple from a basket',
 'tea': 'a teapot and a small cup of tea with steam, on a bamboo tray',
 'teddy bear': 'a soft brown teddy bear with a red ribbon around its neck',
 'teeth': 'a child showing a big smile with clean white teeth, a toothbrush and toothpaste next to him',
 'television': 'a television set showing a colourful cartoon (no readable words) with a child watching from the sofa',
 'think': 'Leo with a finger on his chin, a thought bubble above his head with a light bulb inside',
 'through': 'a small train coming out through a tunnel in a green mountain',
 'teach': 'Mr Nam the teacher standing at a blackboard that has only simple drawings, teaching three children who sit and listen, copy his look exactly from the reference',
 'eat and have fun': 'four children sitting at a table eating together and laughing happily',
 'under the chair': 'Puppy sitting under a wooden chair, the chair above him',
 'understand': 'a child smiling with a bright light bulb above her head, an "aha" happy face',
 'use': 'Anna using a tablet computer with both hands, smiling',
 'vegetables': 'a basket of fresh vegetables: carrots, broccoli, tomatoes and a cabbage',
 'very much': 'Leo clasping his hands to his chest with a very grateful smile, hearts floating around him',
 'want': 'Bông looking longingly at an ice cream in a shop window with a thought bubble of the same ice cream',
 'white cloud': 'a single big fluffy white cloud in a bright blue sky',
 'will': 'Bông raising her hand to volunteer, smiling determinedly, a thought bubble above her showing her helping a friend carry bags',
 'work': 'an adult woman working at a desk with a laptop and papers',
 'zoo animals': 'a giraffe and an elephant inside a zoo enclosure with a fence, a zoo gate in the background',
}
BACKUP = ['Mr', 'Miss', 'in the middle', 'on top of', 'behind the door', 'under the chair', 'through', 'closed']      # ô dự phòng điền cho tờ cuối (một kiểu vẽ khác của ô khó)

# ---- ghép
miss = [c for c in cards if c not in prog and c not in absr]
need = []            # (khoá thẻ, tên file, mô tả, nguồn)
reuse = []
for c in miss:
    key = CLEAN.get(c, c)
    if c in draw:
        need.append((key, slug(key), NEW[key], 'moi'))
    elif N(c) in OLDPANEL:
        x = OLDPANEL[N(c)]
        need.append((key, slug(key), x[2], 'cu'))
    else:
        reuse.append(c)
print('thẻ thiếu tranh', len(cards), '| dựng bằng chương trình', len(prog), '| thẻ chữ', len(absr), '| cần vẽ', len(need),
      '(ô cũ', sum(1 for x in need if x[3] == 'cu'), '+ ô mới', sum(1 for x in need if x[3] == 'moi'), ') | dùng lại/không khớp', len(reuse), reuse)
missing_new = [d for d in draw if CLEAN.get(d, d) not in NEW]
assert not missing_new, missing_new
sheets = []; ghep = []
cur = list(need)
# tờ cuối: điền ô dự phòng
kb = 0
while len(cur) % 9:
    b = BACKUP[kb]; kb += 1
    cur.append((b, slug(b) + '__b', NEW[b] + ' (a different composition from the usual)', 'du_phong'))
for i in range(0, len(cur), 9):
    grp = cur[i:i + 9]
    panels = ' '.join(f"Panel {j + 1} ({x[0]}): {x[2]}." for j, x in enumerate(grp))
    sid = f'C1N{i // 9 + 1:02d}'
    sheets.append({'id': sid, 'items': [[x[3], x[0], x[1]] for x in grp], 'prompt': RULES + STYLE + panels})
    for j, x in enumerate(grp):
        ghep.append({'sheet': sid, 'pos': j + 1, 'the': x[0], 'file': x[1], 'nguon': x[3]})
bad = [s['id'] for s in sheets if re.search(r'\b(circle|ring|highlight|quack|meow|woof)\b', s['prompt'], re.I)]
print('tờ', len(sheets), '| lỗi từ cấm trong lệnh:', bad)
json.dump({'sheets': sheets}, open(f'{K}/lenh_tranh_moi.json', 'w'), ensure_ascii=False)
json.dump({'ghep': ghep, 'prog': sorted(prog), 'abs': sorted(absr), 'reuse': reuse}, open(f'{K}/bang_ghep_tranh.json', 'w'), ensure_ascii=False, indent=0)
print('USD lô nano-banana-2.1 ≈', round(len(sheets) * 0.0252, 2), '| +30% vẽ lại', round(len(sheets) * 0.0252 * 1.3, 2))
