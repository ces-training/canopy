/* Buổi 6 · Unit 1 · What Day Is It?. Web trước buổi: ngày 11–12. Routine: Hát và xem → Từ vựng → Mẫu câu → Bài tập → Nói với cô và bạn → Thi đấu → Đọc sách → Chuyển ngữ → Tạm biệt.
   du:1 = trang dự phòng, mặc định ẩn, cô bật ở “Toàn buổi” (phím O). Loại trang: xem man.js. */
(window.BAI = window.BAI || {})[6] = {
 u: 1, t: {"en":"What Day Is It?","zh":"今天星期几？"}, web: [11,12], sau: [13,14],
 dich: ["Diễn truyện What Day Is It? bằng hai tiếng","Hỏi có – không: Is it…? và ……吗？","Nói bản tin ba câu: thứ, tháng, giờ","Trả lời câu hỏi về tranh (Starters Nói phần 2)","Dịch hai chiều câu hỏi về thứ, tháng"],
 s: [

  /* ===== Hát và xem ===== */
  {"t":"cover","p":0,"min":0,"vai":"co","how":"find","img":"canh/u1/sc_R1","h":{"en":"What Day Is It?","zh":"今天星期几？"},"q":{"en":"Find a blanket for our play!","zh":"找一条毯子，我们演故事！"},"n":{"lam":["Đón từng con. Con mang ra một cái chăn nhỏ, một tờ lịch hoặc đồng hồ để lát nữa diễn."],"noi":["Today we are actors!"]}},
  {"t":"song","p":0,"min":3,"vai":"con","how":"stand","yt":"vcMmiR7jWQc","l":"en","ten":"Days Of The Week","h":{"en":"Sing with me!","zh":"我们一起唱！"},"viec":[{"ic":"🗳","en":"Sing loud, quiet or fast!","zh":"大声唱，小声唱，快一点儿唱！"}],"n":{"lam":["Con đứng dậy hát và làm động tác. Cô hát cùng, quay mặt vào camera.","Lượt 2 (nếu còn giờ): cô tắt tiếng ở một câu để các con hát tiếp."],"nhe":"Con chỉ làm động tác, hát từ cuối câu."}},
  {"t":"song","p":0,"min":3,"vai":"co","how":"listen","yt":"rYDH8fEsqac","l":"zh","ten":"现在几点了？ (Little Fox)","h":{"en":"Watch and listen","zh":"看一看，听一听"},"viec":[{"ic":"✏️","en":"You hear a time? Write the number.","zh":"听见几点，就写数字。"}],"n":{"lam":["Giao việc nghe TRƯỚC khi bấm phát. Dừng video 1–2 lần để hỏi, không xem một mạch.","Xem xong, hai con nói điều mình nghe được, các bạn giơ ngón cái nếu đồng ý."],"noi":["What did you hear?","你听见了什么？"]}},
  {"t":"today","p":0,"min":1,"vai":"con","how":"say","show":["day","month","time"],"h":{"en":"Ask your teacher!","zh":"你们问，老师回答！"},"n":{"lam":["Đổi vai: các con hỏi, cô trả lời. Cô cố tình trả lời sai một câu cho con bắt lỗi."],"noi":["It’s Sunday today! No?","今天星期天！不对吗？"],"nhe":"Cô mấp máy môi câu hỏi, con nói thành tiếng."}},
  {"t":"mood","p":0,"min":3,"vai":"co","how":"fingers","h":{"en":"How are you today?","zh":"你今天怎么样？"},"n":{"lam":["Con giơ số và diễn luôn nét mặt đó. Khởi động cho phần đóng kịch."],"noi":["Show me your hungry face!"]},"du":1},

  /* ===== Từ vựng ===== */
  {"t":"tv","p":1,"min":3,"vai":"co","how":"say","h":{"en":"Words for today","zh":"今天的词语"},"nhom":[{"h":{"en":"Days","zh":"星期"},"on":1,"items":[{"en":"Monday","zh":"星期一","img":"cp/tu/monday"},{"en":"Tuesday","zh":"星期二","img":"cp/tu/tuesday"},{"en":"Wednesday","zh":"星期三","img":"cp/tu/wednesday"},{"en":"Thursday","zh":"星期四","img":"cp/tu/thursday"},{"en":"Friday","zh":"星期五","img":"cp/tu/friday"},{"en":"Saturday","zh":"星期六","img":"cp/tu/saturday"},{"en":"Sunday","zh":"星期天","img":"cp/tu/sunday","zh2":"星期日"},{"en":"week","zh":"星期","img":"cp/tu/week","vd":{"en":"What day is it today?","zh":"今天星期几？"}},{"en":"weekend","zh":"周末","img":"cp/tu/weekend","vd":{"en":"It's Saturday! It's the weekend!","zh":"今天星期六！是周末！"}}]},{"h":{"en":"Months","zh":"月份"},"on":1,"items":[{"en":"January","zh":"一月","img":"cp/tu/january"},{"en":"March","zh":"三月","img":"cp/tu/march"},{"en":"June","zh":"六月","img":"cp/tu/june"},{"en":"October","zh":"十月","img":"cp/tu/october"},{"en":"December","zh":"十二月","img":"cp/tu/december"},{"en":"month","zh":"月","img":"cp/tu/month","vd":{"en":"Twelve months!","zh":"一年有十二个月。"}},{"en":"calendar","zh":"日历","img":"cp/tu/calendar"},{"en":"now","zh":"现在","gio":"nay","vd":{"en":"What month is it now?","zh":"现在是几月？"}}]},{"h":{"en":"Time","zh":"时间"},"on":1,"items":[{"en":"o'clock","zh":"点","img":"cp/tu/o_clock","vd":{"en":"eight o'clock","zh":"八点"}},{"en":"one o'clock","zh":"一点","img":"cp/tu/one_o_clock"},{"en":"two o'clock","zh":"两点","img":"cp/tu/two_o_clock"},{"en":"seven o'clock","zh":"七点","img":"cp/tu/seven_o_clock"},{"en":"twelve o'clock","zh":"十二点","img":"cp/tu/twelve_o_clock"},{"en":"clock","zh":"钟","img":"cp/tu/clock"},{"en":"at","img":"cp/tu/at_seven_o_clock_on_monday","vd":{"en":"at seven o'clock","zh":"七点"}},{"en":"look at","zh":"看","img":"cp/tu/look_at","vd":{"en":"Look at the calendar.","zh":"你看日历。"}},{"en":"well done","zh":"很好","img":"canh/u1/sc_B2","vd":{"en":"Well done, Bông!","zh":"很好，Bông！"}}]},{"h":{"en":"More words","zh":"还有这些词"},"on":1,"items":[{"en":"pool","zh":"游泳池","img":"cp/tu/pool"},{"en":"beach","zh":"沙滩","img":"cp/tu/beach"},{"en":"shell","zh":"贝壳","img":"cp/tu/shell"},{"en":"sand","zh":"沙子","img":"cp/tu/sand"},{"en":"enjoy","zh":"喜欢","img":"cp/tu/enjoy","vd":{"en":"I enjoy the weekend.","zh":"我喜欢周末。"}},{"en":"mine","zh":"我的","im3":["nhan-vat/kids_bong_a","tranh/schoolbag"],"vd":{"en":"It's mine.","zh":"是我的。"}},{"en":"yours","zh":"你的","im3":["tranh/schoolbag","nhan-vat/kids_leo_a"],"vd":{"en":"It's yours.","zh":"是你的。"}},{"en":"paint","zh":"画画","img":"cp/tu/paint"},{"en":"monkey","zh":"猴子","img":"tranh/monkey"}]}],"n":{"lam":["Bốn bảng ôn cả unit. Bảng nào cũng hiện tranh trước, cả lớp nói; bấm tiếp mới hiện chữ.","Bấm vào thẻ con còn ngập ngừng để phóng to và nghe mẫu.","Thiếu giờ thì bấm “Chọn từ” ẩn bớt từ con đã chắc."],"noi":["What is it?","这个用中文怎么说？"],"nhe":"Con chỉ nói một tiếng, bạn khác nói tiếng kia.","kho":"Con chọn ba từ và nói thành một câu."}},
  {"t":"missing","p":1,"min":4,"vai":"co","how":"write","h":{"en":"What's missing?","zh":"什么不见了？"},"items":[{"img":"cp/tu/calendar","en":"calendar","zh":"日历"},{"img":"cp/tu/clock","en":"clock","zh":"钟"},{"img":"cp/tu/pool","en":"pool","zh":"游泳池"},{"img":"cp/tu/shell","en":"shell","zh":"贝壳"},{"img":"cp/tu/beach","en":"beach","zh":"沙滩"},{"img":"cp/tu/weekend","en":"weekend","zh":"周末"}],"order":[1,4,0],"n":{"lam":["Cho con nhìn 10 giây, nhắm mắt, bấm tiếp: một tranh biến mất.","Con vẽ hoặc viết ra giấy, giơ lên cùng lúc, rồi cả lớp nói cả hai tiếng."],"noi":["Close your eyes!","闭上眼睛！"],"nhe":"Con nói tiếng nào nhớ được trước.","kho":"Con làm người giấu: nói tên một tranh để cô đoán."}},
  {"t":"game","p":1,"min":2,"vai":"con","how":"say","ic":"⚽","h":{"en":"Catch it in Chinese!","zh":"用中文说！"},"lines":[{"ic":"🗣","en":"Say a word: June!","zh":""},{"ic":"🤾","en":"Pass the ball to a friend.","zh":"把球传给朋友。"},{"ic":"🥎","en":"","zh":"朋友用中文说：六月！"}],"sec":90,"n":{"lam":["Con ném một từ tiếng Anh, bạn bắt bằng tiếng Trung rồi ném từ mới.","Dùng từ thứ, tháng, giờ của cả unit."],"noi":["Catch it, An!"],"kho":"Đổi chiều: ném tiếng Trung, bắt tiếng Anh."},"du":1},

  /* ===== Mẫu câu ===== */
  {"t":"mau","p":2,"min":4,"vai":"co","how":"say","h":{"en":"Ask and answer","zh":"问一问，答一答"},"ask":{"en":"Yes, it is. / No, it isn’t.","zh":"是。／不是。"},"fr":{"en":"Is it ＿ today?","zh":"今天是＿吗？"},"items":[{"img":"cp/tu/on_sunday","en":"Is it Sunday today?","zh":"今天是星期天吗？"},{"img":"cp/tu/monday","en":"Is it Monday today?","zh":"今天是星期一吗？"},{"img":"cp/tu/friday","en":"Is it Friday today?","zh":"今天是星期五吗？"}],"n":{"lam":["Cô hỏi, cả lớp đáp; rồi nửa lớp hỏi, nửa lớp đáp; rồi con hỏi con.","Mỗi thẻ: con nói câu trước, cô bấm tiếp cho hiện câu mẫu để đối chiếu.","Đi hết lượt tiếng Anh rồi mới sang tiếng Trung."],"nhe":"Con chỉ nói từ thay vào ô trống.","kho":"Con tự nghĩ từ mới để thay vào."}},
  {"t":"bridge","p":2,"min":3,"vai":"co","how":"look","h":{"en":"Same or different?","zh":"什么一样？什么不一样？"},"en":[["Is it",1],["Sunday",2],["today?",3]],"zh":[["今天",3],["是",1],["星期天",2],["吗？",4]],"full":{"en":"Is it Sunday today?","zh":"今天是星期天吗？"},"more":[{"en":"Is it June now?","zh":"现在是六月吗？"}],"n":{"lam":["Con tìm chữ không có bạn bên tiếng Anh: 吗.","Chốt: tiếng Anh đưa “Is” lên đầu; tiếng Trung giữ nguyên câu, thêm 吗 ở cuối.","Con biến một câu kể thành câu hỏi bằng cách giơ tay làm dấu hỏi và nói 吗."],"noi":["今天星期一……吗？"],"kho":"Con đổi ba câu kể bất kỳ thành câu hỏi."}},

  /* ===== Bài tập ===== */
  {"t":"move","p":3,"min":2,"vai":"co","how":"stand","live":true,"h":{"en":"Yes or no?","zh":"是不是？"},"l":{"ic":"🙅","en":"No: sit down","zh":"不是：坐下"},"r":{"ic":"🙆","en":"Yes: stand up","zh":"是：站起来"},"items":[{"en":"Is it Sunday today?","a":"day0"},{"zh":"今天是星期一吗？","a":"day1"},{"en":"Is it June now?","a":"mon6"},{"zh":"现在是十二月吗？","a":"mon12"},{"zh":"今天是周末吗？","a":"we"}],"n":{"lam":["Câu hỏi về ngày thật hôm nay, web tự biết đáp án đúng.","Con đứng hoặc ngồi, rồi nói cả câu trả lời."],"noi":["No, it isn’t. It’s Thursday."],"kho":"Con nghĩ câu hỏi cho cả lớp."}},
  {"t":"pick","p":3,"min":3,"vai":"co","how":"fingers","h":{"en":"Leo's plan","zh":"Leo的计划"},"board":[{"h":"Monday","img":"cp/tu/pool"},{"h":"Wednesday","img":"cp/tu/painting"},{"h":"Saturday","img":"tranh/monkey"}],"qs":[{"q":{"zh":"Leo星期三做什么？"},"o":[{"en":"swim","zh":"游泳"},{"en":"paint","zh":"画画"},{"en":"see the monkeys","zh":"看猴子"}],"a":[1]},{"q":{"zh":"Leo星期六做什么？"},"o":[{"en":"swim","zh":"游泳"},{"en":"paint","zh":"画画"},{"en":"see the monkeys","zh":"看猴子"}],"a":[2]},{"q":{"en":"What day does Leo swim?"},"o":[{"zh":"星期一"},{"zh":"星期三"},{"zh":"星期六"}],"a":[0]}],"n":{"lam":["Lịch viết tiếng Anh, câu hỏi tiếng Trung: con phải hiểu cả hai.","Sau mỗi câu, một con nói cả câu trả lời."],"noi":["Leo星期三画画。"],"nhe":"Che bớt lịch, để lại hai ngày."}},
  {"t":"talk","p":3,"min":3,"vai":"co","how":"say","h":{"en":"Look at the picture","zh":"看图说一说"},"img":"canh/u1/sc_C3","cards":[{"en":"What's this boy's name?","zh":""},{"en":"What colour is her T-shirt?","zh":""},{"en":"What’s on the table?","zh":""},{"en":"Tell me about the cake.","zh":""}],"n":{"lam":["Starters Nói phần 2: cô chỉ vào tranh (dùng bút, phím D) rồi hỏi. Con trả lời 1–3 từ là đạt.","Câu 4 “Tell me about…” cần hai ý: big, red strawberries…"],"noi":["Leo. · Red. · A cake. · It’s big."],"nhe":"Is it red or blue?","kho":"Con hỏi bạn một câu về tranh."}},
  {"t":"write","p":3,"min":5,"vai":"co","how":"write","ch":"日","pic":"☀️","h":{"en":"Write: today","zh":"写一写：今天星期几？"},"words":[{"zh":"今天星期＿。","en":"It’s ＿ today."},{"zh":"日","en":"sun, day"},{"zh":"月","en":"moon, month"}],"sec":90,"n":{"lam":["Con viết 日 và 月 mỗi chữ hai lần, rồi viết dòng hôm nay cho bản tin sắp tới.","Giữ tờ giấy lại, lát nữa cầm lên đọc."],"noi":["Keep your paper!"]},"du":1},

  /* ===== Nói với cô và bạn ===== */
  {"t":"stage","p":4,"min":2,"vai":"co","how":"listen","h":{"en":"Hello, Canopy!","zh":"大家好！"},"sample":["cp/tu/calendar","cp/tu/month","cp/tu/clock"],"n":{"lam":["SÂN CỦA CÔ. Cô làm phát thanh viên trước để con thấy bản tin hay là thế nào: giọng, nét mặt, nhìn vào camera."],"cach":["Bản tin nghiêm túc","Bản tin hài: phát thanh viên buồn ngủ, đọc nhầm ngày cho con sửa","Bật phím F để cả màn hình chỉ còn cô"],"noi":["It’s Thursday today. It’s December. It’s seven o’clock.","今天星期四。现在是十二月。现在七点。"]}},
  {"t":"game","p":4,"min":6,"vai":"con","how":"say","ic":"🎙","h":{"en":"Canopy Radio","zh":"小小广播员"},"lines":[{"ic":"👋","en":"Hello, everyone! I'm ＿.","zh":"大家好！我是＿。"},{"ic":"🗓","en":"It's ＿ today.","zh":"今天星期＿。"},{"ic":"🌙","en":"It's ＿ now.","zh":"现在是＿月。"},{"ic":"🕖","en":"It's ＿ o'clock.","zh":"现在＿点。"}],"sec":0,"n":{"lam":["Đầu ra của unit. Mỗi con khoảng 30–40 giây, chọn một tiếng, con khá nói cả hai.","Quay màn hình Zoom đoạn này gửi ba mẹ.","Các bạn nghe xong giơ ngón cái và nói một lời khen."],"noi":["3, 2, 1… on air!"],"nhe":"Hai con làm chung một bản tin.","kho":"Thêm một câu của con: On Sunday, I…"}},

  /* ===== Thi đấu ===== */
  {"t":"dau","p":5,"min":6,"vai":"con","how":"write","h":{"en":"Team challenge!","zh":"比一比！"},"o":[{"l":{"en":"Say it in two languages.","zh":"用两种语言说。"},"d":1,"q":{"img":"cp/tu/shell"},"a":{"en":"shell","zh":"贝壳"}},{"l":{"en":"Say it in Chinese.","zh":"用中文说。"},"d":1,"q":{"en":"March"},"a":{"zh":"三月"}},{"l":{"en":"Say it in English.","zh":"用英语说。"},"d":1,"q":{"zh":"星期四"},"a":{"en":"Thursday"}},{"l":{"en":"Say it in Chinese.","zh":"用中文说。"},"d":2,"q":{"en":"What day is it today?"},"a":{"zh":"今天星期几？"}},{"may":1,"d":1},{"l":{"en":"Say it in English.","zh":"用英语说。"},"d":2,"q":{"zh":"现在是几月？"},"a":{"en":"What month is it now?"}},{"l":{"en":"Answer the question.","zh":"回答问题。"},"d":2,"q":{"zh":"现在几点？"},"a":{"song":"time"}},{"l":{"en":"Say it in two languages.","zh":"用两种语言说。"},"d":1,"q":{"img":"cp/tu/beach"},"a":{"en":"beach","zh":"沙滩"}},{"l":{"en":"Act it out!","zh":"演一演！"},"d":2,"q":{"en":"Oh no!","zh":"哎呀！"},"a":{"en":"Oh no!","zh":"哎呀！"}}],"n":{"lam":["Hai đội: Mặt Trời và Mặt Trăng. Bấm tên đội để đổi chỗ các con.","Một đội chọn ô, nhưng CẢ HAI đội cùng làm: viết hoặc nghĩ 10 giây, cô đếm “One, two, three!” rồi cả lớp giơ giấy hoặc nói.","Đội nào có đủ các con trả lời đúng thì cô bấm + cho đội đó. Cả hai đội cùng đúng thì cùng được sao.","Bấm tiếp: mở đáp án, bấm lần nữa: về bảng ô."],"noi":["Which number? Go, team!","加油！"],"nhe":"Đội được hội ý một lần, cô mở câu dễ (1 sao).","kho":"Con đặt câu hỏi cho đội bạn."}},

  /* ===== Đọc sách ===== */
  {"t":"story","p":6,"min":1,"vai":"co","how":"listen","mode":"en","h":{"en":"What Day Is It?","zh":"今天星期几？"},"ref":"S6","n":{"lam":["Cô đọc đủ giọng của từng người. Con nhắc lại câu mình thích nhất.","Con quen truyện từ web nên cô đọc nhanh, vui."],"noi":["Oh no!"]}},
  {"t":"story","p":6,"min":1,"vai":"co","how":"listen","mode":"zh","h":{"en":"What Day Is It?","zh":"今天星期几？"},"ref":"S6","n":{"lam":["Cả lớp cùng nói “哎呀！” thật to ở tranh cuối."],"noi":["哎呀！"]}},
  {"t":"hieu","p":6,"min":3,"vai":"con","how":"fingers","ref":"S6","h":{"en":"Five questions","zh":"五个问题"},"qs":[{"q":{"en":"What day is it in the story?"},"o":[{"en":"Sunday","zh":"星期天"},{"en":"Monday","zh":"星期一"},{"en":"Friday","zh":"星期五"}],"a":1,"c":2},{"q":{"zh":"Bông说今天星期天，对不对？"},"o":[{"en":"Yes, that's right.","zh":"对。"},{"en":"No, that's wrong.","zh":"不对。"}],"a":1,"c":2},{"q":{"en":"What month is it in the story?"},"o":[{"en":"October","zh":"十月"},{"en":"March","zh":"三月"},{"en":"June","zh":"六月"}],"a":0,"c":4},{"q":{"zh":"妈妈说现在几点？"},"o":[{"en":"one o'clock","zh":"一点"},{"en":"twelve o'clock","zh":"十二点"},{"en":"seven o'clock","zh":"七点"}],"a":2,"c":6},{"q":{"en":"Why does Bông say “Oh no!”?"},"o":[{"en":"It's a school day.","zh":"今天去学校。"},{"en":"It's her birthday.","zh":"今天是她的生日。"},{"en":"It's the weekend.","zh":"今天是周末。"}],"a":0,"c":7}],"n":{"lam":["Cô đọc câu hỏi, đếm “One, two, three!”, cả lớp giơ số cùng lúc. Bấm tiếp: hiện đáp án, tranh và câu trong truyện.","Đây không phải bài kiểm tra trí nhớ: con nào chưa chắc thì cô bấm “Look back” cho xem lại câu đó.","Câu hỏi tiếng này, con được trả lời bằng tiếng kia. Mỗi câu mời một con nói cả câu."],"noi":["How do you know?","你怎么知道？"],"nhe":"Con chỉ giơ số, bạn bên cạnh nói hộ câu.","kho":"Con đặt thêm một câu hỏi về truyện cho cả lớp."}},
  {"t":"cast","p":6,"min":4,"vai":"con","how":"talk","h":{"en":"Lights, camera, action!","zh":"开始表演！"},"ref":"S6","roles":[{"img":"nhan-vat/kids_bong_a","n":"Bông"},{"img":"nhan-vat/fam_bong_me_a","n":"Mom · 妈妈"}],"styles":[{"ic":"😴","en":"sleepy","zh":"很困"},{"ic":"😡","en":"angry","zh":"很生气"},{"ic":"🤖","en":"robot","zh":"机器人"},{"ic":"🤫","en":"quiet","zh":"小声"},{"ic":"😆","en":"happy","zh":"很开心"}],"n":{"lam":["Bấm vào vai để giao cho một con. Bông trùm chăn ngái ngủ, mẹ cầm lịch.","Bấm một kiểu diễn. Mỗi nhóm diễn một kiểu khác nhau nên nghe lại nhiều lần mà không chán.","Mỗi nhóm hai con: Bông và mẹ. Nhóm ba con thì thêm một con làm đồng hồ, kêu “Tick-tock!” trước câu hỏi giờ. Nhóm 1 tiếng Anh, nhóm 2 tiếng Trung. Con ngồi xem làm đạo diễn: hô “Action!” và “Cut!”.","Lớp từ 6 con: chia phòng nhỏ tập 3 phút."],"noi":["Quiet, please… Action!"],"nhe":"Cô đứng sau nhắc lời, con làm động tác.","kho":"Con thêm một câu kết của riêng nhóm."}},

  /* ===== Chuyển ngữ ===== */
  {"t":"dich","p":7,"min":5,"vai":"con","how":"say","h":{"en":"Little interpreter","zh":"小翻译"},"items":[{"f":"en","en":"Is it Sunday today?","zh":"今天是星期天吗？"},{"f":"zh","en":"No, it's Monday.","zh":"不对，今天星期一。"},{"f":"en","en":"What month is it now?","zh":"现在是几月？"},{"f":"en","kho":1,"en":"I said it was Sunday today, but I was wrong. It's Monday!","zh":"Bông说今天星期天。不对，今天星期一！"}],"n":{"lam":["Leo chỉ hiểu tiếng Anh, Xiaomei chỉ hiểu tiếng Trung. Con ở giữa nói lại cho bạn kia hiểu.","Cô đóng Leo hoặc Xiaomei, làm mặt “không hiểu” nếu con nói nhầm tiếng.","Con nói ý trước, bấm tiếp mới mở câu mẫu. Nói khác câu mẫu mà đúng ý vẫn khen.","Câu cuối có ngôi sao là thử thách cho con nói tốt; con khác nói một ý."],"noi":["Xiaomei doesn’t understand. Can you help?","帮帮Leo！"],"nhe":"Hai con cùng dịch, mỗi con nửa câu."}},

  /* ===== Tạm biệt ===== */
  {"t":"cando","p":8,"min":1,"vai":"con","how":"fingers","h":{"en":"What can you do now?","zh":"你现在会什么？"},"items":[{"en":"I can say the days.","zh":"我会说星期几。"},{"en":"I can say the months.","zh":"我会说几月。"},{"en":"I can say the time.","zh":"我会说几点。"},{"en":"I can act the story.","zh":"我会演故事。"}],"n":{"lam":["Mỗi dòng con tự chấm: 1 ngón đang tập, 2 ngón gần được, 3 ngón chắc rồi.","Cô ghi lại con nào giơ 1 để ôn đầu buổi sau."],"noi":["One, two or three?"]}},
  {"t":"exit","p":8,"min":1,"vai":"con","how":"say","h":{"en":"Say something nice to a friend!","zh":"夸一夸你的朋友！"},"fr":[{"en":"Well done, Minh!","zh":"你真棒！"}],"n":{"lam":["Mỗi con khen một bạn về vở kịch hoặc bản tin. Bấm tên con khi con nói xong."]}},
  {"t":"end","p":8,"min":1,"vai":"co","how":"look","h":{"en":"Unit 1 finished!","zh":"第一单元学完了！"},"n":{"lam":["Khen mỗi con một điều cụ thể.","Nhắc hai ngày web của Unit 2."]}},
 ],
 truyen: {
 "S6": [
  {
   "img": "canh/u1/sc_A1",
   "who": "Bông",
   "en": "What day is it today?",
   "zh": "今天星期几？"
  },
  {
   "img": "canh/u1/sc_R1",
   "who":"Bông",
   "en": "It's Sunday! No school!",
   "zh": "今天星期天！不去学校！"
  },
  {
   "img": "canh/u1/sc_R5",
   "who": "Mom",
   "en": "No, it's Monday. Look at the calendar.",
   "zh": "不对，今天星期一。你看日历。"
  },
  {
   "img": "canh/u1/sc_B7",
   "who": "Bông",
   "en": "What month is it?",
   "zh": "现在是几月？"
  },
  {
   "img": "canh/u1/sc_B8",
   "who": "Mom",
   "en": "It's October.",
   "zh": "现在是十月。"
  },
  {
   "img": "canh/u1/sc_R3",
   "who": "Bông",
   "en": "What time is it?",
   "zh": "现在几点？"
  },
  {
   "img": "canh/u1/sc_R2",
   "who": "Mom",
   "en": "It's seven o'clock.",
   "zh": "现在七点。"
  },
  {
   "img": "canh/u1/sc_R4",
   "who": "Bông",
   "en": "Oh no!",
   "zh": "哎呀！"
  }
 ]
}
};
