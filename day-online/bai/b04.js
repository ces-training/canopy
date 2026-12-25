/* Buổi 4 · Unit 1 · Twelve Months. Web trước buổi: ngày 7–8. Routine: Hát và xem → Từ vựng → Mẫu câu → Bài tập → Nói với cô và bạn → Thi đấu → Đọc sách → Chuyển ngữ → Tạm biệt.
   du:1 = trang dự phòng, mặc định ẩn, cô bật ở “Toàn buổi” (phím O). Loại trang: xem man.js. */
(window.BAI = window.BAI || {})[4] = {
 u: 1, t: {"en":"Twelve Months","zh":"十二个月"}, web: [7,8], sau: [9,10],
 dich: ["Hỏi và nói bây giờ là tháng mấy","Tự tìm ra quy luật số + 月","Hỏi bạn sinh tháng nào và nói về cả lớp","Viết chữ 月","Dịch hai chiều câu về tháng, sinh nhật"],
 s: [

  /* ===== Hát và xem ===== */
  {"t":"cover","p":0,"min":0,"vai":"co","how":"find","img":"canh/u1/sc_B2","h":{"en":"Twelve Months","zh":"十二个月"},"q":{"en":"Find a calendar at home.","zh":"找一找你家的日历。"},"n":{"lam":["Đón từng con, gọi tên.","Con tìm lịch trong nhà (lịch treo, lịch bàn, lịch trên điện thoại ba mẹ) và giơ lên."],"noi":["Is that your calendar?"]}},
  {"t":"today","p":0,"min":1,"vai":"co","how":"say","show":["day","month"],"h":{"en":"What month is it now?","zh":"现在是几月？"},"n":{"lam":["Hỏi thật: hôm nay thứ mấy, tháng này tháng mấy.","Tháng thật của hôm nay có thể là từ mới, cô cứ nói cho con nghe."],"noi":["Look at your calendar.","你看日历。"],"nhe":"Con chỉ vào lịch của mình."}},
  {"t":"song","p":0,"min":3,"vai":"con","how":"stand","yt":"R_GIt4Ccorc","l":"en","ten":"The Months Chant","h":{"en":"Sing with me!","zh":"我们一起唱！"},"viec":[{"ic":"👏","en":"Clap for every month.","zh":"拍拍手。"},{"ic":"🎂","en":"Your birthday month? Jump!","zh":"你的生日？跳一跳！"}],"n":{"lam":["Con đứng dậy hát và làm động tác. Cô hát cùng, quay mặt vào camera.","Lượt 2 (nếu còn giờ): cô tắt tiếng ở một câu để các con hát tiếp."],"nhe":"Con chỉ làm động tác, hát từ cuối câu."}},
  {"t":"song","p":0,"min":4,"vai":"co","how":"listen","yt":"CQNMamzBUZo","l":"zh","ten":"今天是星期几？ (Little Fox)","h":{"en":"Watch and listen","zh":"看一看，听一听"},"viec":[{"ic":"🖐","en":"You hear a day? Show the number.","zh":"听见星期几，就用手指回答。"}],"n":{"lam":["Giao việc nghe TRƯỚC khi bấm phát. Dừng video 1–2 lần để hỏi, không xem một mạch.","Xem xong, hai con nói điều mình nghe được, các bạn giơ ngón cái nếu đồng ý."],"noi":["What did you hear?","你听见了什么？"]}},
  {"t":"mood","p":0,"min":3,"vai":"co","how":"fingers","h":{"en":"How are you today?","zh":"你今天怎么样？"},"n":{"lam":["Như buổi trước, nhưng lần này một con làm người hỏi thay cô."],"noi":["An, ask your friends!"],"kho":"Con hỏi lại bạn: And you? 你呢？"},"du":1},

  /* ===== Từ vựng ===== */
  {"t":"code","p":1,"min":3,"vai":"co","how":"chat","h":{"en":"Month code!","zh":"几月？"},"rule":[{"ic":"👂","en":"You hear June.","zh":"六月"},{"ic":"💬","en":"Type 6","zh":""}],"items":[{"en":"June","n":6,"zh2":"六月"},{"zh":"十二月","n":12,"en2":"December"},{"en":"January","n":1,"zh2":"一月"},{"zh":"三月","n":3,"en2":"March"},{"en":"October","n":10,"zh2":"十月"}],"n":{"lam":["Con gõ số vào khung chat nhưng CHƯA gửi. Cô đếm “One, two, three, send!” thì gửi cùng lúc.","Con chưa biết gõ: giơ ngón tay hoặc viết số ra giấy."],"noi":["One, two, three, send!"],"nhe":"Đọc tiếng Trung trước, tiếng Anh sau."}},
  {"t":"fill","p":1,"min":3,"vai":"co","how":"say","set":"month","hide":[2,3,4,5,6,7,8,9,10,11],"h":{"en":"Can you find the secret?","zh":"你发现了什么？"},"n":{"lam":["Mở 一月, 二月 rồi dừng. Con tự nói tiếp cả hàng.","Tháng tiếng Anh mỗi tháng một tên. Buổi này chỉ cần nhớ năm tháng tô đậm: January, March, June, October, December."],"noi":["What’s next?","下一个是什么？"],"nhe":"Cô giơ ngón tay, con nói số rồi thêm 月.","kho":"Che hết, con nói ngược từ 十二月."}},
  {"t":"game","p":1,"min":3,"vai":"con","how":"say","ic":"⚽","h":{"en":"Count to twelve!","zh":"数到十二！"},"lines":[{"ic":"1️⃣","en":"One!","zh":""},{"ic":"2️⃣","en":"","zh":"二！"},{"ic":"3️⃣","en":"Three!","zh":""},{"ic":"🤾","en":"Pass the ball to a friend.","zh":"把球传给朋友。"}],"sec":90,"n":{"lam":["Đếm xen kẽ: số lẻ tiếng Anh, số chẵn tiếng Trung. Ném bóng tưởng tượng cho bạn.","Sai thì cả lớp cười và đếm lại từ 1, mục tiêu là đến 12.","Mười hai số này chính là chìa khoá của phần sau."],"noi":["Can we get to twelve?"],"nhe":"Vòng đầu đếm cùng một tiếng.","kho":"Bấm đồng hồ, phá kỷ lục của lớp."},"du":1},
  {"t":"code","p":1,"min":4,"vai":"co","how":"fingers","h":{"en":"Show me the NEXT day!","zh":"明天是星期几？"},"rule":[{"ic":"👂","en":"You hear Monday.","zh":"星期一"},{"ic":"✌️","en":"Show Tuesday = 2","zh":"星期二"}],"items":[{"en":"Monday","n":2,"en2":"Tuesday","zh2":"星期二"},{"zh":"星期四","n":5,"en2":"Friday","zh2":"星期五"},{"en":"Friday","n":6,"en2":"Saturday","zh2":"星期六"},{"zh":"星期二","n":3,"en2":"Wednesday","zh2":"星期三"},{"en":"Saturday","n":"☀️","en2":"Sunday","zh2":"星期天"}],"n":{"lam":["Khó hơn buổi 3 một nấc: con giơ số của NGÀY TIẾP THEO.","Đếm “One, two, three!” để cả lớp giơ cùng lúc."],"noi":["The next day!","明天呢？"],"nhe":"Cho con giơ ngày cô đọc trước, rồi mới cộng một."},"du":1},

  /* ===== Mẫu câu ===== */
  {"t":"mau","p":2,"min":4,"vai":"co","how":"say","h":{"en":"Ask and answer","zh":"问一问，答一答"},"ask":{"en":"What month is it now?","zh":"现在是几月？"},"fr":{"en":"It's ＿ now.","zh":"现在是＿。"},"items":[{"img":"cp/tu/january","en":"It's January now.","zh":"现在是一月。"},{"img":"cp/tu/march","en":"It's March now.","zh":"现在是三月。"},{"img":"cp/tu/october","en":"It's October now.","zh":"现在是十月。"},{"img":"cp/tu/december","en":"It's December now.","zh":"现在是十二月。"}],"n":{"lam":["Cô hỏi, cả lớp đáp; rồi nửa lớp hỏi, nửa lớp đáp; rồi con hỏi con.","Mỗi thẻ: con nói câu trước, cô bấm tiếp cho hiện câu mẫu để đối chiếu.","Đi hết lượt tiếng Anh rồi mới sang tiếng Trung."],"nhe":"Con chỉ nói từ thay vào ô trống.","kho":"Con tự nghĩ từ mới để thay vào."}},
  {"t":"bridge","p":2,"min":3,"vai":"co","how":"look","h":{"en":"Same or different?","zh":"什么一样？什么不一样？"},"en":[["It's",1],["October",2],["now.",3]],"zh":[["现在",3],["是",1],["十月。",2]],"full":{"en":"It's October now.","zh":"现在是十月。"},"more":[{"en":"It's June now.","zh":"现在是六月。"},{"en":"It's December now.","zh":"现在是十二月。"}],"n":{"lam":["Con tìm trước: chữ nào nghĩa là “now”? Nó đứng ở đâu?","Chốt: tiếng Trung nói 现在 đầu câu, tiếng Anh nói “now” cuối câu."],"noi":["Where is “now”?"],"kho":"Con tự đặt câu với tháng sinh của mình."}},

  /* ===== Bài tập ===== */
  {"t":"pick","p":3,"min":2,"vai":"co","how":"fingers","h":{"en":"Which one is right?","zh":"哪个对？"},"qs":[{"q":{"en":"March"},"o":[{"zh":"月三"},{"zh":"三月"},{"zh":"星期三"}],"a":[1]},{"q":{"en":"October"},"o":[{"zh":"十月"},{"zh":"十二月"},{"zh":"六月"}],"a":[0]}],"n":{"lam":["Con giơ số cùng lúc. Hỏi một con chọn khác: vì sao con chọn số đó?"],"noi":["Tell me why."]}},
  {"t":"xep","p":3,"min":2,"vai":"co","how":"write","h":{"en":"Put the words in order","zh":"排一排"},"items":[{"en":"Look at the calendar.","w":["calendar.","Look","the","at"]},{"zh":"现在是几月？","wz":["几月？","现在","是"]}],"n":{"lam":["Con viết thứ tự số ra giấy (ví dụ 3 1 2) rồi giơ lên cùng lúc.","Mời một con đọc cả câu, rồi bấm tiếp để mở đáp án."],"noi":["Show me your numbers!"],"nhe":"Cô cho biết từ đứng đầu."}},
  {"t":"write","p":3,"min":5,"vai":"co","how":"write","ch":"月","pic":"🌙","h":{"en":"Write: moon, month","zh":"写字：月"},"words":[{"zh":"六月","en":"June"},{"zh":"十月","en":"October"}],"sec":90,"n":{"lam":["Mặt trăng khuyết biến thành chữ 月: bốn nét.","Viết lên không trung, rồi viết ra giấy ba chữ.","Con viết tháng sinh của mình bằng chữ Hán, giơ lên. Các bạn đọc to."],"noi":["Show me your birthday month!","给我看！"],"kho":"Đặt 日 và 月 cạnh nhau: con thấy chữ gì? 明 (sáng)"}},

  /* ===== Nói với cô và bạn ===== */
  {"t":"stage","p":4,"min":2,"vai":"co","how":"say","h":{"en":"My favourite month. Can you guess?","zh":"我最喜欢几月？猜一猜！"},"sample":["tranh/cake","cp/tu/pool","tranh/party"],"n":{"lam":["SÂN CỦA CÔ. Cô cho ba gợi ý về tháng cô thích nhất: đồ vật thật, ảnh thật, hoặc diễn.","Lớp đoán sau mỗi gợi ý."],"cach":["Lôi từng đồ vật ra trước camera","Vẽ dần trên bảng (phím B), con đoán khi chưa vẽ xong","Kể một kỷ niệm ngắn, dừng ở chỗ hay"],"noi":["Is it cold? Is it hot?","冷不冷？热不热？"]}},
  {"t":"chart","p":4,"min":6,"vai":"con","how":"say","set":"month","h":{"en":"When is your birthday?","zh":"你的生日是几月？"},"fr":[{"en":"My birthday is in June.","zh":"我的生日是六月。"}],"n":{"lam":["Con hỏi con: bạn vừa trả lời sẽ hỏi bạn tiếp theo.","Bấm vào ô tháng, chọn tên con để đặt lên lịch của lớp.","Xong thì hỏi về dữ liệu thật: Who has a birthday in June? How many friends?"],"noi":["Whose birthday is in March?","谁的生日是三月？"],"nhe":"Con giơ số tháng, cô nói tên tháng, con nhắc lại cả câu.","kho":"Con tự hỏi một câu về bảng của lớp."}},
  {"t":"game","p":4,"min":5,"vai":"con","how":"talk","ic":"🎁","h":{"en":"Guess my month!","zh":"猜一猜是几月！"},"lines":[{"ic":"🤫","en":"Think of one month.","zh":"想一个月份。"},{"ic":"🎭","en":"Show, draw or act.","zh":"给朋友看，画一画，演一演。"},{"ic":"❓","en":"Is it June?","zh":"是六月吗？"},{"ic":"💬","en":"Yes, it is! / No, it isn’t.","zh":"是！／不是。"}],"sec":45,"n":{"lam":["45 giây để con đi tìm đồ vật hoặc nghĩ cách diễn.","Mỗi con lên một lượt, các bạn hỏi. Cô lùi lại, chỉ giữ nhịp.","Lớp từ 6 con: chia phòng nhỏ, 3 phút, rồi gọi hai con diễn lại."],"noi":["Your turn! 该你了！"],"nhe":"Con giơ một đồ vật, cô hỏi hộ câu đầu.","kho":"Con trả lời thêm một gợi ý bằng câu đủ."},"du":1},

  /* ===== Thi đấu ===== */
  {"t":"dau","p":5,"min":7,"vai":"con","how":"write","h":{"en":"Team challenge!","zh":"比一比！"},"o":[{"l":{"en":"Say it in Chinese.","zh":"用中文说。"},"d":1,"q":{"en":"June"},"a":{"zh":"六月"}},{"l":{"en":"Say it in English.","zh":"用英语说。"},"d":1,"q":{"zh":"十二月"},"a":{"en":"December"}},{"l":{"en":"Say it in two languages.","zh":"用两种语言说。"},"d":1,"q":{"img":"cp/tu/calendar"},"a":{"en":"calendar","zh":"日历"}},{"l":{"en":"Say it in Chinese.","zh":"用中文说。"},"d":2,"q":{"en":"It's October now."},"a":{"zh":"现在是十月。"}},{"may":1,"d":1},{"l":{"en":"Say it in English.","zh":"用英语说。"},"d":2,"q":{"zh":"我的生日是六月。"},"a":{"en":"My birthday is in June."}},{"l":{"en":"Answer the question.","zh":"回答问题。"},"d":2,"q":{"en":"What month is it now?"},"a":{"song":"month"}},{"l":{"en":"Say it in two languages.","zh":"用两种语言说。"},"d":1,"q":{"img":"cp/tu/clock"},"a":{"en":"clock","zh":"钟"}},{"l":{"en":"What's next?","zh":"下一个是什么？"},"d":2,"q":{"zh":"一月，二月，……"},"a":{"en":"March","zh":"三月"}}],"n":{"lam":["Hai đội: Mặt Trời và Mặt Trăng. Bấm tên đội để đổi chỗ các con.","Một đội chọn ô, nhưng CẢ HAI đội cùng làm: viết hoặc nghĩ 10 giây, cô đếm “One, two, three!” rồi cả lớp giơ giấy hoặc nói.","Đội nào có đủ các con trả lời đúng thì cô bấm + cho đội đó. Cả hai đội cùng đúng thì cùng được sao.","Bấm tiếp: mở đáp án, bấm lần nữa: về bảng ô."],"noi":["Which number? Go, team!","加油！"],"nhe":"Đội được hội ý một lần, cô mở câu dễ (1 sao).","kho":"Con đặt câu hỏi cho đội bạn."}},

  /* ===== Đọc sách ===== */
  {"t":"story","p":6,"min":1,"vai":"co","how":"say","mode":"look","h":{"en":"The Class Calendar","zh":"班级日历"},"q":{"en":"What are they looking at?","zh":"他们在看什么？"},"sc":[{"img":"canh/u1/sc_B4"},{"img":"canh/u1/sc_B3"}],"n":{"lam":["Đoán trước khi nghe: Bông giơ tay để hỏi gì?","Cho mỗi con chọn một tháng làm “tháng sinh của Bông” và viết ra giấy. Lát nữa mở xem ai đoán đúng."],"noi":["Guess! Write it down."]}},
  {"t":"story","p":6,"min":2,"vai":"co","how":"listen","mode":"en","h":{"en":"The Class Calendar","zh":"班级日历"},"ref":"S4","n":{"lam":["Dừng lâu ở “Which month is mine?”. Con giơ giấy đoán lên, rồi cô mới sang tranh cuối."],"noi":["Show me your paper!"]}},
  {"t":"story","p":6,"min":2,"vai":"co","how":"listen","mode":"zh","h":{"en":"The Class Calendar","zh":"班级日历"},"ref":"S4","n":{"lam":["Lượt tiếng Trung. Con giơ số mỗi khi nghe tên một tháng."],"noi":["请听！"]}},
  {"t":"story","p":6,"min":2,"vai":"con","how":"say","mode":"dub","h":{"en":"You tell the story!","zh":"你来讲故事！"},"ref":"S4","n":{"lam":["Con thay tên trong truyện bằng tên bạn trong lớp và tháng sinh thật của bạn (nhìn bảng lúc nãy)."],"noi":["Use a friend’s name!"],"nhe":"Con chỉ nói tên và tháng."}},

  /* ===== Chuyển ngữ ===== */
  {"t":"dich","p":7,"min":5,"vai":"con","how":"say","h":{"en":"Little interpreter","zh":"小翻译"},"items":[{"f":"en","en":"It's October now.","zh":"现在是十月。"},{"f":"zh","en":"Look at the calendar.","zh":"你看日历。"},{"f":"en","en":"My birthday is in June.","zh":"我的生日是六月。"},{"f":"en","kho":1,"en":"Look at the calendar! It's October now. There are twelve months in a year.","zh":"你看日历！现在是十月。一年有十二个月。"}],"n":{"lam":["Leo chỉ hiểu tiếng Anh, Xiaomei chỉ hiểu tiếng Trung. Con ở giữa nói lại cho bạn kia hiểu.","Cô đóng Leo hoặc Xiaomei, làm mặt “không hiểu” nếu con nói nhầm tiếng.","Con nói ý trước, bấm tiếp mới mở câu mẫu. Nói khác câu mẫu mà đúng ý vẫn khen.","Câu cuối có ngôi sao là thử thách cho con nói tốt; con khác nói một ý."],"noi":["Xiaomei doesn’t understand. Can you help?","帮帮Leo！"],"nhe":"Hai con cùng dịch, mỗi con nửa câu."}},

  /* ===== Tạm biệt ===== */
  {"t":"exit","p":8,"min":2,"vai":"con","how":"say","h":{"en":"When is your birthday?","zh":"你的生日是几月？"},"fr":[{"en":"My birthday is in June.","zh":"我的生日是六月。"}],"n":{"lam":["Lần này con nói tiếng còn lại: lúc nãy nói tiếng Anh thì giờ nói tiếng Trung.","Bấm tên con khi con nói xong."]}},
  {"t":"end","p":8,"min":1,"vai":"co","how":"look","h":{"en":"See you next time!","zh":"下次见！"},"n":{"lam":["Khen mỗi con một điều cụ thể.","Dặn buổi sau nhìn đồng hồ trong nhà."]}},
 ],
 truyen: {
 "S4": [
  {
   "img": "canh/u1/sc_B4",
   "en": "Look at the class calendar. It's October now.",
   "zh": "你看我们班的日历。现在是十月。"
  },
  {
   "img": "canh/u1/sc_A9",
   "en": "Leo's birthday month is June. Anna's month is December.",
   "zh": "Leo的生日是六月。Anna的生日是十二月。"
  },
  {
   "img": "canh/u1/sc_B3",
   "en": "Which month is mine? Bông looks at the calendar.",
   "zh": "我的生日是几月？Bông看日历。"
  },
  {
   "img": "canh/u1/sc_B2",
   "en": "It's March! Well done, Bông!",
   "zh": "是三月！很好，Bông！"
  }
 ]
}
};
