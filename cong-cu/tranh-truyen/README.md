# Tranh truyện và tranh từ Canopy (28/12/2026)
- `canh.txt`: cảnh của từng truyện (buổi.thứ tự), cảnh kể lại dùng chung. `tu.txt`: tranh cho từ chưa có hình. `ngay.json`: truyện ↔ ngày web.
- `ve.py kiem` → `nhom <danh sách> bo` → `gui` → `lay` → `cat`; `don.py` xoá chữ lạ, cắt mép, xuất webp; `gan.py` gắn vào `canopy-data.js` (gọi từ `cong-cu/sau_build.py`). Web dạy: `bo_do.js` → `soan.py` → `dung.py`.
- Khoá Gemini chỉ đọc từ biến môi trường. Sổ chi: `chi-tieu.json`.
## Bài học
1. Lưới 4×4 cỡ 4K theo lô: rẻ nhất mà vẫn ~1.000 px mỗi ô, dùng tốt.
2. Tờ trên 5 nhân vật thì máy lẫn mặt (sai 6–8/16 ô). Xếp ô theo nhóm nhân vật (`nhom`), mỗi tờ 1–5 người: sai 0–3/16.
3. Bông và Anna hay bị lẫn (cùng tóc dài nâu, áo đỏ). Khi có cả hai, BỎ TÊN, chỉ tả tóc, da, áo ngay trong từng ô (tham số `bo`): đúng gần hết.
4. Câu hỏi đếm (số bánh, số táo): soát lại tranh với đáp án, thiếu thì chép thêm bằng phần mềm.
