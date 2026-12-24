/* Buổi 4 · Unit 1 · Twelve Months. Web trước buổi: ngày 7–8. */
(window.BAI = window.BAI || {})[4] = {
  u: 1, t: { en: 'Twelve Months', zh: '十二个月' }, web: [7, 8], sau: [9, 10],
  dich: ['Hỏi và nói bây giờ là tháng mấy', 'Tự tìm ra quy luật số + 月', 'Hỏi bạn sinh tháng nào và nói về cả lớp', 'Viết chữ 月'],
  s: [
    { t: 'cover', p: 0, min: 0, vai: 'co', how: 'find', img: 'canh/u1/sc_B2', h: { en: 'Twelve Months', zh: '十二个月' },
      q: { en: 'Find a calendar at home.', zh: '找一找你家的日历。' },
      n: { lam: ['Đón từng con, gọi tên.', 'Con tìm lịch trong nhà (lịch treo, lịch bàn, lịch trên điện thoại ba mẹ) và giơ lên.'], noi: ['Is that your calendar?'] } },
    { t: 'today', p: 0, min: 3, vai: 'co', how: 'say', show: ['day', 'month'], h: { en: 'What month is it now?', zh: '现在是几月？' },
      n: { lam: ['Hỏi thật: hôm nay thứ mấy, tháng này tháng mấy.', 'Tháng thật của hôm nay có thể là từ mới, cô cứ nói cho con nghe.'], noi: ['Look at your calendar.', '你看日历。'], nhe: 'Con chỉ vào lịch của mình.' } },
    { t: 'mood', p: 0, min: 3, vai: 'co', how: 'fingers', h: { en: 'How are you today?', zh: '你今天怎么样？' },
      n: { lam: ['Như buổi trước, nhưng lần này một con làm người hỏi thay cô.'], noi: ['An, ask your friends!'], kho: 'Con hỏi lại bạn: And you? 你呢？' } },

    { t: 'code', p: 1, min: 4, vai: 'co', how: 'fingers', h: { en: 'Show me the NEXT day!', zh: '明天是星期几？' },
      rule: [{ ic: '👂', en: 'You hear Monday.', zh: '星期一' }, { ic: '✌️', en: 'Show Tuesday = 2', zh: '星期二' }],
      items: [{ en: 'Monday', n: 2, en2: 'Tuesday', zh2: '星期二' }, { zh: '星期四', n: 5, en2: 'Friday', zh2: '星期五' }, { en: 'Friday', n: 6, en2: 'Saturday', zh2: '星期六' }, { zh: '星期二', n: 3, en2: 'Wednesday', zh2: '星期三' }, { en: 'Saturday', n: '☀️', en2: 'Sunday', zh2: '星期天' }],
      n: { lam: ['Khó hơn buổi 3 một nấc: con giơ số của NGÀY TIẾP THEO.', 'Đếm “One, two, three!” để cả lớp giơ cùng lúc.'], noi: ['The next day!', '明天呢？'], nhe: 'Cho con giơ ngày cô đọc trước, rồi mới cộng một.' } },
    { t: 'game', p: 1, min: 3, vai: 'con', how: 'say', ic: '⚽', h: { en: 'Count to twelve!', zh: '数到十二！' },
      lines: [{ ic: '1️⃣', en: 'One!', zh: '' }, { ic: '2️⃣', en: '', zh: '二！' }, { ic: '3️⃣', en: 'Three!', zh: '' }, { ic: '🤾', en: 'Pass the ball to a friend.', zh: '把球传给朋友。' }], sec: 90,
      n: { lam: ['Đếm xen kẽ: số lẻ tiếng Anh, số chẵn tiếng Trung. Ném bóng tưởng tượng cho bạn.', 'Sai thì cả lớp cười và đếm lại từ 1, mục tiêu là đến 12.', 'Mười hai số này chính là chìa khoá của phần sau.'], noi: ['Can we get to twelve?'], nhe: 'Vòng đầu đếm cùng một tiếng.', kho: 'Bấm đồng hồ, phá kỷ lục của lớp.' } },

    { t: 'fill', p: 2, min: 4, vai: 'co', how: 'say', set: 'month', hide: [2, 3, 4, 5, 6, 7, 8, 9, 10, 11], h: { en: 'Can you find the secret?', zh: '你发现了什么？' },
      n: { lam: ['Mở 一月, 二月 rồi dừng. Con tự nói tiếp cả hàng.', 'Tháng tiếng Anh mỗi tháng một tên. Buổi này chỉ cần nhớ năm tháng tô đậm: January, March, June, October, December.'], noi: ['What’s next?', '下一个是什么？'], nhe: 'Cô giơ ngón tay, con nói số rồi thêm 月.', kho: 'Che hết, con nói ngược từ 十二月.' } },
    { t: 'pick', p: 2, min: 2, vai: 'co', how: 'fingers', h: { en: 'Which one is right?', zh: '哪个对？' },
      qs: [{ q: { en: 'March' }, o: [{ zh: '月三' }, { zh: '三月' }, { zh: '星期三' }], a: [1] }, { q: { en: 'October' }, o: [{ zh: '十月' }, { zh: '十二月' }, { zh: '六月' }], a: [0] }],
      n: { lam: ['Con giơ số cùng lúc. Hỏi một con chọn khác: vì sao con chọn số đó?'], noi: ['Tell me why.'] } },
    { t: 'bridge', p: 2, min: 3, vai: 'co', how: 'look', h: { en: 'Same or different?', zh: '什么一样？什么不一样？' },
      en: [["It's", 1], ['October', 2], ['now.', 3]], zh: [['现在', 3], ['是', 1], ['十月。', 2]], full: { en: "It's October now.", zh: '现在是十月。' },
      more: [{ en: "It's June now.", zh: '现在是六月。' }, { en: "It's December now.", zh: '现在是十二月。' }],
      n: { lam: ['Con tìm trước: chữ nào nghĩa là “now”? Nó đứng ở đâu?', 'Chốt: tiếng Trung nói 现在 đầu câu, tiếng Anh nói “now” cuối câu.'], noi: ['Where is “now”?'], kho: 'Con tự đặt câu với tháng sinh của mình.' } },

    { t: 'code', p: 3, min: 4, vai: 'co', how: 'chat', h: { en: 'Month code!', zh: '几月？' },
      rule: [{ ic: '👂', en: 'You hear June.', zh: '六月' }, { ic: '💬', en: 'Type 6', zh: '' }],
      items: [{ en: 'June', n: 6, zh2: '六月' }, { zh: '十二月', n: 12, en2: 'December' }, { en: 'January', n: 1, zh2: '一月' }, { zh: '三月', n: 3, en2: 'March' }, { en: 'October', n: 10, zh2: '十月' }],
      n: { lam: ['Con gõ số vào khung chat nhưng CHƯA gửi. Cô đếm “One, two, three, send!” thì gửi cùng lúc.', 'Con chưa biết gõ: giơ ngón tay hoặc viết số ra giấy.'], noi: ['One, two, three, send!'], nhe: 'Đọc tiếng Trung trước, tiếng Anh sau.' } },
    { t: 'chart', p: 3, min: 6, vai: 'con', how: 'say', set: 'month', h: { en: 'When is your birthday?', zh: '你的生日是几月？' }, fr: [{ en: 'My birthday is in June.', zh: '我的生日是六月。' }],
      n: { lam: ['Con hỏi con: bạn vừa trả lời sẽ hỏi bạn tiếp theo.', 'Bấm vào ô tháng, chọn tên con để đặt lên lịch của lớp.', 'Xong thì hỏi về dữ liệu thật: Who has a birthday in June? How many friends?'], noi: ['Whose birthday is in March?', '谁的生日是三月？'], nhe: 'Con giơ số tháng, cô nói tên tháng, con nhắc lại cả câu.', kho: 'Con tự hỏi một câu về bảng của lớp.' } },

    { t: 'story', p: 4, min: 2, vai: 'co', how: 'say', mode: 'look', h: { en: 'The Class Calendar', zh: '班级日历' }, q: { en: 'What are they looking at?', zh: '他们在看什么？' },
      sc: [{ img: 'canh/u1/sc_B4' }, { img: 'canh/u1/sc_B3' }],
      n: { lam: ['Đoán trước khi nghe: Bông giơ tay để hỏi gì?', 'Cho mỗi con chọn một tháng làm “tháng sinh của Bông” và viết ra giấy. Lát nữa mở xem ai đoán đúng.'], noi: ['Guess! Write it down.'] } },
    { t: 'story', p: 4, min: 3, vai: 'co', how: 'listen', mode: 'en', h: { en: 'The Class Calendar', zh: '班级日历' }, ref: 'S4',
      n: { lam: ['Dừng lâu ở “Which month is mine?”. Con giơ giấy đoán lên, rồi cô mới sang tranh cuối.'], noi: ['Show me your paper!'] } },
    { t: 'story', p: 4, min: 3, vai: 'co', how: 'listen', mode: 'zh', h: { en: 'The Class Calendar', zh: '班级日历' }, ref: 'S4',
      n: { lam: ['Lượt tiếng Trung. Con giơ số mỗi khi nghe tên một tháng.'], noi: ['请听！'] } },
    { t: 'story', p: 4, min: 3, vai: 'con', how: 'say', mode: 'dub', h: { en: 'You tell the story!', zh: '你来讲故事！' }, ref: 'S4',
      n: { lam: ['Con thay tên trong truyện bằng tên bạn trong lớp và tháng sinh thật của bạn (nhìn bảng lúc nãy).'], noi: ['Use a friend’s name!'], nhe: 'Con chỉ nói tên và tháng.' } },

    { t: 'write', p: 5, min: 6, vai: 'co', how: 'write', ch: '月', pic: '🌙', h: { en: 'Write: moon, month', zh: '写字：月' },
      words: [{ zh: '六月', en: 'June' }, { zh: '十月', en: 'October' }], sec: 90,
      n: { lam: ['Mặt trăng khuyết biến thành chữ 月: bốn nét.', 'Viết lên không trung, rồi viết ra giấy ba chữ.', 'Con viết tháng sinh của mình bằng chữ Hán, giơ lên. Các bạn đọc to.'], noi: ['Show me your birthday month!', '给我看！'], kho: 'Đặt 日 và 月 cạnh nhau: con thấy chữ gì? 明 (sáng)' } },

    { t: 'stage', p: 6, min: 3, vai: 'co', how: 'say', h: { en: 'My favourite month. Can you guess?', zh: '我最喜欢几月？猜一猜！' },
      sample: ['tranh/cake', 'cp/tu/pool', 'tranh/party'],
      n: { lam: ['SÂN CỦA CÔ. Cô cho ba gợi ý về tháng cô thích nhất: đồ vật thật, ảnh thật, hoặc diễn.', 'Lớp đoán sau mỗi gợi ý.'], cach: ['Lôi từng đồ vật ra trước camera', 'Vẽ dần trên bảng (phím B), con đoán khi chưa vẽ xong', 'Kể một kỷ niệm ngắn, dừng ở chỗ hay'], noi: ['Is it cold? Is it hot?', '冷不冷？热不热？'] } },
    { t: 'game', p: 6, min: 5, vai: 'con', how: 'talk', ic: '🎁', h: { en: 'Guess my month!', zh: '猜一猜是几月！' },
      lines: [{ ic: '🤫', en: 'Think of one month.', zh: '想一个月份。' }, { ic: '🎭', en: 'Show, draw or act.', zh: '给朋友看，画一画，演一演。' }, { ic: '❓', en: 'Is it June?', zh: '是六月吗？' }, { ic: '💬', en: 'Yes, it is! / No, it isn’t.', zh: '是！／不是。' }], sec: 45,
      n: { lam: ['45 giây để con đi tìm đồ vật hoặc nghĩ cách diễn.', 'Mỗi con lên một lượt, các bạn hỏi. Cô lùi lại, chỉ giữ nhịp.', 'Lớp từ 6 con: chia phòng nhỏ, 3 phút, rồi gọi hai con diễn lại.'], noi: ['Your turn! 该你了！'], nhe: 'Con giơ một đồ vật, cô hỏi hộ câu đầu.', kho: 'Con trả lời thêm một gợi ý bằng câu đủ.' } },

    { t: 'exit', p: 7, min: 2, vai: 'con', how: 'say', h: { en: 'When is your birthday?', zh: '你的生日是几月？' }, fr: [{ en: 'My birthday is in June.', zh: '我的生日是六月。' }],
      n: { lam: ['Lần này con nói tiếng còn lại: lúc nãy nói tiếng Anh thì giờ nói tiếng Trung.', 'Bấm tên con khi con nói xong.'] } },
    { t: 'end', p: 7, min: 1, vai: 'co', how: 'look', h: { en: 'See you next time!', zh: '下次见！' }, n: { lam: ['Khen mỗi con một điều cụ thể.', 'Dặn buổi sau nhìn đồng hồ trong nhà.'] } }
  ],
  truyen: { S4: [
    { img: 'canh/u1/sc_B4', en: "Look at the class calendar. It's October now.", zh: '你看我们班的日历。现在是十月。' },
    { img: 'canh/u1/sc_A9', en: "Leo's birthday month is June. Anna's month is December.", zh: 'Leo的生日是六月。Anna的生日是十二月。' },
    { img: 'canh/u1/sc_B3', en: 'Which month is mine? Bông looks at the calendar.', zh: '我的生日是几月？Bông看日历。' },
    { img: 'canh/u1/sc_B2', en: "It's March! Well done, Bông!", zh: '是三月！很好，Bông！' }
  ] }
};
