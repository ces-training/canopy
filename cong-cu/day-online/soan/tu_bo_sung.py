"""Bổ sung cho thẻ từ của web: nghĩa Trung còn thiếu, tranh, câu mẫu cho từ khó vẽ, chữ tập viết, vai trong truyện."""
# tên tắt cho tranh
TAT = {"home": "trang/ls_home", "school": "cp/tu/go_to_school", "park": "cp/tu/go_to_the_park", "star": "cp/tu/star", "mountain": "cp/tu/mountain", "seven_o_clock": "cp/tu/seven_o_clock", "at_seven_o_clock": "cp/tu/seven_o_clock", "cat": "nhan-vat/pets_meo_ngoi_a", "dog": "nhan-vat/pets_cun_ngoi_a", "puppy": "nhan-vat/pets_cun_ngoi_a", "pencil": "cp/tu/one_pencil", "family": "nhan-vat/bang_fam_bong", "pet": "nhan-vat/pets_cun_ngoi_a"}
# en: (nghĩa Trung, tranh)  – '' = giữ như thẻ của web
TU = {
 "1st": ("一号", "cp/tu/1st"), "2nd": ("二号", "cp/tu/2nd"), "3rd": ("三号", "cp/tu/3rd"), "4th": ("四号", "cp/tu/4th"), "5th": ("五号", "cp/tu/5th"), "8th": ("八号", "cp/tu/8th"), "31st": ("三十一号", "cp/tu/31st"),
 "date": ("日期", "cp/tu/date"), "soccer": ("足球",), "hit": ("打",), "fishing": ("钓鱼",), "woman": ("女人",), "whose": ("谁的",), "lime": ("青柠",),
 "wake up": ("醒",), "wash": ("洗",), "face": ("脸",), "brush": ("刷",), "teeth": ("牙齿",), "tooth": ("牙齿",), "dinner": ("晚饭",), "go to sleep": ("去睡觉",), "tomorrow morning": ("明天早上",), "tablet": ("平板电脑",), "bean": ("豆子",), "pet": ("宠物",), "carrot": ("胡萝卜",),
 "drawing": ("画画",), "picture": ("画", "cp/tu/drawing"), "watch": ("看",), "board game": ("棋盘游戏",), "comic": ("漫画",), "catch": ("接",), "baseball cap": ("棒球帽",), "watch tv": ("看电视", "cp/tu/television"), "baseball": ("棒球",), "painting": ("画画",),
 "store": ("商店", "cp/tu/buy_things"), "bathroom": ("洗手间",), "dark": ("黑",), "dad": ("爸爸",), "mom": ("妈妈",), "older brother": ("哥哥", "cp/tu/my_older_brother"), "older sister": ("姐姐", "cp/tu/my_older_sister_is_a_chef"), "skateboard": ("滑板",), "round": ("圆",),
 "crocodile": ("鳄鱼",), "scary": ("可怕",), "small": ("小", "tranh/small"), "mango": ("芒果",), "kiwi": ("猕猴桃",), "grapes": ("葡萄", "cp/tu/grape"), "pie": ("派",), "bookshop": ("书店",), "home": ("家", "trang/ls_home"),
 "duckling": ("小鸭子",), "garden": ("花园",), "star": ("星星",), "night": ("夜晚",), "at night": ("晚上",), "cloud": ("云",), "teddy": ("泰迪熊",), "floor": ("地板",), "closed": ("关着",),
 "dumpling": ("饺子",), "vegetable": ("蔬菜",), "sweets": ("糖果",), "sausage": ("香肠",), "onion": ("洋葱",), "pea": ("豌豆",), "give": ("给",), "skateboarding": ("玩滑板",),
 "mid-autumn festival": ("中秋节",), "halloween": ("万圣节",), "costume": ("服装",), "trick or treat": ("不给糖就捣蛋",), "monster": ("怪物",), "christmas": ("圣诞节",), "lunar new year": ("春节",),
 "nine o'clock": ("九点",), "eight o'clock": ("八点",), "sand": ("沙子",), "o'clock": ("点",), "fish": ("鱼", "tranh/fish"), "clothes shop": ("服装店",), "small horse": ("小马",),
 "watch a film": ("看电影", "cp/tu/cinema"), "school": ("学校", "cp/tu/go_to_school"), "cup": ("杯子",), "street": ("街", ""), "bag": ("包", "tranh/bag"), "present": ("礼物",), "eat long noodles": ("吃长寿面", "cp/tu/long_noodles"),
 "make a card": ("做卡片",), "minutes": ("分钟",), "week": ("星期",), "wash my face": ("洗脸",), "brush my teeth": ("刷牙",), "blue": ("蓝色", "tranh/blue"), "red": ("红色", "tranh/red"), "brown": ("棕色",), "sunny": ("晴天",), "day": ("天", "cp/tu/monday"),
 "sweets": ("糖", "cp/tu/sweets"), "vegetable": ("蔬菜", "cp/tu/vegetables"), "rice": ("米饭", "tranh/rice"), "noodles": ("面条", "cp/tu/eat_noodles"), "chicken": ("鸡", "cp/tu/chicken"), "please": ("请", "tranh/thank_you"), "help": ("帮", "tranh/hand"), "would like": ("想", "cp/tu/menu"), "restaurant": ("饭店", "cp/tu/restaurant"), "waiter": ("服务员", "cp/tu/waiter"),
 "black cat": ("黑猫", "cp/tu/costume"), "teacher": ("老师", "cp/tu/teach"), "everyone": ("大家", "tranh/people"), "share": ("分享", "cp/tu/mooncake"), "grandma": ("奶奶", "nhan-vat/fam_bong_ba_a"), "grandpa": ("爷爷", "nhan-vat/fam_bong_ong_a"), "merry christmas": ("圣诞快乐", "cp/tu/merry_christmas"), "happy new year": ("新年好", "cp/tu/happy_new_year"), "snowman": ("雪人", "tranh/snowman"), "costume": ("服装", "cp/tu/costume"),
 "sheep": ("羊", "cp/tu/sheep"), "horse": ("马", "tranh/horse"), "duck": ("鸭子", "tranh/duck"), "swan": ("天鹅", "cp/tu/swan"), "cat": ("猫",), "dog": ("狗",), "bird": ("鸟", "tranh/bird"), "forest": ("森林", "tranh/forest"), "tree": ("树", "cp/tu/big_tree"), "young": ("年轻", "tranh/young"), "a little": ("有一点儿",),
 "in the day": ("白天", "cp/tu/sun"), "night": ("夜晚", "cp/tu/night"), "at night": ("晚上", "cp/tu/at_night"), "sun": ("太阳", "cp/tu/see_the_sun"), "star": ("星星", "cp/tu/stars"),
 "in": ("里面", "cp/tu/in_the_box"), "on": ("上", "tranh/table"), "behind": ("后面", "tranh/prep_behind"), "between": ("中间", "tranh/prep_between"), "in the middle": ("在中间", "cp/tu/in_the_middle"), "teddy": ("小熊", "cp/tu/teddy"), "fine": ("很好", "tranh/smile"), "behind the door": ("门后面", "cp/tu/behind_the_door"), "over there": ("那儿", "cp/tu/pick"), "singing": ("唱歌", "cp/tu/sing"), "dancing": ("跳舞", "cp/tu/dance"), "sings": ("唱歌", "cp/tu/sing"), "dances": ("跳舞", "cp/tu/dance"),
 "store": ("商店", "tranh/shop"), "place": ("地方", "tranh/town"), "bathroom": ("洗手间", "cp/tu/bathroom"), "thing": ("东西", "cp/tu/go_to_the_shop_to_buy_things"), "job": ("工作", "cp/tu/work"), "don't worry": ("别担心", "cp/tu/nurse"), "oh dear": ("哎呀", "tranh/sad"), "family": ("家人", "nhan-vat/bang_fam_bong"),
 "read": ("看书", "cp/tu/read_books"), "draw": ("画画", "cp/tu/draw"), "drawing": ("画画",), "watch tv": ("看电视", "cp/tu/television"), "listen": ("听", "tranh/ear"), "hobby": ("爱好", "cp/tu/painting"), "talent": ("才艺", "cp/tu/sing"), "comic": ("漫画", "cp/tu/comics"), "bat": ("球棒", "cp/tu/bat"), "favourite": ("最喜欢的", "tranh/favourite"), "beautiful": ("好看", "tranh/it_looks_nice"), "fantastic": ("太棒了", "tranh/wow"), "with my friend": ("和朋友", "cp/tu/playground"),
}
# từ khó vẽ: hình đặc biệt
DAC = {"now": {"gio": "nay"}, "which": {"im3": ["cp/tu/march", "cp/tu/june", "cp/tu/october"]}, "at": {"img": "cp/tu/at_seven_o_clock_on_monday"}, "well done": {"img": "canh/u1/sc_B2"}, "today": {"nay": 1}}
VD = {"please": "I'd like juice, please.|请给我果汁。", "would": "I would like noodles.|我想吃面条。", "help": "Can you help me?|你可以帮我吗？", "first": "First, I go to the shop.|我先去商店。", "then": "Then, I go to the park.|然后去公园。", "also": "I also take a walk.|我也散步。", "part": "part of town|城市的一部分", "with": "with her mum|和妈妈", "think": "I think it's fun.|我觉得很好玩。", "which": "Which one do you like?|你喜欢哪个？", "at": "at seven o'clock|七点", "now": "What time is it now?|现在几点？"}
# từ trừu tượng: không đưa vào trò đoán tranh
TRUU = {"please", "would like", "would", "here", "him", "much", "thank you", "teach", "waiter", "grandma", "grandpa", "merry christmas", "happy new year", "a little", "sorry", "see", "in", "on", "under", "fine", "over there", "near", "far", "stop", "put", "stand", "young", "again", "place", "thing", "first", "then", "also", "part", "busy", "love", "job", "don't worry", "oh dear", "zero", "people", "hobby", "talent", "favourite", "beautiful", "fantastic", "think", "with my friend", "listen", "now", "which", "at", "well done", "today", "say", "wash", "brush", "take", "use", "put", "want", "will", "think", "understand", "help", "start", "stop", "with", "new", "old", "long", "fun", "how", "what time", "tomorrow", "yesterday", "date", "month", "week", "enjoy", "round", "ask", "answer", "share", "every day", "minutes", "who", "see", "hello", "goodbye", "name", "add", "give", "wake up", "whose", "very much", "through", "catch", "watch", "find", "work", "buy", "closed", "clean", "dirty", "complete", "o'clock", "noon", "night", "at night", "dark", "home", "store", "talk", "family", "day", "live"}
# từ không dùng để ghép tranh truyện
BO_TRANH = {"please", "thank you", "here", "will", "him", "food", "glass", "orange", "happy new year", "middle", "through", "put", "our", "says", "friends", "pretty", "young", "behind", "stop", "how many", "job", "part", "to go", "go", "yes", "wow", "hands", "write", "people", "eye", "thing", "ball", "play a game", "with", "say", "use", "put", "want", "will", "think", "with", "how", "take", "start", "stop", "date", "month", "week", "enjoy", "ask", "answer", "see", "name", "add", "give", "today", "day", "new", "old", "long", "big", "small", "short", "tall", "now", "who", "what", "are", "and", "the", "too", "very", "good", "like", "eat", "drink", "play", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "zero", "tomorrow", "yesterday", "morning", "evening", "afternoon", "hello", "goodbye", "friend", "friends", "yes", "what time", "find", "work", "fun", "happy", "look", "look at", "help", "talk", "wash", "brush", "with my friend", "live", "come", "make", "people", "can", "this", "that", "let", "for", "not", "year", "time", "come", "every day", "wake up", "get", "has", "have", "there", "here", "clean", "round", "right", "left", "first", "then", "also", "its", "ball", "class", "stand", "sit", "understand", "listen", "open", "close", "count", "try", "love", "beautiful", "great", "over there", "on", "in", "under", "o'clock", "white", "black", "red", "blue", "green", "yellow", "brown", "grey", "orange", "pink", "purple", "child", "children", "man", "woman", "kid", "girl", "boy", "family", "home", "thing", "part", "place", "favourite", "mine", "yours", "whose", "baby", "say it", "mother", "father", "mom", "dad", "run", "walk", "watch", "buy", "study", "night", "noon", "at night"}
ZH1 = set("书包车船鸟鱼猫狗马牛羊山河海树花云雨雪茶米饭菜灯")
CHU = {
 "天": ("🌤", ("Write: day, sky|写字：天", "Chữ 天: hai nét ngang và chữ 人, người dang tay dưới bầu trời. Bốn nét."), ["昨天|yesterday", "今天|today", "明天|tomorrow"]),
 "星": ("⭐", ("Write: star|写字：星", "Chữ 星: trên là 日 (mặt trời), dưới là 生. Cho con tìm lại chữ 日 đã học."), ["星期|week", "星星|star"]),
 "早": ("🌅", ("Write: early, morning|写字：早", "Chữ 早: mặt trời 日 mọc trên ngọn cây. Cho con tìm lại chữ 日 đã học."), ["早上|morning", "早饭|breakfast"]),
 "口": ("👄", ("Write: mouth|写字：口", "Chữ 口 là cái miệng mở: ba nét. Hỏi: chữ 吃 có miệng ở đâu?"), ["门口|doorway", "吃|eat"]),
 "目": ("👁", ("Write: eye|写字：目", "Chữ 目 là con mắt dựng đứng: năm nét. So với 日 xem hơn mấy nét."), ["目|eye", "看|look"]),
 "看": ("👀", ("Write: look|写字：看", "Chữ 看: bàn tay che trên con mắt 目 để nhìn xa. Con làm động tác đó."), ["看书|read a book", "看电视|watch TV"]),
 "家": ("🏠", ("Write: home, family|写字：家", "Chữ 家: mái nhà ở trên. Con vẽ mái nhà trước rồi viết phần dưới."), ["我家|my home", "家人|family"]),
 "门": ("🚪", ("Write: door|写字：门", "Chữ 门 là khung cửa: ba nét. Con dùng hai tay làm cánh cửa."), ["门|door", "门口|doorway"]),
 "生": ("🌱", ("Write: be born, life|写字：生", "Chữ 生: cây non mọc lên từ đất, năm nét. Chữ này có trong 学生, 医生, 生日."), ["学生|student", "医生|doctor", "生日|birthday"]),
 "工": ("🛠", ("Write: work|写字：工", "Chữ 工: ba nét, giống cái thước của người thợ."), ["工作|job"]),
 "车": ("🚗", ("Write: vehicle|写字：车", "Chữ 车: bốn nét. Chữ này đứng cuối tên nhiều loại xe."), ["汽车|car", "火车|train", "自行车|bike"]),
 "走": ("🚶", ("Write: walk|写字：走", "Chữ 走: người đang bước đi, bảy nét. Con vừa viết vừa giậm chân đếm nét."), ["走路|walk"]),
 "高": ("🏯", ("Write: tall, high|写字：高", "Chữ 高 vẽ một toà lầu cao có mái, có cửa 口."), ["很高|tall", "高兴|glad"]),
 "长": ("🐍", ("Write: long|写字：长", "Chữ 长: bốn nét. Nói cháng là dài."), ["很长|long", "长颈鹿|giraffe"]),
 "牛": ("🐮", ("Write: cow|写字：牛", "Chữ 牛 vẽ đầu con bò có sừng: bốn nét."), ["牛奶|milk", "牛|cow"]),
 "羊": ("🐑", ("Write: sheep|写字：羊", "Chữ 羊: hai sừng ở trên, sáu nét."), ["羊|sheep", "山羊|goat"]),
 "马": ("🐴", ("Write: horse|写字：马", "Chữ 马: ba nét. Cho con tìm 马 trong chữ 妈 và 吗."), ["马|horse", "妈妈|mom"]),
 "山": ("⛰", ("Write: mountain|写字：山", "Chữ 山 là ba đỉnh núi: ba nét."), ["山|mountain", "山羊|goat"]),
 "木": ("🌳", ("Write: wood, tree|写字：木", "Chữ 木 là cái cây có cành và rễ: bốn nét."), ["木头|wood", "树木|trees"]),
 "石": ("🪨", ("Write: stone|写字：石", "Chữ 石: hòn đá 口 dưới vách núi, năm nét."), ["石头|stone"]),
 "上": ("⬆️", ("Write: up, on|写字：上", "Chữ 上: ba nét, nét ngang dài là mặt đất, phần còn lại ở TRÊN. Viết kèm 下 ngược lại."), ["树上|in the tree", "桌子上|on the table"]),
 "下": ("⬇️", ("Write: down, under|写字：下", "Chữ 下: ba nét, phần dưới nét ngang là ở DƯỚI. Đặt cạnh 上 cho con so."), ["床下面|under the bed", "桌子下面|under the table"]),
 "林": ("🌲", ("Write: forest|写字：林", "Hai cây 木 đứng cạnh nhau thành rừng 林."), ["树林|woods"]),
 "吃": ("🍜", ("Write: eat|写字：吃", "Chữ 吃: bên trái là cái miệng 口. Sáu nét."), ["吃饭|have a meal", "好吃|yummy"]),
 "米": ("🍚", ("Write: rice|写字：米", "Chữ 米: hạt gạo toả ra bốn phía, sáu nét."), ["米饭|rice"]),
 "月": ("🌕", ("Write: moon|写字：月", "Chữ 月 là mặt trăng: bốn nét. Con đã viết ở Unit 1, hôm nay viết thật đẹp."), ["月亮|moon", "月饼|mooncake"]),
 "春": ("🌸", ("Write: spring|写字：春", "Chữ 春 có mặt trời 日 ở dưới. Nhiều nhà dán chữ này dịp Tết."), ["春节|Lunar New Year"]),
 "木_": None,
}
VAI = {"bong": ("nhan-vat/kids_bong_a", "Bông"), "leo": ("nhan-vat/kids_leo_a", "Leo"), "anna": ("nhan-vat/kids_anna_a", "Anna"), "xiaomei": ("nhan-vat/kids_xiaomei_a", "Xiaomei"), "me_bong": ("nhan-vat/fam_bong_me_a", "Mom · 妈妈"), "nam": ("cp/nhan-vat/thay_nam_a", "Mr Nam · 老师"),
 "ke": ("cp/nhan-vat/thay_nam_a", "Storyteller · 讲故事"), "duck": ("tranh/duck", "Duckling · 小鸭子"), "bo": ("nhan-vat/fam_leo_bo_a", "Leo's dad · 爸爸")}
NGUOI = {r"Leo's dad|Leo的爸爸": "nhan-vat/fam_leo_bo_a", r"Anna's dad|Anna的爸爸": "nhan-vat/fam_anna_bo_a", r"Anna's mom|Anna的妈妈": "nhan-vat/fam_anna_me_a", r"\bMom\b|妈妈": "nhan-vat/fam_bong_me_a", r"\bDad\b|爸爸": "nhan-vat/fam_bong_bo_a", r"Vũ": "nhan-vat/nv_vu_a", r"[Tt]eacher|老师|Mr Nam": "cp/nhan-vat/thay_nam_a"}
# bài hát bổ sung cho buổi web chưa có bài (đã kiểm còn trên YouTube, cho nhúng; chưa ai nghe hết lời)
_xin = [('en', 'The Hello Goodbye Song', 'qfgGPd795qU'), ('zh', '你好歌', 'a47jnkqr378')]
HAT = {1: _xin, 2: _xin,
 57: [('en', 'Moon Festival Song · Mooncakes & Lanterns', 'oaaJjs3mvJ4')],
 58: [('en', 'Knock Knock, Trick Or Treat?', '4jxcWlq3CBg'), ('zh', '不给糖就捣蛋', '_qpDqzkJatw')],
 59: [('en', 'We Wish You A Merry Christmas', 'hNkvV4PR-q0'), ('zh', '我们祝你圣诞快乐', 'aT3L-VROKWc')],
 60: [('en', 'Lunar New Year Song for Kids', 'IFVwJ2LTGlM'), ('zh', '新年好！', 'Ydq2bwLOwEw')]}
# biểu tượng cho từ không vẽ được
IC = {"first": "1️⃣", "then": "➡️", "very": "‼️", "so": "‼️", "a lot of": "💯", "also": "➕", "part": "🧩", "how": "❔", "but": "↔️", "its": "👉", "here": "👇", "there": "👉", "near": "🤏", "far": "🌏", "fine": "🙂", "hers": "👧", "ours": "👐", "theirs": "👥", "yours": "🫵", "by": "🚌", "into": "🚪", "too": "➕", "eight o'clock": "🕗", "nine o'clock": "🕘", "easy": "👌", "trip": "🧳", "please": "🙏", "would": "💭", "would like": "💭", "him": "👦", "much": "💯", "with": "🤝", "think": "💭", "will": "🔜", "again": "🔁", "you're welcome": "🤗", "and you?": "🔄", "have got": "🎒", "has got": "🎒", "a little": "🤏", "there is": "👉", "there are": "👉", "ask": "🙋", "give": "🤲"}
for _w, _z, _v in [
 ("theirs", "他们的", "The house is theirs.|房子是他们的。"), ("yours", "你的", "Is this yours?|这是你的吗？"), ("hers", "她的", "That goat is hers.|那只山羊是她的。"), ("ours", "我们的", "This farm is ours.|这个农场是我们的。"), ("mine", "我的", "It's mine.|是我的。"), ("whose", "谁的", "Whose is it?|这是谁的？"),
 ("with", "和", "with my friend|和朋友"), ("way", "路", "on the way to school|上学的路上"), ("very", "很", "It is very tall.|它很高。"), ("so", "真", "It is so tall!|它真高！"), ("there", "那儿", "The cat is there.|猫在那儿。"), ("here", "这儿", "I am here!|我在这儿！"), ("take", "带", "Take your bag.|带上书包。"),
 ("part", "部分", "a part of my body|身体的一部分"), ("have got", "有", "I have got a bike.|我有自行车。"), ("has got", "有", "She has got a cat.|她有一只猫。"), ("also", "也", "I also take a walk.|我也散步。"), ("a lot of", "很多", "a lot of animals|很多动物"), ("when", "什么时候", "When is your birthday?|你的生日是什么时候？"),
 ("room", "房间", "in my room|在我的房间"), ("top", "上边", "on top of the box|在盒子上边"), ("middle", "中间", "in the middle|在中间"), ("handbag", "手提包", "Mom's handbag|妈妈的手提包"), ("monday – sunday", "星期一到星期天", "Monday, Tuesday, Wednesday…|星期一、星期二、星期三……"), ("and you", "你呢？", "I'm fine. And you?|我很好，你呢？"),
 ("would", "想", "I would like noodles.|我想吃面条。"), ("there are", "有", "There are two cats.|有两只猫。"), ("much", "多", "Thank you very much!|太谢谢你了！"), ("month", "月", "What month is it?|现在是几月？"), ("its", "它的", "Its tail is long.|它的尾巴很长。"), ("by", "坐", "by bus|坐公共汽车"), ("board", "白板", "Look at the board.|看白板。"),
 ("first", "先", "First, I go to the shop.|我先去商店。"), ("then", "然后", "Then, I go to the park.|然后去公园。")]:
    TU[_w] = (_z,) + tuple(TU.get(_w, ())[1:]); VD.setdefault(_w, _v); TRUU.add(_w)
TU["handbag"] = ("手提包", "tranh/bag"); TRUU.discard("handbag")
BIA = dict(enumerate("canh/u1/w_kids_c sunny - - - - the_3rd have_a_birthday sport make_a_card get_up sleep weekend wake_up painting ride_a_bike play_football sing calendar breakfast town go_to_the_shop_to_buy_things play_in_the_sand go_to_the_zoo firefighter go_to_the_hospital_to_work my_older_sister_is_a_chef love bus ride_a_motorbike beijing train zoo_animals neck zoo giraffe street library in_the_barn pig farm ugly beach the_moon_and_the_stars mountain river teddy_in_the_box cat_in_the_tree behind_the_door house_and_trees dumplings help menu restaurant weekend town mid_autumn_festival happy_halloween christmas lunar_new_year".split(), 1))
VD.update({"can": "You can see the moon.|可以看见月亮。", "where": "Where is the cat?|猫在哪儿？"}); TRUU |= {"can", "where"}
