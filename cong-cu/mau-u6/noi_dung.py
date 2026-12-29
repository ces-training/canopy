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
      ('He is a farmer. He works with his goat.', '他是农民。他和羊一起工作。', 'Tā shì nóngmín. Tā hé yáng yìqǐ gōngzuò.', ['farmer', 'goat'])],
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
# Gọi lại 6 thẻ/ngày: mô phỏng chọn từ gặp ít nhất tính đến hôm đó (mo_phong_bu.goilai), chỉ lấy thẻ đủ hai tiếng
GOI = {
 49: ['上午', '阅读', '打电话', '街', '电脑', '踢球'], 50: ['年', '时间', '分钟', '不对', '一点钟', '几月几号'],
 51: ['散步', '足球', '员工', '过生日', '长寿面', '踢'], 52: ['上午', '街', '阅读', '消防员', '运动', '时间'],
 53: ['比', '没关系', '员工', '年', '分钟', '踢球'], 54: ['散步', '收音机', '消防员', '不对', '一点钟', '电脑'],
 55: ['没关系', '我姐姐', '我哥哥', '几月几号', '过生日', '上午'], 56: ['比', '我妈妈', '收音机', '街', '踢', '员工'],
}
# Câu hỏi bám truyện web cũ → hỏi lại theo sách / thẻ
TL = {
 50: [('厨师在哪儿工作？', 'Chúshī zài nǎr gōngzuò?', '他在饭店工作。', 'Tā zài fàndiàn gōngzuò.')],
 55: [('爸爸做什么工作？', 'Bàba zuò shénme gōngzuò?', '他是司机。', 'Tā shì sījī.'), ('妈妈做什么工作？', 'Māma zuò shénme gōngzuò?', '她是护士。', 'Tā shì hùshi.')],
 56: [('你做什么工作？', 'Nǐ zuò shénme gōngzuò?', '我是学生。', 'Wǒ shì xuésheng.')],
}
KE = [3, 5, 7, 9, 11]   # ngày 56: con nhìn trang big book, tự kể nghề
BO_GAME = {51, 52, 55, 56}   # ngày nghe cả quyển thì bớt trò chơi cho vừa giờ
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
