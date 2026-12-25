/* Buổi 3 · Unit 1 · Seven Days. Web trước buổi: ngày 5–6. Routine: Hát và xem → Từ vựng → Mẫu câu → Bài tập → Nói với cô và bạn → Thi đấu → Đọc sách → Chuyển ngữ → Tạm biệt.
   du:1 = trang dự phòng, mặc định ẩn, cô bật ở “Toàn buổi” (phím O). Loại trang: xem man.js. */
(window.BAI = window.BAI || {})[3] = {
 u: 1, t: {"en":"Seven Days","zh":"一个星期"}, web: [5,6], sau: [7,8],
 dich: ["Hỏi và nói hôm nay là thứ mấy bằng cả hai tiếng","Tự tìm ra quy luật 星期 + số","Hỏi bạn Is it Monday? · 是星期一吗？ để đoán ngày bí mật","Viết chữ 日","Dịch hai chiều câu về thứ cho Leo và Xiaomei"],
 s: [

  /* ===== Hát và xem ===== */
  {"t":"cover","p":0,"min":0,"vai":"co","how":"find","img":"canh/u1/sc_A7","h":{"en":"Seven Days","zh":"一个星期"},"q":{"en":"Find one thing you play with on Sunday.","zh":"找一个你星期天玩的玩具。"},"n":{"lam":["Đón từng con vào phòng, gọi tên.","Con chạy đi lấy một đồ chơi hay chơi ngày Chủ nhật, giơ lên camera."],"noi":["Hi, Minh! What’s that?"],"nhe":"Con chỉ cần giơ đồ vật và nói một từ."}},
  {"t":"bh","p":0,"min":3,"vai":"con","how":"stand","ma":"u1-seven-days","h":{"en":"Sing with me!","zh":"我们一起唱！"},"n":{"lam":["Phần 1, gọi từ: các con nhắc theo và giơ ngón tay chỉ số của ngày.","Phần 2, tiếng Anh: lượt 1 nghe và làm động tác, lượt 2 cả lớp hát.","Phần 3, tiếng Trung: vẫn giai điệu đó, con chỉ đổi lời.","Buổi sau tắt giọng mẫu (nút micro) để các con tự hát trên nền nhạc."],"noi":["Same music, new words!","一样的音乐！"],"nhe":"Con chỉ hát tên các ngày.","kho":"Con chọn hát tiếng Anh hay tiếng Trung, đổi giữa bài."}},
  {"t":"song","p":0,"min":3,"vai":"con","how":"stand","yt":"vcMmiR7jWQc","l":"en","ten":"Days Of The Week","h":{"en":"Sing with me!","zh":"我们一起唱！"},"viec":[{"ic":"🖐","en":"Count the days on your fingers.","zh":"用手指数一数。"},{"ic":"☀️","en":"Sunday = big sun!","zh":"星期天＝大太阳！"}],"n":{"lam":["Con đứng dậy hát và làm động tác. Cô hát cùng, quay mặt vào camera.","Lượt 2 (nếu còn giờ): cô tắt tiếng ở một câu để các con hát tiếp."],"nhe":"Con chỉ làm động tác, hát từ cuối câu."},"du":1},
  {"t":"song","p":0,"min":4,"vai":"co","how":"listen","yt":"NWKDy67BbwA","l":"zh","ten":"星期歌","h":{"en":"Watch and listen","zh":"看一看，听一听"},"viec":[{"ic":"🖐","en":"You hear a day? Show the number.","zh":"听见星期几，就用手指回答。"}],"n":{"lam":["Giao việc nghe TRƯỚC khi bấm phát. Dừng video 1–2 lần để hỏi, không xem một mạch.","Xem xong, hai con nói điều mình nghe được, các bạn giơ ngón cái nếu đồng ý."],"noi":["What did you hear?","你听见了什么？"],"kho":"Hỏi: Is it the same as our English song?"}},
  {"t":"today","p":0,"min":1,"vai":"co","how":"say","show":["day"],"h":{"en":"What day is it today?","zh":"今天星期几？"},"n":{"lam":["Hỏi thật về hôm nay. Cả lớp nói, rồi 2–3 con nói riêng.","Bấm tiếp để hiện ngày thật."],"noi":["What day is it today?","今天星期几？"],"nhe":"Giơ sẵn lựa chọn: Thursday or Friday?","kho":"Hỏi thêm: And tomorrow?"}},
  {"t":"mood","p":0,"min":3,"vai":"co","how":"fingers","h":{"en":"How are you today?","zh":"你今天怎么样？"},"n":{"lam":["Các con giơ ngón tay cùng lúc: 1, 2, 3 hoặc 4.","Chọn hai con khác số, hỏi thêm bằng câu của cô."],"noi":["Three? You’re hungry!","你饿了！"],"nhe":"Con giơ số, cô nói hộ cả câu, con nói theo.","kho":"Con hỏi lại cô và một bạn."},"du":1},

  /* ===== Từ vựng ===== */
  {"t":"code","p":1,"min":3,"vai":"co","how":"fingers","h":{"en":"Show me the day!","zh":"用手指回答！"},"rule":[{"ic":"☝️","en":"Monday = 1","zh":"星期一"},{"ic":"✌️","en":"Tuesday = 2","zh":"星期二"},{"ic":"☀️","en":"Sunday = big sun!","zh":"星期天"}],"items":[{"zh":"星期三","n":3,"en2":"Wednesday"},{"en":"Friday","n":5,"zh2":"星期五"},{"zh":"星期一","n":1,"en2":"Monday"},{"en":"Tuesday","n":2,"zh2":"星期二"},{"zh":"星期六","n":6,"en2":"Saturday"},{"en":"Sunday","n":"☀️","zh2":"星期天"}],"n":{"lam":["Cô đọc thứ, đếm “One, two, three!”, cả lớp giơ ngón tay cùng lúc.","Chủ nhật: vòng tay to trên đầu làm mặt trời.","Nhìn camera là biết ai chưa chắc, không cần hỏi từng con."],"noi":["Ready? One, two, three!"],"nhe":"Đọc chậm, đếm ngón tay cùng con.","kho":"Gọi một con lên làm người đọc thay cô."}},
  {"t":"fill","p":1,"min":3,"vai":"co","how":"say","set":"day","hide":[2,3,4,5],"h":{"en":"Can you find the secret?","zh":"你发现了什么？"},"n":{"lam":["Che dòng tiếng Trung từ thứ Tư. Hỏi: con đoán ô tiếp theo là gì?","Để con nói ra quy luật (星期 + số), cô chưa giải thích vội.","Mỗi lần bấm tiếp mở một ô."],"noi":["What’s next?","下一个是什么？"],"nhe":"Cô đếm 一、二、三 rồi dừng lại chờ.","kho":"Hỏi: tiếng Anh có quy luật này không?"}},
  {"t":"game","p":1,"min":2,"vai":"con","how":"say","ic":"⚽","h":{"en":"Pass the ball!","zh":"传球！"},"lines":[{"ic":"🗣","en":"Say a day: Monday!","zh":"说：星期一！"},{"ic":"🤾","en":"Pass the ball to a friend.","zh":"把球传给朋友。"},{"ic":"➡️","en":"Your friend says the next day.","zh":"朋友说：星期二！"}],"sec":90,"n":{"lam":["Cô “ném” quả bóng tưởng tượng qua camera và gọi tên con.","Con bắt bóng, nói ngày tiếp theo, ném cho bạn khác.","Vòng 1 tiếng Anh, vòng 2 tiếng Trung."],"noi":["Catch it, An!"],"nhe":"Bạn được phép nhắc thì thầm.","kho":"Ném ngược: Sunday, Saturday, Friday…"},"du":1},

  /* ===== Mẫu câu ===== */
  {"t":"mau","p":2,"min":4,"vai":"co","how":"say","h":{"en":"Ask and answer","zh":"问一问，答一答"},"ask":{"en":"What day is it today?","zh":"今天星期几？"},"fr":{"en":"It's ＿ today.","zh":"今天＿。"},"items":[{"img":"cp/tu/monday","en":"It's Monday today.","zh":"今天星期一。"},{"img":"cp/tu/wednesday","en":"It's Wednesday today.","zh":"今天星期三。"},{"img":"cp/tu/friday","en":"It's Friday today.","zh":"今天星期五。"},{"img":"cp/tu/on_sunday","en":"It's Sunday today.","zh":"今天星期天。"}],"n":{"lam":["Cô hỏi, cả lớp đáp; rồi nửa lớp hỏi, nửa lớp đáp; rồi con hỏi con.","Mỗi thẻ: con nói câu trước, cô bấm tiếp cho hiện câu mẫu để đối chiếu.","Đi hết lượt tiếng Anh rồi mới sang tiếng Trung."],"nhe":"Con chỉ nói từ thay vào ô trống.","kho":"Con tự nghĩ từ mới để thay vào."}},
  {"t":"bridge","p":2,"min":3,"vai":"co","how":"look","h":{"en":"Same or different?","zh":"什么一样？什么不一样？"},"en":[["It's",0],["Thursday",1],["today.",2]],"zh":[["今天",2],["星期四。",1]],"full":{"en":"It's Thursday today.","zh":"今天星期四。"},"more":[{"en":"It's Saturday.","zh":"今天星期六。"},{"en":"It's Friday today.","zh":"今天星期五。"}],"n":{"lam":["Để con tìm trước 20 giây: phần nào giống, phần nào đổi chỗ?","Bấm tiếp để tô màu các phần cùng nghĩa.","Chốt: tiếng Trung nói 今天 trước, không cần “It’s”."],"noi":["Where is “today”?"],"nhe":"Cô chỉ vào “today”, con chỉ chữ cùng nghĩa.","kho":"Con đổi sang một ngày khác, nói cả hai câu."}},

  /* ===== Bài tập ===== */
  {"t":"pick","p":3,"min":1,"vai":"co","how":"fingers","h":{"en":"Two are right!","zh":"有两个是对的！"},"qs":[{"q":{"en":"Which one is Sunday?"},"o":[{"zh":"星期七"},{"zh":"星期天"},{"zh":"星期日"}],"a":[1,2]}],"n":{"lam":["Bẫy hay mắc: không có 星期七.","Con giơ hai số. Cho một con bảo vệ ý của mình trước khi mở đáp án."],"noi":["Are you sure?","真的吗？"],"nhe":"Hỏi: 星期七? Yes or no?"}},
  {"t":"xep","p":3,"min":2,"vai":"co","how":"write","h":{"en":"Put the words in order","zh":"排一排"},"items":[{"en":"It's Thursday today.","w":["today.","It's","Thursday"]},{"zh":"今天是周末吗？","wz":["周末","吗？","今天","是"]}],"n":{"lam":["Con viết thứ tự số ra giấy (ví dụ 3 1 2) rồi giơ lên cùng lúc.","Mời một con đọc cả câu, rồi bấm tiếp để mở đáp án."],"noi":["Show me your numbers!"],"nhe":"Cô cho biết từ đứng đầu."}},
  {"t":"move","p":3,"min":2,"vai":"co","how":"stand","h":{"en":"School day or weekend?","zh":"上学日还是周末？"},"l":{"ic":"🪑","en":"School day: sit down","zh":"上学日：坐下"},"r":{"ic":"🕺","en":"Weekend: stand up and dance","zh":"周末：站起来，跳舞"},"items":[{"en":"Monday","a":"l"},{"zh":"星期六","a":"r"},{"en":"Wednesday","a":"l"},{"zh":"星期天","a":"r"},{"zh":"星期四","a":"l"},{"en":"It's Saturday! It's the weekend!","a":"r"}],"n":{"lam":["Cô làm cùng con, càng vui càng tốt. Đây là nhịp vận động giữa giờ.","Đọc lẫn hai tiếng, đổi tốc độ, thỉnh thoảng đọc lại ngày vừa rồi để đánh lừa."],"noi":["Freeze!"],"kho":"Một con lên đọc, cô nhảy cùng cả lớp."}},
  {"t":"write","p":3,"min":4,"vai":"co","how":"write","ch":"日","pic":"☀️","h":{"en":"Write: sun, day","zh":"写字：日"},"words":[{"zh":"星期日","en":"Sunday"},{"zh":"日历","en":"calendar"}],"sec":90,"n":{"lam":["Mặt trời biến thành chữ 日: bốn nét.","Viết lên không trung cùng cô, đọc to số nét.","Con viết ba chữ ra giấy, chọn chữ đẹp nhất giơ lên camera. Cô khen đúng một điểm cụ thể của từng con."],"noi":["Show me your best one!","给我看！"],"nhe":"Con tô trong sách bài tập trước.","kho":"Viết cả 星期日."}},

  /* ===== Nói với cô và bạn ===== */
  {"t":"stage","p":4,"min":2,"vai":"co","how":"fingers","h":{"en":"My week. One is not true!","zh":"我的一个星期。有一个不是真的！"},"sample":["tranh/swim","cp/tu/play_football","cp/tu/dance"],"n":{"lam":["SÂN CỦA CÔ. Cô kể ba việc trong tuần của cô, một việc bịa. Con giơ 1, 2, 3 để đoán.","Bấm ô ảnh để thay bằng ảnh thật của cô."],"cach":["Kể bằng ảnh thật trong điện thoại","Diễn câm ba việc, con đoán ngày","Để một con lên kể trước thay cô"],"noi":["On Saturday, I dance.","星期六，我跳舞。"]}},
  {"t":"game","p":4,"min":6,"vai":"con","how":"write","ic":"🤫","h":{"en":"My secret day","zh":"我的秘密"},"lines":[{"ic":"✏️","en":"Write one day. Don’t show us!","zh":"写星期几，别给我们看！"},{"ic":"❓","en":"Friends ask: Is it Monday?","zh":"朋友问：是星期一吗？"},{"ic":"💬","en":"Yes, it is! / No, it isn’t.","zh":"是！／不是。"},{"ic":"🎉","en":"Show your paper!","zh":"给我们看！"}],"sec":60,"n":{"lam":["Cô chơi trước một lượt để làm mẫu: viết ra giấy, úp lại.","Đồng hồ 1 phút là lúc con viết. Sau đó lần lượt từng con giữ bí mật, cả lớp hỏi.","Con giữ bí mật hỏi bằng tiếng nào, trả lời tiếng đó.","Lớp từ 6 con: chia phòng nhỏ 2–3 con sau hai lượt mẫu."],"noi":["Who can ask?","谁来问？"],"nhe":"Cô viết sẵn bảy ngày lên bảng trắng (phím B) cho con nhìn khi hỏi.","kho":"Chỉ được đoán ba lần."}},
  {"t":"game","p":4,"min":5,"vai":"con","how":"talk","ic":"🗓","h":{"en":"My week","zh":"我的一个星期"},"lines":[{"ic":"✏️","en":"Draw three days of your week.","zh":"选三天，画一画！"},{"ic":"🎤","en":"On Sunday, I swim.","zh":"星期天，我游泳。"},{"ic":"🖐","en":"Friends: show the day!","zh":"朋友们：用手指回答！"}],"bank":[{"img":"tranh/swim","en":"swim","zh":"游泳"},{"img":"tranh/read","en":"read","zh":"看书"},{"img":"cp/tu/sing","en":"sing","zh":"唱歌"},{"img":"cp/tu/dance","en":"dance","zh":"跳舞"},{"img":"cp/tu/go_to_school","en":"go to school","zh":"上学"}],"sec":60,"n":{"lam":["1 phút vẽ nhanh, hình que cũng được.","Từng con kể. Các bạn nghe và giơ ngón tay chỉ ngày vừa nghe, nên không ai ngồi chờ.","Cô ghi lại một câu hay của từng con để khen cuối buổi."],"noi":["What day does Minh swim?"],"nhe":"Con chỉ hình, nói “Sunday, swim”. Cô nhắc lại cả câu.","kho":"Kể cả ba ngày bằng tiếng Trung."},"du":1},

  /* ===== Thi đấu ===== */
  {"t":"dau","p":5,"min":7,"vai":"con","how":"write","h":{"en":"Team challenge!","zh":"比一比！"},"o":[{"l":{"en":"Say it in Chinese.","zh":"用中文说。"},"d":1,"q":{"en":"Wednesday"},"a":{"zh":"星期三"}},{"l":{"en":"Say it in English.","zh":"用英语说。"},"d":1,"q":{"zh":"星期五"},"a":{"en":"Friday"}},{"l":{"en":"Say it in two languages.","zh":"用两种语言说。"},"d":1,"q":{"img":"cp/tu/weekend"},"a":{"en":"weekend","zh":"周末"}},{"l":{"en":"Say it in Chinese.","zh":"用中文说。"},"d":2,"q":{"en":"It's Saturday today."},"a":{"zh":"今天星期六。"}},{"may":1,"d":1},{"l":{"en":"Say it in English.","zh":"用英语说。"},"d":2,"q":{"zh":"今天星期天。"},"a":{"en":"It's Sunday today."}},{"l":{"en":"Answer the question.","zh":"回答问题。"},"d":2,"q":{"zh":"今天星期几？"},"a":{"song":"day"}},{"l":{"en":"Say it in two languages.","zh":"用两种语言说。"},"d":1,"q":{"img":"cp/tu/pool"},"a":{"en":"pool","zh":"游泳池"}},{"l":{"en":"What's next?","zh":"下一个是什么？"},"d":2,"q":{"en":"Thursday, Friday, …"},"a":{"en":"Saturday","zh":"星期六"}}],"n":{"lam":["Hai đội: Mặt Trời và Mặt Trăng. Bấm tên đội để đổi chỗ các con.","Một đội chọn ô, nhưng CẢ HAI đội cùng làm: viết hoặc nghĩ 10 giây, cô đếm “One, two, three!” rồi cả lớp giơ giấy hoặc nói.","Đội nào có đủ các con trả lời đúng thì cô bấm + cho đội đó. Cả hai đội cùng đúng thì cùng được sao.","Bấm tiếp: mở đáp án, bấm lần nữa: về bảng ô."],"noi":["Which number? Go, team!","加油！"],"nhe":"Đội được hội ý một lần, cô mở câu dễ (1 sao).","kho":"Con đặt câu hỏi cho đội bạn."}},

  /* ===== Đọc sách ===== */
  {"t":"story","p":6,"min":1,"vai":"co","how":"say","mode":"look","h":{"en":"Bông's Calendar","zh":"Bông的日历"},"q":{"en":"What can you see? What day is it?","zh":"你看见了什么？今天星期几？"},"sc":[{"img":"canh/u1/sc_A3"},{"img":"canh/u1/sc_A7"}],"n":{"lam":["Chưa đọc truyện. Con nhìn tranh và đoán: ngày đi học hay cuối tuần? Vì sao?","Nhận mọi câu trả lời, kể cả một từ."],"noi":["Why? Tell me more."],"nhe":"Is it the pool or the school?"}},
  {"t":"story","p":6,"min":2,"vai":"co","how":"listen","mode":"en","h":{"en":"Bông's Calendar","zh":"Bông的日历"},"ref":"S3","n":{"lam":["Cô kể bằng giọng của cô, dừng trước chữ cuối cho con đoán.","Cả lượt tiếng Anh trước."],"noi":["School, school…?"],"nhe":"Con chỉ nói theo “school, school, school!”."}},
  {"t":"story","p":6,"min":2,"vai":"co","how":"listen","mode":"zh","h":{"en":"Bông's Calendar","zh":"Bông的日历"},"ref":"S3","n":{"lam":["Lượt tiếng Trung. Con giơ ngón tay mỗi khi nghe thấy một thứ.","Có thể mời một con đọc cùng cô."],"noi":["请听！"]}},
  {"t":"story","p":6,"min":2,"vai":"con","how":"say","mode":"dub","h":{"en":"You tell the story!","zh":"你来讲故事！"},"ref":"S3","n":{"lam":["Chữ đã ẩn. Mỗi con lồng tiếng một tranh, tự chọn tiếng Anh hay tiếng Trung.","Bấm P nếu con cần nhìn chữ gợi ý."],"noi":["Your voice, please!"],"nhe":"Hai con cùng lồng tiếng một tranh.","kho":"Thêm một câu không có trong truyện."}},

  /* ===== Chuyển ngữ ===== */
  {"t":"dich","p":7,"min":5,"vai":"con","how":"say","h":{"en":"Little interpreter","zh":"小翻译"},"items":[{"f":"en","en":"It's Monday today.","zh":"今天星期一。"},{"f":"zh","en":"It's Saturday today.","zh":"今天星期六。"},{"f":"en","en":"Saturday and Sunday: it's the weekend.","zh":"星期六、星期天是周末。"},{"f":"en","kho":1,"en":"Today is Wednesday, not Friday. I really love the weekend!","zh":"今天是星期三，不是星期五。Leo很喜欢周末！"}],"n":{"lam":["Leo chỉ hiểu tiếng Anh, Xiaomei chỉ hiểu tiếng Trung. Con ở giữa nói lại cho bạn kia hiểu.","Cô đóng Leo hoặc Xiaomei, làm mặt “không hiểu” nếu con nói nhầm tiếng.","Con nói ý trước, bấm tiếp mới mở câu mẫu. Nói khác câu mẫu mà đúng ý vẫn khen.","Câu cuối có ngôi sao là thử thách cho con nói tốt; con khác nói một ý."],"noi":["Xiaomei doesn’t understand. Can you help?","帮帮Leo！"],"nhe":"Hai con cùng dịch, mỗi con nửa câu."}},

  /* ===== Tạm biệt ===== */
  {"t":"exit","p":8,"min":2,"vai":"con","how":"say","h":{"en":"What day do you like?","zh":"你喜欢星期几？"},"fr":[{"en":"I like Saturday!","zh":"我喜欢星期六！"}],"n":{"lam":["Mỗi con nói một câu để “ra cửa”. Bấm tên con khi con nói xong.","Con ít nói nhất buổi này được mời trước."],"nhe":"Con chọn tiếng nào cũng được."}},
  {"t":"end","p":8,"min":1,"vai":"co","how":"look","h":{"en":"See you next time!","zh":"下次见！"},"n":{"lam":["Khen mỗi con một điều cụ thể cô đã ghi lại.","Nhắc hai ngày web trước buổi sau."]}},
 ],
 truyen: {
 "S3": [
  {
   "img": "canh/u1/sc_A1",
   "en": "Bông has got a red calendar.",
   "zh": "Bông有一个红色的日历。"
  },
  {
   "img": "canh/u1/sc_A3",
   "en": "Monday, Tuesday, Wednesday, Thursday, Friday: school, school, school!",
   "zh": "星期一到星期五，Bông去学校。"
  },
  {
   "img": "canh/u1/sc_A4",
   "en": "Saturday and Sunday: it's the weekend.",
   "zh": "星期六、星期天是周末。"
  },
  {
   "img": "canh/u1/sc_A7",
   "en": "On Sunday, Bông plays by the pool with Leo.",
   "zh": "星期天，Bông和Leo在游泳池边玩。"
  },
  {
   "img": "canh/u1/sc_C4",
   "en": "What day is it today? It's Monday. Hello, school!",
   "zh": "今天星期几？今天星期一。学校，你好！"
  }
 ]
}
};
