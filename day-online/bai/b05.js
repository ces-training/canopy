/* Buổi 5 · Unit 1 · What Time Is It?. Web trước buổi: ngày 9–10. Routine: Hát và xem → Từ vựng → Mẫu câu → Bài tập → Nói với cô và bạn → Thi đấu → Đọc sách → Chuyển ngữ → Tạm biệt.
   du:1 = trang dự phòng, mặc định ẩn, cô bật ở “Toàn buổi” (phím O). Loại trang: xem man.js. */
(window.BAI = window.BAI || {})[5] = {
 u: 1, t: {"en":"What Time Is It?","zh":"现在几点？"}, web: [9,10], sau: [11,12],
 dich: ["Hỏi và nói giờ chẵn bằng cả hai tiếng","Dùng đúng 两点, không nói 二点","Trả lời năm câu hỏi về mình (Starters Nói phần 4)","Nghe và viết tháng bằng chữ Hán","Dịch hai chiều câu về giờ"],
 s: [

  /* ===== Hát và xem ===== */
  {"t":"cover","p":0,"min":0,"vai":"co","how":"find","img":"cp/tu/what_time","h":{"en":"What Time Is It?","zh":"现在几点？"},"q":{"en":"Find a clock at home.","zh":"找一找你家的钟。"},"n":{"lam":["Đón từng con. Con tìm đồng hồ thật trong nhà và giơ lên hoặc chỉ cho cô xem."],"noi":["Wow, a big clock!"]}},
  {"t":"song","p":0,"min":3,"vai":"con","how":"stand","yt":"NWKDy67BbwA","l":"zh","ten":"星期歌","h":{"en":"Sing with me!","zh":"我们一起唱！"},"viec":[{"ic":"🖐","en":"You hear a day? Show the number.","zh":"听见星期几，就用手指回答。"},{"ic":"☀️","en":"Sunday = big sun!","zh":"星期天＝大太阳！"}],"n":{"lam":["Con đứng dậy hát và làm động tác. Cô hát cùng, quay mặt vào camera.","Lượt 2 (nếu còn giờ): cô tắt tiếng ở một câu để các con hát tiếp."],"nhe":"Con chỉ làm động tác, hát từ cuối câu."}},
  {"t":"song","p":0,"min":4,"vai":"co","how":"listen","yt":"HPI5qgW9GcE","l":"zh","ten":"时间歌 现在几点？","h":{"en":"Watch and listen","zh":"看一看，听一听"},"viec":[{"ic":"✏️","en":"You hear a time? Write the number.","zh":"听见几点，就写数字。"}],"n":{"lam":["Giao việc nghe TRƯỚC khi bấm phát. Dừng video 1–2 lần để hỏi, không xem một mạch.","Xem xong, hai con nói điều mình nghe được, các bạn giơ ngón cái nếu đồng ý."],"noi":["What did you hear?","你听见了什么？"]}},
  {"t":"today","p":0,"min":1,"vai":"co","how":"say","show":["day","time"],"h":{"en":"What time is it now?","zh":"现在几点？"},"n":{"lam":["Hỏi giờ thật lúc này. Nếu đang giữa giờ, cô nói giờ chẵn gần nhất rồi đi tiếp.","Mời một con làm “cô giáo” hỏi cả lớp."],"noi":["Look at your clock.","你看钟。"],"nhe":"Con chỉ nói con số."}},
  {"t":"mood","p":0,"min":3,"vai":"co","how":"fingers","h":{"en":"How are you today?","zh":"你今天怎么样？"},"n":{"lam":["Một con hỏi, cả lớp giơ số. Cô chỉ nối thêm một câu với hai con."],"kho":"Con nói thêm lý do bằng một từ hoặc một động tác."},"du":1},

  /* ===== Từ vựng ===== */
  {"t":"code","p":1,"min":3,"vai":"co","how":"chat","h":{"en":"Number code!","zh":"数字是几？"},"rule":[{"ic":"🗓","en":"Thursday = 4","zh":"星期四"},{"ic":"🌙","en":"October = 10","zh":"十月"}],"items":[{"zh":"十月","n":10,"en2":"October"},{"en":"Tuesday","n":2,"zh2":"星期二"},{"en":"June","n":6,"zh2":"六月"},{"zh":"星期五","n":5,"en2":"Friday"},{"en":"December","n":12,"zh2":"十二月"}],"n":{"lam":["Trộn thứ và tháng. Con gõ số, chờ cô đếm rồi gửi cùng lúc.","Hỏi thêm: ngày hay tháng? để con phân biệt 星期五 và 五月."],"noi":["A day or a month?","是星期几，还是几月？"],"nhe":"Chỉ dùng tháng, bỏ thứ."}},
  {"t":"clock","p":1,"min":3,"vai":"co","how":"say","h":{"en":"What time is it?","zh":"现在几点？"},"items":[1,7,12,10,3],"n":{"lam":["Bấm tiếp: kim chạy, con nói giờ, bấm tiếp để hiện chữ.","Để con tự thấy quy luật: số + 点, không cần cô nói trước.","Cô kéo kim giờ bằng chuột để ra thêm giờ bất kỳ."],"noi":["Seven what?","七……？"],"nhe":"Cô nói số, con thêm “o’clock / 点”.","kho":"Con ra giờ, cô trả lời. Cô cố tình sai cho con bắt lỗi."}},

  /* ===== Mẫu câu ===== */
  {"t":"mau","p":2,"min":4,"vai":"co","how":"say","h":{"en":"Ask and answer","zh":"问一问，答一答"},"ask":{"en":"What time is it?","zh":"现在几点？"},"fr":{"en":"It's ＿ o'clock.","zh":"现在＿点。"},"items":[{"gio":1,"en":"It's one o'clock.","zh":"现在一点。"},{"gio":2,"en":"It's two o'clock.","zh":"现在两点。"},{"gio":7,"en":"It's seven o'clock.","zh":"现在七点。"},{"gio":12,"en":"It's twelve o'clock.","zh":"现在十二点。"}],"n":{"lam":["Cô hỏi, cả lớp đáp; rồi nửa lớp hỏi, nửa lớp đáp; rồi con hỏi con.","Mỗi thẻ: con nói câu trước, cô bấm tiếp cho hiện câu mẫu để đối chiếu.","Đi hết lượt tiếng Anh rồi mới sang tiếng Trung."],"nhe":"Con chỉ nói từ thay vào ô trống.","kho":"Con tự nghĩ từ mới để thay vào."}},
  {"t":"bridge","p":2,"min":3,"vai":"co","how":"look","h":{"en":"Same or different?","zh":"什么一样？什么不一样？"},"en":[["I",1],["eat cake",2],["at twelve o'clock.",3]],"zh":[["我",1],["十二点",3],["吃蛋糕。",2]],"full":{"en":"I eat cake at twelve o'clock.","zh":"我十二点吃蛋糕。"},"more":[{"en":"I swim at two o'clock.","zh":"我两点游泳。"}],"n":{"lam":["Hỏi: giờ đứng ở đâu trong câu? Con dùng tay “bê” giờ từ cuối câu tiếng Anh lên trước việc làm trong câu tiếng Trung."],"noi":["Where is the time?"],"kho":"Con đổi giờ và việc, nói cả hai câu."}},

  /* ===== Bài tập ===== */
  {"t":"pick","p":3,"min":1,"vai":"co","how":"fingers","h":{"en":"Which one is right?","zh":"哪个对？"},"qs":[{"q":{"en":"It's two o'clock."},"o":[{"zh":"二点"},{"zh":"两点"}],"a":[1]}],"n":{"lam":["Bẫy của buổi này. Liên hệ câu con đã quen: 两个苹果, 两点."],"noi":["两个苹果，两点！"]}},
  {"t":"xep","p":3,"min":2,"vai":"co","how":"write","h":{"en":"Put the words in order","zh":"排一排"},"items":[{"en":"I eat cake at twelve o'clock.","w":["at twelve o'clock.","eat","I","cake"]},{"zh":"我十二点吃蛋糕。","wz":["吃","十二点","蛋糕。","我"]}],"n":{"lam":["Con viết thứ tự số ra giấy (ví dụ 3 1 2) rồi giơ lên cùng lúc.","Mời một con đọc cả câu, rồi bấm tiếp để mở đáp án."],"noi":["Show me your numbers!"],"nhe":"Cô cho biết từ đứng đầu."}},
  {"t":"clock","p":3,"min":2,"vai":"co","how":"stand","body":true,"h":{"en":"You are the clock!","zh":"你是钟！"},"items":[12,3,6,9],"n":{"lam":["Cả lớp đứng dậy, hai tay làm kim giờ và kim phút (tay phút luôn chỉ lên trời).","Cô đọc giờ, con làm dáng, rồi bấm tiếp cho con đối chiếu.","Nhìn camera khen ba dáng đẹp."],"noi":["Tick-tock, tick-tock, freeze!"],"kho":"Một con ra giờ, cô cũng phải làm."}},
  {"t":"write","p":3,"min":4,"vai":"co","how":"write","ch":"月","pic":"🌙","h":{"en":"Listen and write","zh":"听写：月"},"words":[{"zh":"六月","en":"June"},{"zh":"十月","en":"October"},{"zh":"十二月","en":"December"}],"sec":0,"n":{"lam":["Cô đọc tên tháng tiếng Anh, con viết chữ Hán ra giấy rồi giơ lên cùng lúc.","Xong ba tháng mới bấm tiếp cho hiện chữ để con tự chấm."],"noi":["June! Write it in Chinese.","写“六月”。"],"nhe":"Cho con nhìn số viết thường 6 → 六.","kho":"Con đọc cho các bạn viết."}},

  /* ===== Nói với cô và bạn ===== */
  {"t":"stage","p":4,"min":2,"vai":"co","how":"say","h":{"en":"My teacher's day. Guess the time!","zh":"老师的一天。猜一猜：几点？"},"sample":["tranh/bread","tranh/noodles","cp/tu/go_to_school"],"n":{"lam":["SÂN CỦA CÔ. Cô kể ba việc trong ngày của cô, con đoán giờ trước khi cô nói.","Bấm ô ảnh để thay bằng ảnh thật."],"cach":["Ảnh thật bữa sáng, đường đi làm, con mèo của cô","Cho con đoán cao hơn, thấp hơn","Một con kể về ngày của mẹ hoặc ba"],"noi":["I eat noodles at… what time?","我几点吃面条？"]}},
  {"t":"talk","p":4,"min":6,"vai":"con","how":"talk","h":{"en":"Talk show!","zh":"聊一聊！"},"img":"canh/u1/w_kids_c","cards":[{"en":"What's your name?","zh":"你叫什么名字？"},{"en":"How old are you?","zh":"你几岁？"},{"en":"What day is it today?","zh":"今天星期几？"},{"en":"What time is it now?","zh":"现在几点？"},{"en":"Do you enjoy the weekend?","zh":"你喜欢周末吗？"}],"n":{"lam":["Đây là Starters Nói phần 4 đóng vai chương trình trò chuyện. Con chọn số, thẻ lật ra câu hỏi.","Cô dẫn chương trình với hai con đầu, từ con thứ ba thì con làm người dẫn, hỏi bạn.","Micro là chiếc bút hoặc cái thìa."],"noi":["Welcome to the show!"],"nhe":"Con trả lời một từ, đúng yêu cầu của đề.","kho":"Người dẫn hỏi thêm một câu của mình."}},
  {"t":"game","p":4,"min":7,"vai":"con","how":"stand","ic":"🐺","h":{"en":"What time is it, teacher?","zh":"老师，现在几点？"},"lines":[{"ic":"🚶","en":"Stand far from the camera.","zh":"站远一点儿。"},{"ic":"❓","en":"Ask: What time is it, teacher?","zh":"问：老师，现在几点？"},{"ic":"👣","en":"Three o'clock! Three steps.","zh":"三点！走三步。"},{"ic":"🍰","en":"Twelve o'clock! Hide!","zh":"十二点！快躲起来！"}],"sec":0,"n":{"lam":["Trò “Mr Wolf” bản online: con đứng cuối phòng, cả lớp cùng hỏi to.","Cô trả lời giờ nào, con bước chừng ấy bước về phía camera.","Khi cô hô “Twelve o’clock! Cake time!”, con phải trốn khỏi camera trước khi cô “bắt”.","Lượt sau cho con làm sói. Nhắc con dọn lối đi trước khi chơi."],"noi":["It’s… twelve o’clock! Cake time!","十二点！吃蛋糕！"],"nhe":"Lượt đầu chỉ dùng tiếng Anh.","kho":"Con hỏi bằng tiếng nào, cô trả lời tiếng kia."},"du":1},

  /* ===== Thi đấu ===== */
  {"t":"dau","p":5,"min":7,"vai":"con","how":"write","h":{"en":"Team challenge!","zh":"比一比！"},"o":[{"l":{"en":"Say it in Chinese.","zh":"用中文说。"},"d":1,"q":{"en":"seven o'clock"},"a":{"zh":"七点"}},{"l":{"en":"Say it in English.","zh":"用英语说。"},"d":1,"q":{"zh":"两点"},"a":{"en":"two o'clock"}},{"l":{"en":"Act it out!","zh":"演一演！"},"d":1,"q":{"en":"three o'clock","zh":"三点"},"a":{"gio":3,"en":"three o'clock","zh":"三点"}},{"l":{"en":"Say it in Chinese.","zh":"用中文说。"},"d":2,"q":{"en":"It's twelve o'clock."},"a":{"zh":"现在十二点。"}},{"may":1,"d":1},{"l":{"en":"Say it in English.","zh":"用英语说。"},"d":2,"q":{"zh":"现在一点。"},"a":{"en":"It's one o'clock."}},{"l":{"en":"Answer the question.","zh":"回答问题。"},"d":2,"q":{"en":"What time is it now?"},"a":{"song":"time"}},{"l":{"en":"Say it in two languages.","zh":"用两种语言说。"},"d":1,"q":{"img":"cp/tu/clock"},"a":{"en":"clock","zh":"钟"}},{"l":{"en":"Say it in two languages.","zh":"用两种语言说。"},"d":2,"q":{"img":"cp/tu/october"},"a":{"en":"October","zh":"十月"}}],"n":{"lam":["Hai đội: Mặt Trời và Mặt Trăng. Bấm tên đội để đổi chỗ các con.","Một đội chọn ô, nhưng CẢ HAI đội cùng làm: viết hoặc nghĩ 10 giây, cô đếm “One, two, three!” rồi cả lớp giơ giấy hoặc nói.","Đội nào có đủ các con trả lời đúng thì cô bấm + cho đội đó. Cả hai đội cùng đúng thì cùng được sao.","Bấm tiếp: mở đáp án, bấm lần nữa: về bảng ô."],"noi":["Which number? Go, team!","加油！"],"nhe":"Đội được hội ý một lần, cô mở câu dễ (1 sao).","kho":"Con đặt câu hỏi cho đội bạn."}},

  /* ===== Đọc sách ===== */
  {"t":"story","p":6,"min":1,"vai":"co","how":"say","mode":"look","h":{"en":"Leo's Week","zh":"Leo的一个星期"},"q":{"en":"What does Leo do?","zh":"Leo做什么？"},"sc":[{"img":"canh/u1/sc_A7"},{"img":"canh/u1/sc_C6"}],"n":{"lam":["Đoán các việc trong tuần của Leo từ hai tranh.","Con ghi ra giấy hai con số: Leo bơi lúc mấy giờ? Chơi với bạn lúc mấy giờ? Lát nữa nghe để kiểm."],"noi":["Write two numbers."]}},
  {"t":"story","p":6,"min":2,"vai":"co","how":"listen","mode":"en","h":{"en":"Leo's Week","zh":"Leo的一个星期"},"ref":"S5","n":{"lam":["Con nghe và sửa hai con số trên giấy. Cô không dừng lại chỉ đáp án."],"noi":["Listen for the time!"]}},
  {"t":"story","p":6,"min":2,"vai":"co","how":"listen","mode":"zh","h":{"en":"Leo's Week","zh":"Leo的一个星期"},"ref":"S5","n":{"lam":["Lượt tiếng Trung, con kiểm lại hai con số một lần nữa."],"noi":["请听！"]}},
  {"t":"pick","p":6,"min":2,"vai":"co","how":"fingers","h":{"en":"Did you hear it?","zh":"你听见了吗？"},"qs":[{"q":{"en":"On Monday, Leo swims at…"},"o":[{"en":"two o'clock","zh":"两点"},{"en":"four o'clock","zh":"四点"},{"en":"seven o'clock","zh":"七点"}],"a":[1]},{"q":{"zh":"星期五，Leo去看……"},"o":[{"img":"tranh/monkey","zh":"猴子"},{"img":"cp/tu/pool","zh":"游泳池"},{"img":"little-seed/img/v1_n4_tu_puppy_l1","zh":"狗"}],"a":[0]}],"n":{"lam":["Con giơ số. Mỗi câu mời một con nói cả câu, không chỉ con số."],"noi":["Say it: Leo swims at…"]}},
  {"t":"story","p":6,"min":3,"vai":"con","how":"say","mode":"dub","h":{"en":"You tell the story!","zh":"你来讲故事！"},"ref":"S5","n":{"lam":["Chữ đã ẩn. Mỗi con lồng tiếng một tranh."],"noi":["Your voice, please!"]},"du":1},

  /* ===== Chuyển ngữ ===== */
  {"t":"dich","p":7,"min":5,"vai":"con","how":"say","h":{"en":"Little interpreter","zh":"小翻译"},"items":[{"f":"en","en":"It's seven o'clock.","zh":"现在七点。"},{"f":"zh","en":"It's two o'clock.","zh":"现在两点。"},{"f":"en","en":"I eat cake at twelve o'clock.","zh":"我十二点吃蛋糕。"},{"f":"en","kho":1,"en":"Look at the clock. It's twelve o'clock now.","zh":"你看钟。现在十二点。"}],"n":{"lam":["Leo chỉ hiểu tiếng Anh, Xiaomei chỉ hiểu tiếng Trung. Con ở giữa nói lại cho bạn kia hiểu.","Cô đóng Leo hoặc Xiaomei, làm mặt “không hiểu” nếu con nói nhầm tiếng.","Con nói ý trước, bấm tiếp mới mở câu mẫu. Nói khác câu mẫu mà đúng ý vẫn khen.","Câu cuối có ngôi sao là thử thách cho con nói tốt; con khác nói một ý."],"noi":["Xiaomei doesn’t understand. Can you help?","帮帮Leo！"],"nhe":"Hai con cùng dịch, mỗi con nửa câu."}},

  /* ===== Tạm biệt ===== */
  {"t":"exit","p":8,"min":2,"vai":"con","how":"say","h":{"en":"What time is it now?","zh":"现在几点？"},"fr":[{"en":"It's seven o'clock. Goodbye!","zh":"现在七点。再见！"}],"n":{"lam":["Mỗi con nhìn đồng hồ thật, nói giờ chẵn gần nhất rồi chào.","Bấm tên con khi con nói xong."]}},
  {"t":"end","p":8,"min":1,"vai":"co","how":"look","h":{"en":"See you next time!","zh":"下次见！"},"n":{"lam":["Khen mỗi con một điều cụ thể.","Buổi sau diễn kịch: con chuẩn bị một cái chăn nhỏ và một tờ lịch."]}},
 ],
 truyen: {
 "S5": [
  {
   "img": "canh/u1/sc_A7",
   "en": "On Monday, Leo swims in the pool at four o'clock.",
   "zh": "星期一，Leo四点去游泳。"
  },
  {
   "img": "canh/u1/sc_A8",
   "en": "On Wednesday, he plays with his friend at two o'clock.",
   "zh": "星期三，Leo两点和朋友一起玩。"
  },
  {
   "img": "canh/u1/sc_C6",
   "en": "On Friday, he sees the monkeys.",
   "zh": "星期五，Leo去看猴子。"
  },
  {
   "img": "little-seed/img/v1_n4_tu_puppy_l1",
   "en": "At the weekend, he plays with his dog.",
   "zh": "星期六、星期天，Leo和狗一起玩。"
  },
  {
   "img": "cp/tu/seven_o_clock",
   "en": "What time is it now? It's seven o'clock. Look at the clock, Leo!",
   "zh": "现在几点？现在七点。Leo，你看钟！"
  }
 ]
}
};
