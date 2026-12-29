"""Nội dung mẫu Unit 6 khi truyện web nhường chỗ cho 2 reader + 1 big book (chị duyệt làm mẫu 28/12/2026).
Trang thêm: (en, zh, pinyin, [tranh thẻ từ]). Câu nào web đã có giọng thu thì dung.py tự lấy; còn lại dùng giọng máy."""
SACH = {  # ngày: (sách, trang đầu, trang cuối, tên bước, chú thích, vai của con). Chị góp ý 29/12: đọc trọn quyển, không ngắt giữa chừng
 49: ('u6r1', 1, 12, 'Đọc sách: Puppy’s New Job', 'Trọn quyển · lần 1: con nghe', 1),
 50: ('u6r1', 1, 12, 'Đọc sách: Puppy’s New Job', 'Trọn quyển · lần 2: con điền từ còn thiếu', 2),
 51: ('u6r1', 1, 12, 'Đọc sách: Puppy’s New Job', 'Trọn quyển · lần 3: con đọc trước', 3),
 52: ('u6bb', 1, 14, 'Big book: Whose Hat Is This?', 'Trọn quyển · lần 1: con nghe', 1),
 53: ('u6r2', 1, 12, 'Đọc sách: This Isn’t My Bag!', 'Trọn quyển · lần 1: con nghe', 1),
 54: ('u6r2', 1, 12, 'Đọc sách: This Isn’t My Bag!', 'Trọn quyển · lần 2: con điền từ còn thiếu', 2),
 55: ('u6r2', 1, 12, 'Đọc sách: This Isn’t My Bag!', 'Trọn quyển · lần 3: con đọc trước', 3),
 56: ('u6bb', 1, 14, 'Big book: Whose Hat Is This?', 'Trọn quyển · lần 2: con điền từ còn thiếu', 2),
}
# TỪ MỚI dạy TRƯỚC khi đọc: xếp lại theo sách (khung cũ dạy farmer ngày 50, don't worry 51, oh dear 52 trong khi sách ngày 49 đã dùng)
TM = {
 49: ['job', 'driver', 'chef', 'farmer', 'mom', 'oh dear', "don't worry", 'work'],
 50: ['doctor', 'student', 'employee', 'firefighter'],
 51: ['nurse', 'dentist', "it's OK", 'goat'],
 52: ['dad', 'love', 'everyone', 'all', 'than'],
 53: ['my dad', 'my mom', 'radio', 'my older sister'],
 54: ['my older brother', 'my older sister', 'my older sister is a chef', 'than'],   # 'older' không có thẻ Trung riêng, học qua anh/chị
 55: ['go to the hospital to work', 'my mom', 'my dad'],   # 1 cụm mới + 2 từ hôm kia để đủ câu hỏi
}
# MẪU CÂU dạy TRƯỚC khi đọc: câu đầu dùng từ con đã biết (teacher, school), các câu sau thay từ.
# (khung Anh, khung Trung, lời thầy, [(Anh, Trung, pinyin, thẻ tranh, chữ thay Anh, chữ thay Trung, [chữ nhiễu Anh])])
MAU = {
 49: [('He is a ___.', '他是___。', 'Câu này nói ai làm nghề gì. Trong sách, bạn cún Puppy được viết là 它, cũng đọc là tā.', [
        ('He is a teacher.', '他是老师。', 'Tā shì lǎoshī.', 'is a teacher', 'teacher', '老师', []),
        ('He is a driver!', '他是司机！', 'Tā shì sījī!', 'is a driver', 'driver', '司机', ['chef', 'farmer']),
        ('He is a farmer!', '他是农民！', 'Tā shì nóngmín!', 'is a farmer', 'farmer', '农民', ['driver', 'teacher'])]),
      ('He works at the ___.', '他在___工作。', 'Câu này nói ai làm việc ở đâu. Tiếng Trung nói nơi làm việc trước, rồi mới nói 工作.', [
        ('He works at a school.', '他在学校工作。', 'Tā zài xuéxiào gōngzuò.', 'school', 'school', '学校', []),
        ('He works at the restaurant.', '他在饭店工作。', 'Tā zài fàndiàn gōngzuò.', 'restaurant', 'restaurant', '饭店', ['hospital', 'school']),
        ('He works with the ducks.', '他和鸭子一起工作。', 'Tā hé yāzi yìqǐ gōngzuò.', '#u6bb-9', 'with the ducks', '和鸭子一起', ['at the school', 'at the hospital'])])],
 52: [('What does he do? He is a ___.', '他做什么工作？他是___。', 'Con hỏi nghề của một người, rồi trả lời.', [
        ('What does he do? He is a chef!', '他做什么工作？他是厨师！', 'Tā zuò shénme gōngzuò? Tā shì chúshī!', '#u6bb-5', 'chef', '厨师', []),
        ('What does he do? He is a driver!', '他做什么工作？他是司机！', 'Tā zuò shénme gōngzuò? Tā shì sījī!', 'is a driver', 'driver', '司机', ['farmer', 'chef']),
        ('What does he do? He is a farmer!', '他做什么工作？他是农民！', 'Tā zuò shénme gōngzuò? Tā shì nóngmín!', 'is a farmer', 'farmer', '农民', ['driver', 'student']),
        ('What does she do? She is a nurse!', '她做什么工作？她是护士！', 'Tā zuò shénme gōngzuò? Tā shì hùshi!', 'is a nurse', 'nurse', '护士', ['dentist', 'chef']),
        ('What does she do? She is a dentist!', '她做什么工作？她是牙医。', 'Tā zuò shénme gōngzuò? Tā shì yáyī.', '#u6bb-7', 'dentist', '牙医', ['nurse', 'student'])])],
 53: [('___ is a ___. He opens the bag.', '___是___。他打开包。', 'Câu này nói nghề, rồi nói người đó mở túi.', [
        ('Dad is a driver. He opens the bag.', '爸爸是司机。他打开包。', 'Bàba shì sījī. Tā dǎkāi bāo.', '#u6r2-3', 'driver', '司机', []),
        ('Mom is a nurse. She opens the bag.', '妈妈是护士。她打开包。', 'Māma shì hùshi. Tā dǎkāi bāo.', '#u6r2-5', 'nurse', '护士', ['driver', 'farmer']),
        ('Grandpa is a farmer. He opens the bag.', '爷爷是农民。他打开包。', 'Yéye shì nóngmín. Tā dǎkāi bāo.', '#u6r2-7', 'farmer', '农民', ['student', 'nurse'])]),
      ("This isn't my ___!", '这不是我的___！', 'Con nói khi đồ này không phải của mình.', [
        ("This isn't my bag!", '这不是我的包！', 'Zhè bú shì wǒ de bāo!', 'bag', 'bag', '包', []),
        ("Oh dear! A white hat! This isn't my bag!", '哎呀！白色的帽子！这不是我的包！', 'Āiyā! Báisè de màozi! Zhè bú shì wǒ de bāo!', '#u6r2-4', 'A white hat', '白色的帽子', ['Books and pencils', 'A duck']),
        ("Oh dear! Books and pencils! This isn't my bag!", '哎呀！书和铅笔！这不是我的包！', 'Āiyā! Shū hé qiānbǐ! Zhè bú shì wǒ de bāo!', '#u6r2-6', 'Books and pencils', '书和铅笔', ['A white hat', 'A blue hat'])])],
}
# chữ nhiễu không phải thẻ từ: Anh -> Trung
NHIEU_ZH = {'at the school': '在学校', 'at the hospital': '在医院', 'Books and pencils': '书和铅笔', 'A duck': '一只鸭子', 'A white hat': '白色的帽子', 'A blue hat': '蓝色的帽子', 'with the ducks': '和鸭子一起'}
# Lần 2 (vai 2): trang có chỗ trống ngay trong sách. (trang, chữ bỏ trống, thẻ đúng, [nhiễu])
TRONG = {
 50: dict(en=[(2, 'driver', 'driver', ['chef', 'farmer']), (4, 'chef', 'chef', ['driver', 'doctor']), (6, 'farmer', 'farmer', ['chef', 'student']), (8, 'sad', 'sad', ['happy', 'love']), (9, "Don't worry", "don't worry", ['oh dear', 'go home'])],
          zh=[(3, '睡觉', 'sleep', ['sing', 'draw']), (4, '厨师', 'chef', ['driver', 'farmer']), (6, '农民', 'farmer', ['doctor', 'chef']), (8, '回家', 'go home', ['sleep', 'draw']), (9, '别担心', "don't worry", ['sad', 'happy'])]),
 54: dict(en=[(3, 'driver', 'driver', ['nurse', 'farmer']), (6, 'pencils', 'pencil', ['duck', 'radio']), (7, 'farmer', 'farmer', ['student', 'dentist']), (10, 'duck', 'duck', ['goat', 'pencil']), (11, 'draw', 'draw', ['sing', 'read'])],
          zh=[(5, '护士', 'nurse', ['driver', 'chef']), (6, '书', 'book', ['radio', 'duck']), (7, '农民', 'farmer', ['dentist', 'employee']), (9, '学生', 'student', ['driver', 'nurse']), (11, '别担心', "don't worry", ["it's OK", 'happy'])]),
 56: dict(en=[(3, 'nurse', 'nurse', ['dentist', 'student']), (5, 'chef', 'chef', ['farmer', 'driver']), (7, 'dentist', 'dentist', ['nurse', 'chef']), (9, 'farmer', 'farmer', ['driver', 'employee']), (12, 'happy', 'happy', ['sad', 'blue'])],
          zh=[(3, '护士', 'nurse', ['chef', 'student']), (7, '牙医', 'dentist', ['farmer', 'driver']), (9, '农民', 'farmer', ['nurse', 'chef']), (11, '司机', 'driver', ['dentist', 'employee']), (12, '开心', 'happy', ['sad', 'white'])]),
}
# Lần 3 (vai 3): các trang con đọc trước rồi mới nghe
DOC = {51: dict(en=[2, 4, 6, 7, 10], zh=[2, 4, 6]), 55: dict(en=[2, 4, 6, 8, 11], zh=[4, 6, 11])}
THEM = {
 49: [('The chef works at the restaurant.', '厨师在饭店工作。', 'Chúshī zài fàndiàn gōngzuò.', ['chef', 'restaurant']),
      ('He is a farmer! He works with the ducks.', '他是农民！他和鸭子一起工作。', 'Tā shì nóngmín! Tā hé yāzi yìqǐ gōngzuò.', ['is a farmer', 'duck'])],
 50: [('He is an employee. He works at a shop.', '他是员工。他在商店工作。', 'Tā shì yuángōng. Tā zài shāngdiàn gōngzuò.', ['employee', 'shop']),
      ('The firefighter loves his job!', '消防员爱他的工作！', 'Xiāofángyuán ài tā de gōngzuò!', ['is a firefighter'])],
 51: [('The doctor works at a hospital.', '医生在医院工作。', 'Yīshēng zài yīyuàn gōngzuò.', ['doctor', 'hospital']),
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
 49: (['chef', 'driver', 'farmer'], ['park', 'shop'], '工作'),
 50: (['doctor', 'student', 'employee'], ['zoo', 'write'], '学生'),
 51: (['nurse', 'dentist', 'goat'], ['play', 'eat'], '牙医'),
 52: (['love', 'job', 'hospital'], ['home', 'family'], '大家'),
 53: (['dad', 'mom', 'radio'], ['chef', 'driver'], '我妈妈'),
 54: (['older', 'brother', 'firefighter'], ['doctor', 'student'], '医生'),
 55: (['restaurant', 'sister', 'teacher'], ['nurse', 'goat'], '护士'),
 56: (['school', 'work', 'thing'], ['love', 'job'], '员工'),
}
# ÔN TỪ (chị góp ý 29/12: từ ôn lung tung, không khớp bài, lật thẻ một lần thì vô ích). Luật mới:
# 5 từ cũ mỗi ngày ĐỀU có trong sách của ngày; mỗi từ đi qua: Nhớ lại -> tìm trong sách (2 lượt Anh, Trung) -> điền vào câu của sách -> Gọi lại cuối buổi -> ngày sau.
# (thẻ, dạng chữ trong lời Anh, dạng chữ trong lời Trung)
ON = {
 49: [('restaurant', 'restaurant', '饭店'), ('sleep', 'sleeping', '睡觉'), ('dinner', 'dinner', '晚饭'), ('hospital', 'hospital', '医院'), ('sad', 'sad', '难过')],
 50: [('driver', 'driver', '司机'), ('farmer', 'farmer', '农民'), ('sad', 'sad', '难过'), ('chef', 'chef', '厨师'), ('go home', 'goes home', '回家')],
 51: [('duck', 'ducks', '鸭子'), ('driver', 'driver', '司机'), ("don't worry", "Don't worry", '别担心'), ('hospital', 'hospital', '医院'), ('grandpa', 'Grandpa', '爷爷')],
 52: [('white', 'white', '白色'), ('nurse', 'nurse', '护士'), ('blue', 'blue', '蓝色'), ('dentist', 'dentist', '牙医'), ('happy', 'happy', '开心')],
 53: [('bag', 'bags?', '包'), ('driver', 'driver', '司机'), ('book', 'Books', '书'), ('nurse', 'nurse', '护士'), ('pencil', 'pencils', '铅笔')],
 54: [('duck', 'duck', '鸭子'), ('student', 'student', '学生'), ('draw', 'draw', '画'), ('farmer', 'farmer', '农民'), ("don't worry", "Don't worry", '别担心')],
 55: [('bag', 'bags?', '包'), ('draw', 'draw', '画'), ('grandpa', 'Grandpa', '爷爷'), ('pencil', 'pencils', '铅笔'), ('book', 'Books', '书')],
 56: [('farmer', 'farmer', '农民'), ('happy', 'happy', '开心'), ('dentist', 'dentist', '牙医'), ('nurse', 'nurse', '护士'), ('driver', 'driver', '司机')],
}
# Câu trong sách: (trang sách hoặc 'T0'/'T1' = trang thêm hôm nay, tiếng, chữ bỏ trống, thẻ đúng, [2 thẻ nhiễu])
CS = {   # ngày vai 2 thì chỗ trống nằm ngay trong sách (TRONG), không cần bước này
 49: [(4, 'en', 'restaurant', 'restaurant', ['hospital', 'library']), (3, 'zh', '睡觉', 'sleep', ['sing', 'read']), (5, 'en', 'dinner', 'dinner', ['book', 'bag']), (10, 'zh', '医院', 'hospital', ['shop', 'restaurant']), (8, 'en', 'sad', 'sad', ['happy', 'love']), (2, 'en', 'driver', 'driver', ['chef', 'farmer'])],
 51: [(7, 'en', 'ducks', 'duck', ['goat', 'book']), (2, 'zh', '司机', 'driver', ['chef', 'nurse']), (6, 'en', 'Grandpa', 'grandpa', ['teacher', 'nurse']), (9, 'zh', '别担心', "don't worry", ["it's OK", 'happy']), (10, 'en', 'hospital', 'hospital', ['shop', 'library']), ('T1', 'en', 'takes a walk', 'take a walk', ['sleep', 'draw'])],
 52: [(4, 'en', 'white', 'white', ['blue', 'red']), (3, 'zh', '护士', 'nurse', ['driver', 'chef']), (10, 'zh', '蓝色', 'blue', ['white', 'yellow']), (7, 'en', 'dentist', 'dentist', ['farmer', 'driver']), (12, 'en', 'happy', 'happy', ['sad', 'blue'])],
 53: [(4, 'en', 'bag', 'bag', ['radio', 'book']), (3, 'zh', '司机', 'driver', ['doctor', 'farmer']), (6, 'zh', '书', 'book', ['radio', 'duck']), (5, 'en', 'nurse', 'nurse', ['chef', 'dentist']), (6, 'en', 'pencils', 'pencil', ['duck', 'bag']), ('T0', 'en', 'radio', 'radio', ['computer', 'phone'])],
 55: [(4, 'en', 'bag', 'bag', ['radio', 'book']), (11, 'zh', '画', 'draw', ['sing', 'read']), (7, 'en', 'Grandpa', 'grandpa', ['nurse', 'teacher']), (6, 'zh', '铅笔', 'pencil', ['duck', 'radio']), (6, 'en', 'Books', 'book', ['bag', 'duck']), ('T0', 'zh', '没关系', "it's OK", ["don't worry", 'sad'])],
}
# Gọi lại cuối buổi: đủ 5 từ vừa ôn + 3 từ mới của hôm nay (hôm sau lại thành từ ôn trong sách)
MOI = {49: ['chef', 'farmer', "don't worry"], 50: ['doctor', 'student', 'employee'], 51: ['nurse', 'dentist', "it's OK"], 52: ['love', 'everyone', 'firefighter'],
       53: ['radio', 'my dad', 'my older sister'], 54: ['my mom', 'my older brother', 'doctor'], 55: ['my older brother', 'my older sister', 'doctor'], 56: ['love', 'employee', 'chef']}
GOI = {n: [w for w, _, _ in ON[n]] + MOI[n] for n in ON}
DIEN = {'dinner': ('晚饭', 'wǎnfàn'), 'oh dear': ('哎呀', 'āiyā'), 'mom': ('妈妈', 'māma'), 'dad': ('爸爸', 'bàba'), 'work': ('工作', 'gōngzuò'), 'goat': ('羊', 'yáng'), 'all': ('都', 'dōu'), "it's OK": ('没关系', 'méi guānxi')}   # thẻ thiếu chữ Trung, chữ lấy từ chính lời sách
# Câu hỏi bám truyện web cũ → hỏi lại theo sách / thẻ
TL = {
 49: [('他做什么工作？', 'Tā zuò shénme gōngzuò?', '他是老师。', 'Tā shì lǎoshī.')],
 50: [('厨师在哪儿工作？', 'Chúshī zài nǎr gōngzuò?', '他在饭店工作。', 'Tā zài fàndiàn gōngzuò.')],
 54: [('厨师在哪儿工作？', 'Chúshī zài nǎr gōngzuò?', '他在饭店工作。', 'Tā zài fàndiàn gōngzuò.')],
 55: [('Anna的爸爸在哪儿工作？', 'Anna de bàba zài nǎr gōngzuò?', '他在医院工作。', 'Tā zài yīyuàn gōngzuò.'), ('她做什么工作？', 'Tā zuò shénme gōngzuò?', '她是护士！', 'Tā shì hùshi!')],
 56: [('你做什么工作？', 'Nǐ zuò shénme gōngzuò?', '我是学生。', 'Wǒ shì xuésheng.')],
}
# Các bước cầu nối, phiên dịch, nói theo, đề: xếp lại để chỉ dùng từ đã dạy tới hôm đó (câu lấy lại từ 8 ngày cũ, giọng có sẵn)
CN = {49: 51, 50: 54, 51: 49, 54: 50}   # ngày: lấy "Cầu nối Anh – Trung" của ngày cũ nào
PDN = {
 49: ['He is a teacher.', 'He works at a school.', "What's your job? I am a chef.", 'Where does the chef work? He works at a restaurant.', 'I love my job!'],
 50: ['I am a student.', 'The teacher says the alphabet with the students.', 'She is an employee.', 'The doctor works at a hospital.', 'Write your name on the paper.'],
 51: ['She is a dentist.', 'Is she a nurse?', "Don't worry! The nurse is here.", "Sorry! – It's OK. Don't worry!", 'I think the doctor is great.'],
 52: ['The firefighter is taller than the chef.', 'We all love our jobs!', 'I love my job!', 'The chef works at the restaurant.', 'He works at a school.'],
 54: ['My mom is a doctor.', 'My older sister is a chef.', 'The doctor works at a hospital.', 'The firefighter is taller than the chef.', 'I am a student.'],
 55: ["Where does Anna's dad work?", "Where does Anna's dad work? He works at a hospital.", "Xiaomei's dad is a driver.", 'My mom is a doctor.', "Sorry! – It's OK. Don't worry!"],
}
NOI = {n: v[:3] for n, v in PDN.items()} | {53: ['My mom is a doctor.', 'My older sister is a chef.', 'He is a teacher.'], 56: ["Xiaomei's dad is a driver.", 'We all love our jobs!', 'The firefighter is taller than the chef.']}
DE = {50: ['doctor', 'student', 'chef', 'driver', 'farmer'], 51: ['nurse', 'dentist', 'employee', 'firefighter', 'doctor'], 53: ['my dad', 'my mom', 'radio', 'nurse', 'my older sister'],
      54: ['my older brother', 'dentist', 'student', 'farmer', 'employee'], 56: ['firefighter', 'nurse', 'my older brother', 'dentist', 'employee']}
KE = [3, 5, 7, 9, 11]   # ngày 56: con nhìn trang big book, tự kể nghề
# Trò chơi cũ (từ rời, một lần) thay bằng bước Câu trong sách
# Tên ngày cho con (tên cũ của web là ghi chú cho cô), câu "hôm nay con học", trang làm hình đại diện
TEN = {
 49: ('Puppy đi tìm việc', 'Con học tên nghề: driver, chef, farmer, rồi nghe trọn sách Puppy’s New Job.', 'bia'),
 50: ('Puppy đi tìm việc: con điền từ', 'Con đọc lại sách, tự điền từ còn thiếu, và học thêm: doctor, student, employee.', 11),
 51: ('Puppy đi tìm việc: con đọc trước', 'Con đọc trước rồi mới nghe sách, sau đó nghe truyện ngắn Job Day.', 12),
 52: ('Chiếc mũ này của ai?', 'Con nghe big book Whose Hat Is This? và nói ai làm nghề gì.', 'bia'),
 53: ('Đây không phải túi của mình!', 'Con học câu This isn’t my bag! rồi nghe trọn sách.', 'bia'),
 54: ('Túi của ai: con điền từ', 'Con đọc lại sách This Isn’t My Bag! và tự điền từ còn thiếu.', 10),
 55: ('Túi của ai: con đọc trước', 'Con đọc trước rồi mới nghe sách, và nói nghề của bố mẹ.', 12),
 56: ('Con kể: chiếc mũ này của ai?', 'Con nghe lại big book Whose Hat Is This? rồi tự kể lại.', 9),
}
