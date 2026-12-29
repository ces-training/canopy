"""Nội dung mẫu Unit 6 khi truyện web nhường chỗ cho 2 reader + 1 big book (chị duyệt làm mẫu 28/12/2026).
Trang thêm: (en, zh, pinyin, [tranh thẻ từ]). Câu nào web đã có giọng thu thì dung.py tự lấy; còn lại dùng giọng máy."""
SACH = {  # ngày: (sách, trang đầu, trang cuối, tên bước, chú thích)
 49: ('u6r1', 1, 6, 'Đọc sách: Puppy’s New Job (nửa đầu)', 'Reader 1 · trang 1–6'),
 50: ('u6r1', 7, 12, 'Đọc sách: Puppy’s New Job (nửa sau)', 'Reader 1 · trang 7–12'),
 51: ('u6r1', 1, 12, 'Đọc cả quyển: Puppy’s New Job', 'Reader 1 · nghe trọn truyện'),
 52: ('u6bb', 1, 14, 'Big book: Whose Hat Is This?', 'Truyện to · nghe trọn truyện'),
 53: ('u6r2', 1, 6, 'Đọc sách: This Isn’t My Bag! (nửa đầu)', 'Reader 2 · trang 1–6'),
 54: ('u6r2', 7, 12, 'Đọc sách: This Isn’t My Bag! (nửa sau)', 'Reader 2 · trang 7–12'),
 55: ('u6r2', 1, 12, 'Đọc cả quyển: This Isn’t My Bag!', 'Reader 2 · nghe trọn truyện'),
 56: ('u6bb', 1, 14, 'Big book: Whose Hat Is This? (lần 2)', 'Nghe lại, rồi con tự kể'),
}
THEM = {
 49: [('Everyone has got a job. He is a doctor!', '大家都有工作。他是医生！', 'Dàjiā dōu yǒu gōngzuò. Tā shì yīshēng!', ['doctor']),
      ('The doctor works at a hospital.', '医生在医院工作。', 'Yīshēng zài yīyuàn gōngzuò.', ['hospital'])],
 50: [('He is an employee. He works at a shop.', '他是员工。他在商店工作。', 'Tā shì yuángōng. Tā zài shāngdiàn gōngzuò.', ['employee', 'shop']),
      ('The firefighter loves his job!', '消防员爱他的工作！', 'Xiāofángyuán ài tā de gōngzuò!', ['is a firefighter'])],
 51: [("Sorry! – It's OK. Don't worry!", '对不起！——没关系！别担心！', 'Duìbuqǐ! Méi guānxi! Bié dānxīn!', ["it's OK"]),
      ('He is a farmer. He takes a walk with his goat.', '他是农民。他和羊一起散步。', 'Tā shì nóngmín. Tā hé yáng yìqǐ sànbù.', ['farmer', 'goat'])],
 52: [('Look! A red hat! What does he do? He is a firefighter!', '看！红色的帽子！他做什么工作？他是消防员！', 'Kàn! Hóngsè de màozi! Tā zuò shénme gōngzuò? Tā shì xiāofángyuán!', ['firefighter']),
      ('The firefighter is taller than the chef.', '消防员比厨师高。', 'Xiāofángyuán bǐ chúshī gāo.', ['firefighter', 'chef'], 'cao')],
 53: [('My dad is an employee. He listens to the radio.', '我爸爸是员工。他听收音机。', 'Wǒ bàba shì yuángōng. Tā tīng shōuyīnjī.', ['employee', 'radio']),
      ('My older sister is a chef.', '我姐姐是厨师。', 'Wǒ jiějie shì chúshī.', ['my older sister is a chef'])],
 54: [('My mom is a chef. We all love her!', '我妈妈是厨师。我们都爱她！', 'Wǒ māma shì chúshī. Wǒmen dōu ài tā!', ['my mom', 'chef']),
      ('My older brother is taller than me.', '我哥哥比我高。', 'Wǒ gēge bǐ wǒ gāo.', ['my older brother'])],
 55: [("Sorry! This is your radio. – It's OK!", '对不起！这是你的收音机。——没关系！', 'Duìbuqǐ! Zhè shì nǐ de shōuyīnjī. Méi guānxi!', ['radio']),
      ('My older brother is a student. My older sister is a chef.', '我哥哥是学生。我姐姐是厨师。', 'Wǒ gēge shì xuésheng. Wǒ jiějie shì chúshī.', ['my older brother', 'my older sister is a chef'])],
 56: [('We all love our jobs!', '我们都爱我们的工作！', 'Wǒmen dōu ài wǒmen de gōngzuò!', ['job']),
      ('He is an employee. What do you do?', '他是员工。你做什么工作？', 'Tā shì yuángōng. Nǐ zuò shénme gōngzuò?', ['employee'])],
}
# Con viết: 3 từ ghép chữ cái + 2 từ gõ lại (đã ghép 4 ngày web trước, tức khoảng một tuần) + 1 từ Trung
VIET = {
 49: (['doctor', 'chef', 'driver'], ['park', 'shop'], '工作'),
 50: (['nurse', 'farmer', 'goat'], ['zoo', 'write'], '学生'),
 51: (['work', 'hospital', 'student'], ['play', 'eat'], '医生'),
 52: (['love', 'job', 'employee'], ['home', 'family'], '大家'),
 53: (['dad', 'mom', 'radio'], ['doctor', 'chef'], '我妈妈'),
 54: (['older', 'dentist', 'brother'], ['nurse', 'farmer'], '牙医'),
 55: (['firefighter', 'sister', 'teacher'], ['work', 'goat'], '护士'),
 56: (['school', 'restaurant', 'thing'], ['employee', 'job'], '员工'),
}
# ÔN TỪ (chị góp ý 29/12: từ ôn lung tung, không khớp bài, lật thẻ một lần thì vô ích). Luật mới:
# 5 từ cũ mỗi ngày ĐỀU có trong sách của ngày; mỗi từ đi qua: Nhớ lại -> tìm trong sách (2 lượt Anh, Trung) -> điền vào câu của sách -> Gọi lại cuối buổi -> ngày sau.
# (thẻ, dạng chữ trong lời Anh, dạng chữ trong lời Trung)
ON = {
 49: [('restaurant', 'restaurant', '饭店'), ('sleep', 'sleeping', '睡觉'), ('dinner', 'dinner', '晚饭'), ('hospital', 'hospital', '医院'), ('grandpa', 'Grandpa', '爷爷')],
 50: [('duck', 'ducks', '鸭子'), ('sad', 'sad', '难过'), ('hospital', 'hospital', '医院'), ('go home', 'goes home', '回家'), ('shop', 'shop', '商店')],
 51: [('driver', 'driver', '司机'), ('chef', 'chef', '厨师'), ('farmer', 'farmer', '农民'), ('sad', 'sad', '难过'), ('duck', 'ducks', '鸭子')],
 52: [('white', 'white', '白色'), ('nurse', 'nurse', '护士'), ('blue', 'blue', '蓝色'), ('dentist', 'dentist', '牙医'), ('happy', 'happy', '开心')],
 53: [('bag', 'bags?', '包'), ('driver', 'driver', '司机'), ('book', 'Books', '书'), ('nurse', 'nurse', '护士'), ('pencil', 'pencils', '铅笔')],
 54: [('duck', 'duck', '鸭子'), ('student', 'student', '学生'), ('draw', 'draw', '画'), ('farmer', 'farmer', '农民'), ("don't worry", "Don't worry", '别担心')],
 55: [('bag', 'bags?', '包'), ('draw', 'draw', '画'), ('radio', 'radio', '收音机'), ('pencil', 'pencils', '铅笔'), ("it's OK", "It's OK", '没关系')],
 56: [('farmer', 'farmer', '农民'), ('happy', 'happy', '开心'), ('dentist', 'dentist', '牙医'), ('employee', 'employee', '员工'), ('driver', 'driver', '司机')],
}
# Câu trong sách: (trang sách hoặc 'T0'/'T1' = trang thêm hôm nay, tiếng, chữ bỏ trống, thẻ đúng, [2 thẻ nhiễu])
CS = {
 49: [(4, 'en', 'restaurant', 'restaurant', ['hospital', 'library']), (3, 'zh', '睡觉', 'sleep', ['sing', 'read']), (5, 'en', 'dinner', 'dinner', ['book', 'radio']), ('T1', 'zh', '医院', 'hospital', ['shop', 'restaurant']), (6, 'en', 'Grandpa', 'grandpa', ['teacher', 'nurse']), (2, 'en', 'driver', 'driver', ['doctor', 'dentist'])],
 50: [(7, 'en', 'ducks', 'duck', ['goat', 'book']), (8, 'zh', '难过', 'sad', ['happy', 'love']), (10, 'en', 'hospital', 'hospital', ['shop', 'library']), (8, 'zh', '回家', 'go home', ['sleep', 'draw']), ('T0', 'en', 'shop', 'shop', ['restaurant', 'library']), ('T1', 'zh', '消防员', 'firefighter', ['nurse', 'farmer'])],
 51: [(2, 'en', 'driver', 'driver', ['chef', 'farmer']), (4, 'zh', '厨师', 'chef', ['driver', 'nurse']), (6, 'en', 'farmer', 'farmer', ['doctor', 'chef']), (8, 'zh', '难过', 'sad', ['happy', 'love']), (7, 'en', 'ducks', 'duck', ['goat', 'book']), ('T1', 'en', 'takes a walk', 'take a walk', ['sleep', 'draw'])],
 52: [(4, 'en', 'white', 'white', ['blue', 'red']), (3, 'zh', '护士', 'nurse', ['driver', 'chef']), (10, 'zh', '蓝色', 'blue', ['white', 'yellow']), (7, 'en', 'dentist', 'dentist', ['farmer', 'driver']), (12, 'en', 'happy', 'happy', ['sad', 'blue'])],
 53: [(4, 'en', 'bag', 'bag', ['radio', 'book']), (3, 'zh', '司机', 'driver', ['doctor', 'farmer']), (6, 'zh', '书', 'book', ['radio', 'duck']), (5, 'en', 'nurse', 'nurse', ['chef', 'dentist']), (6, 'en', 'pencils', 'pencil', ['duck', 'bag']), ('T0', 'en', 'radio', 'radio', ['computer', 'phone'])],
 54: [(10, 'en', 'duck', 'duck', ['goat', 'pencil']), (9, 'zh', '学生', 'student', ['driver', 'nurse']), (11, 'en', 'draw', 'draw', ['sing', 'cook']), (7, 'zh', '农民', 'farmer', ['dentist', 'employee']), (11, 'zh', '别担心', "don't worry", ["it's OK", 'happy'])],
 55: [(4, 'en', 'bag', 'bag', ['radio', 'book']), (11, 'zh', '画', 'draw', ['sing', 'read']), ('T0', 'en', 'radio', 'radio', ['computer', 'phone']), (6, 'zh', '铅笔', 'pencil', ['duck', 'book']), ('T0', 'zh', '没关系', "it's OK", ["don't worry", 'sad'])],
 56: [(9, 'en', 'farmer', 'farmer', ['nurse', 'chef']), (12, 'zh', '开心', 'happy', ['sad', 'white']), (7, 'zh', '牙医', 'dentist', ['farmer', 'doctor']), ('T1', 'en', 'employee', 'employee', ['firefighter', 'student']), (11, 'zh', '司机', 'driver', ['nurse', 'farmer'])],
}
# Gọi lại cuối buổi: đủ 5 từ vừa ôn + 3 từ mới của hôm nay (hôm sau lại thành từ ôn trong sách)
MOI = {49: ['doctor', 'chef', 'driver'], 50: ['nurse', 'farmer', 'employee'], 51: ["don't worry", "it's OK", 'firefighter'], 52: ['love', 'everyone', 'firefighter'],
       53: ['radio', 'my dad', 'my older sister'], 54: ['my mom', 'my older brother', 'chef'], 55: ['my older brother', 'my older sister', 'chef'], 56: ['love', 'nurse', 'chef']}
GOI = {n: [w for w, _, _ in ON[n]] + MOI[n] for n in ON}
DIEN = {'dinner': ('晚饭', 'wǎnfàn')}   # thẻ thiếu chữ Trung, chữ lấy từ chính lời sách
# Câu hỏi bám truyện web cũ → hỏi lại theo sách / thẻ
TL = {
 50: [('厨师在哪儿工作？', 'Chúshī zài nǎr gōngzuò?', '他在饭店工作。', 'Tā zài fàndiàn gōngzuò.')],
 55: [('爸爸做什么工作？', 'Bàba zuò shénme gōngzuò?', '他是司机。', 'Tā shì sījī.'), ('妈妈做什么工作？', 'Māma zuò shénme gōngzuò?', '她是护士。', 'Tā shì hùshi.')],
 56: [('你做什么工作？', 'Nǐ zuò shénme gōngzuò?', '我是学生。', 'Wǒ shì xuésheng.')],
}
KE = [3, 5, 7, 9, 11]   # ngày 56: con nhìn trang big book, tự kể nghề
# Trò chơi cũ (từ rời, một lần) thay bằng bước Câu trong sách
# Tên ngày cho con (tên cũ của web là ghi chú cho cô), câu "hôm nay con học", trang làm hình đại diện
TEN = {
 49: ('Puppy đi tìm việc (1)', 'Con đọc nửa đầu sách Puppy’s New Job và học tên nghề: doctor, chef, driver.', 'bia'),
 50: ('Puppy đi tìm việc (2)', 'Con đọc nửa sau sách Puppy’s New Job và học tên nghề: nurse, farmer, employee.', 11),
 51: ('Puppy đi tìm việc (cả quyển)', 'Con nghe trọn sách Puppy’s New Job, rồi nghe truyện ngắn Job Day.', 12),
 52: ('Chiếc mũ này của ai?', 'Con nghe big book Whose Hat Is This? và nói ai làm nghề gì.', 'bia'),
 53: ('Đây không phải túi của mình! (1)', 'Con đọc nửa đầu sách This Isn’t My Bag! và nói nghề của bố mẹ.', 'bia'),
 54: ('Đây không phải túi của mình! (2)', 'Con đọc nửa sau sách This Isn’t My Bag! và nói ai cao hơn ai.', 10),
 55: ('Đây không phải túi của mình! (cả quyển)', 'Con nghe trọn sách This Isn’t My Bag! và trả lời về bố mẹ.', 12),
 56: ('Con kể: chiếc mũ này của ai?', 'Con nghe lại big book Whose Hat Is This? rồi tự kể lại.', 9),
}
