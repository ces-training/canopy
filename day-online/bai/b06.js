/* Buổi 6 · Unit 1 · What Day Is It? (diễn kịch, đầu ra unit). Web trước buổi: ngày 11–12. Starters Nói phần 2. */
(window.BAI = window.BAI || {})[6] = {
  u: 1, t: { en: 'What Day Is It?', zh: '今天星期几？' }, web: [11, 12], sau: [13, 14],
  dich: ['Diễn truyện What Day Is It? bằng hai tiếng', 'Hỏi có – không: Is it…? và ……吗？', 'Nói bản tin ba câu: thứ, tháng, giờ', 'Trả lời câu hỏi về tranh (Starters Nói phần 2)'],
  s: [
    { t: 'cover', p: 0, min: 0, vai: 'co', how: 'find', img: 'canh/u1/sc_R1', h: { en: 'What Day Is It?', zh: '今天星期几？' },
      q: { en: 'Find a blanket for our play!', zh: '找一条毯子，我们演故事！' },
      n: { lam: ['Đón từng con. Con mang ra một cái chăn nhỏ, một tờ lịch hoặc đồng hồ để lát nữa diễn.'], noi: ['Today we are actors!'] } },
    { t: 'today', p: 0, min: 3, vai: 'con', how: 'say', show: ['day', 'month', 'time'], h: { en: 'Ask your teacher!', zh: '你们问，老师回答！' },
      n: { lam: ['Đổi vai: các con hỏi, cô trả lời. Cô cố tình trả lời sai một câu cho con bắt lỗi.'], noi: ['It’s Sunday today! No?', '今天星期天！不对吗？'], nhe: 'Cô mấp máy môi câu hỏi, con nói thành tiếng.' } },
    { t: 'mood', p: 0, min: 3, vai: 'co', how: 'fingers', h: { en: 'How are you today?', zh: '你今天怎么样？' },
      n: { lam: ['Con giơ số và diễn luôn nét mặt đó. Khởi động cho phần đóng kịch.'], noi: ['Show me your hungry face!'] } },

    { t: 'missing', p: 1, min: 5, vai: 'co', how: 'write', h: { en: "What's missing?", zh: '什么不见了？' },
      items: [{ img: 'cp/tu/calendar', en: 'calendar', zh: '日历' }, { img: 'cp/tu/clock', en: 'clock', zh: '钟' }, { img: 'cp/tu/pool', en: 'pool', zh: '游泳池' }, { img: 'cp/tu/shell', en: 'shell', zh: '贝壳' }, { img: 'cp/tu/beach', en: 'beach', zh: '沙滩' }, { img: 'cp/tu/weekend', en: 'weekend', zh: '周末' }], order: [1, 4, 0],
      n: { lam: ['Cho con nhìn 10 giây, nhắm mắt, bấm tiếp: một tranh biến mất.', 'Con vẽ hoặc viết ra giấy, giơ lên cùng lúc, rồi cả lớp nói cả hai tiếng.'], noi: ['Close your eyes!', '闭上眼睛！'], nhe: 'Con nói tiếng nào nhớ được trước.', kho: 'Con làm người giấu: nói tên một tranh để cô đoán.' } },
    { t: 'game', p: 1, min: 2, vai: 'con', how: 'say', ic: '⚽', h: { en: 'Catch it in Chinese!', zh: '用中文说！' },
      lines: [{ ic: '🗣', en: 'Say a word: June!', zh: '' }, { ic: '🤾', en: 'Pass the ball to a friend.', zh: '把球传给朋友。' }, { ic: '🥎', en: '', zh: '朋友用中文说：六月！' }], sec: 90,
      n: { lam: ['Con ném một từ tiếng Anh, bạn bắt bằng tiếng Trung rồi ném từ mới.', 'Dùng từ thứ, tháng, giờ của cả unit.'], noi: ['Catch it, An!'], kho: 'Đổi chiều: ném tiếng Trung, bắt tiếng Anh.' } },

    { t: 'bridge', p: 2, min: 5, vai: 'co', how: 'look', h: { en: 'Same or different?', zh: '什么一样？什么不一样？' },
      en: [['Is it', 1], ['Sunday', 2], ['today?', 3]], zh: [['今天', 3], ['是', 1], ['星期天', 2], ['吗？', 4]], full: { en: 'Is it Sunday today?', zh: '今天是星期天吗？' },
      more: [{ en: 'Is it June now?', zh: '现在是六月吗？' }],
      n: { lam: ['Con tìm chữ không có bạn bên tiếng Anh: 吗.', 'Chốt: tiếng Anh đưa “Is” lên đầu; tiếng Trung giữ nguyên câu, thêm 吗 ở cuối.', 'Con biến một câu kể thành câu hỏi bằng cách giơ tay làm dấu hỏi và nói 吗.'], noi: ['今天星期一……吗？'], kho: 'Con đổi ba câu kể bất kỳ thành câu hỏi.' } },

    { t: 'move', p: 3, min: 3, vai: 'co', how: 'stand', live: true, h: { en: 'Yes or no?', zh: '是不是？' },
      l: { ic: '🙅', en: 'No: sit down', zh: '不是：坐下' }, r: { ic: '🙆', en: 'Yes: stand up', zh: '是：站起来' },
      items: [{ en: 'Is it Sunday today?', a: 'day0' }, { zh: '今天是星期一吗？', a: 'day1' }, { en: 'Is it June now?', a: 'mon6' }, { zh: '现在是十二月吗？', a: 'mon12' }, { zh: '今天是周末吗？', a: 'we' }],
      n: { lam: ['Câu hỏi về ngày thật hôm nay, web tự biết đáp án đúng.', 'Con đứng hoặc ngồi, rồi nói cả câu trả lời.'], noi: ['No, it isn’t. It’s Thursday.'], kho: 'Con nghĩ câu hỏi cho cả lớp.' } },
    { t: 'pick', p: 3, min: 5, vai: 'co', how: 'fingers', h: { en: "Leo's plan", zh: 'Leo的计划' },
      board: [{ h: 'Monday', img: 'cp/tu/pool' }, { h: 'Wednesday', img: 'cp/tu/painting' }, { h: 'Saturday', img: 'tranh/monkey' }],
      qs: [{ q: { zh: 'Leo星期三做什么？' }, o: [{ en: 'swim', zh: '游泳' }, { en: 'paint', zh: '画画' }, { en: 'see the monkeys', zh: '看猴子' }], a: [1] },
        { q: { zh: 'Leo星期六做什么？' }, o: [{ en: 'swim', zh: '游泳' }, { en: 'paint', zh: '画画' }, { en: 'see the monkeys', zh: '看猴子' }], a: [2] },
        { q: { en: 'What day does Leo swim?' }, o: [{ zh: '星期一' }, { zh: '星期三' }, { zh: '星期六' }], a: [0] }],
      n: { lam: ['Lịch viết tiếng Anh, câu hỏi tiếng Trung: con phải hiểu cả hai.', 'Sau mỗi câu, một con nói cả câu trả lời.'], noi: ['Leo星期三画画。'], nhe: 'Che bớt lịch, để lại hai ngày.' } },
    { t: 'talk', p: 3, min: 4, vai: 'co', how: 'say', h: { en: 'Look at the picture', zh: '看图说一说' }, img: 'canh/u1/sc_C3',
      cards: [{ en: "What's this boy's name?", zh: '' }, { en: 'What colour is her T-shirt?', zh: '' }, { en: 'What’s on the table?', zh: '' }, { en: 'Tell me about the cake.', zh: '' }],
      n: { lam: ['Starters Nói phần 2: cô chỉ vào tranh (dùng bút, phím D) rồi hỏi. Con trả lời 1–3 từ là đạt.', 'Câu 4 “Tell me about…” cần hai ý: big, red strawberries…'], noi: ['Leo. · Red. · A cake. · It’s big.'], nhe: 'Is it red or blue?', kho: 'Con hỏi bạn một câu về tranh.' } },

    { t: 'story', p: 4, min: 3, vai: 'co', how: 'listen', mode: 'en', h: { en: 'What Day Is It?', zh: '今天星期几？' }, ref: 'S6',
      n: { lam: ['Cô đọc đủ giọng của từng người. Con nhắc lại câu mình thích nhất.', 'Con quen truyện từ web nên cô đọc nhanh, vui.'], noi: ['Oh no!'] } },
    { t: 'story', p: 4, min: 2, vai: 'co', how: 'listen', mode: 'zh', h: { en: 'What Day Is It?', zh: '今天星期几？' }, ref: 'S6',
      n: { lam: ['Cả lớp cùng nói “哎呀！” thật to ở tranh cuối.'], noi: ['哎呀！'] } },
    { t: 'cast', p: 4, min: 9, vai: 'con', how: 'talk', h: { en: 'Lights, camera, action!', zh: '开始表演！' }, ref: 'S6',
      roles: [{ img: 'nhan-vat/kids_bong_a', n: 'Bông' }, { img: 'nhan-vat/kids_leo_a', n: 'Leo' }, { img: 'nhan-vat/fam_bong_me_a', n: 'Mom · 妈妈' }],
      styles: [{ ic: '😴', en: 'sleepy', zh: '很困' }, { ic: '😡', en: 'angry', zh: '很生气' }, { ic: '🤖', en: 'robot', zh: '机器人' }, { ic: '🤫', en: 'quiet', zh: '小声' }, { ic: '😆', en: 'happy', zh: '很开心' }],
      n: { lam: ['Bấm vào vai để giao cho một con. Bông trùm chăn ngái ngủ, mẹ cầm lịch.', 'Bấm một kiểu diễn. Mỗi nhóm diễn một kiểu khác nhau nên nghe lại nhiều lần mà không chán.', 'Nhóm 1 tiếng Anh, nhóm 2 tiếng Trung. Con ngồi xem làm đạo diễn: hô “Action!” và “Cut!”.', 'Lớp từ 6 con: chia phòng nhỏ tập 3 phút.'], noi: ['Quiet, please… Action!'], nhe: 'Cô đứng sau nhắc lời, con làm động tác.', kho: 'Con thêm một câu kết của riêng nhóm.' } },

    { t: 'write', p: 5, min: 5, vai: 'co', how: 'write', ch: '日', pic: '☀️', h: { en: 'Write: today', zh: '写一写：今天星期几？' },
      words: [{ zh: '今天星期＿。', en: 'It’s ＿ today.' }, { zh: '日', en: 'sun, day' }, { zh: '月', en: 'moon, month' }], sec: 90,
      n: { lam: ['Con viết 日 và 月 mỗi chữ hai lần, rồi viết dòng hôm nay cho bản tin sắp tới.', 'Giữ tờ giấy lại, lát nữa cầm lên đọc.'], noi: ['Keep your paper!'] } },

    { t: 'stage', p: 6, min: 2, vai: 'co', how: 'listen', h: { en: 'Hello, Canopy!', zh: '大家好！' },
      sample: ['cp/tu/calendar', 'cp/tu/month', 'cp/tu/clock'],
      n: { lam: ['SÂN CỦA CÔ. Cô làm phát thanh viên trước để con thấy bản tin hay là thế nào: giọng, nét mặt, nhìn vào camera.'], cach: ['Bản tin nghiêm túc', 'Bản tin hài: phát thanh viên buồn ngủ, đọc nhầm ngày cho con sửa', 'Bật phím F để cả màn hình chỉ còn cô'], noi: ['It’s Thursday today. It’s December. It’s seven o’clock.', '今天星期四。现在是十二月。现在七点。'] } },
    { t: 'game', p: 6, min: 5, vai: 'con', how: 'say', ic: '🎙', h: { en: 'Canopy Radio', zh: '小小广播员' },
      lines: [{ ic: '👋', en: "Hello, everyone! I'm ＿.", zh: '大家好！我是＿。' }, { ic: '🗓', en: "It's ＿ today.", zh: '今天星期＿。' }, { ic: '🌙', en: "It's ＿ now.", zh: '现在是＿月。' }, { ic: '🕖', en: "It's ＿ o'clock.", zh: '现在＿点。' }], sec: 0,
      n: { lam: ['Đầu ra của unit. Mỗi con khoảng 30–40 giây, chọn một tiếng, con khá nói cả hai.', 'Quay màn hình Zoom đoạn này gửi ba mẹ.', 'Các bạn nghe xong giơ ngón cái và nói một lời khen.'], noi: ['3, 2, 1… on air!'], nhe: 'Hai con làm chung một bản tin.', kho: 'Thêm một câu của con: On Sunday, I…' } },

    { t: 'cando', p: 7, min: 1, vai: 'con', how: 'fingers', h: { en: 'What can you do now?', zh: '你现在会什么？' },
      items: [{ en: 'I can say the days.', zh: '我会说星期几。' }, { en: 'I can say the months.', zh: '我会说几月。' }, { en: 'I can say the time.', zh: '我会说几点。' }, { en: 'I can act the story.', zh: '我会演故事。' }],
      n: { lam: ['Mỗi dòng con tự chấm: 1 ngón đang tập, 2 ngón gần được, 3 ngón chắc rồi.', 'Cô ghi lại con nào giơ 1 để ôn đầu buổi sau.'], noi: ['One, two or three?'] } },
    { t: 'exit', p: 7, min: 2, vai: 'con', how: 'say', h: { en: 'Say something nice to a friend!', zh: '夸一夸你的朋友！' }, fr: [{ en: 'Well done, Minh!', zh: '你真棒！' }],
      n: { lam: ['Mỗi con khen một bạn về vở kịch hoặc bản tin. Bấm tên con khi con nói xong.'] } },
    { t: 'end', p: 7, min: 1, vai: 'co', how: 'look', h: { en: 'Unit 1 finished!', zh: '第一单元学完了！' }, n: { lam: ['Khen mỗi con một điều cụ thể.', 'Nhắc hai ngày web của Unit 2.'] } }
  ],
  truyen: { S6: [
    { img: 'canh/u1/sc_A1', who: 'Bông', en: 'What day is it today?', zh: '今天星期几？' },
    { img: 'canh/u1/sc_R1', who: 'Leo', en: "It's Sunday! No school!", zh: '今天星期天！不去学校！' },
    { img: 'canh/u1/sc_R5', who: 'Mom', en: "No, it's Monday. Look at the calendar.", zh: '不对，今天星期一。你看日历。' },
    { img: 'canh/u1/sc_B7', who: 'Bông', en: 'What month is it?', zh: '现在是几月？' },
    { img: 'canh/u1/sc_B8', who: 'Mom', en: "It's October.", zh: '现在是十月。' },
    { img: 'canh/u1/sc_R3', who: 'Bông', en: 'What time is it?', zh: '现在几点？' },
    { img: 'canh/u1/sc_R2', who: 'Mom', en: "It's seven o'clock.", zh: '现在七点。' },
    { img: 'canh/u1/sc_R4', who: 'Bông', en: 'Oh no!', zh: '哎呀！' }
  ] }
};
