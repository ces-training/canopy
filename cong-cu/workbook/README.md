# Workbook Canopy (mẫu Unit 1)

Dựng workbook in A4 cho con từ dữ liệu web Canopy, không gọi API trả phí, không tốn tiền.

| Việc | Lệnh (chạy trong thư mục này) |
|---|---|
| Danh mục giọng đã có | `node dump_clips.js out/clips.json` |
| Dựng 9 track nghe cho mã QR | `python3 wb_tracks.py` (ghi vào `../../nghe/t/`) |
| Trang cho con (16 trang) | `python3 wb_u1.py` rồi `python3 wb_render.py out/wb_u1_con.html out/Canopy_Workbook_U1_mau.pdf` |
| Bản của cô, tiếng Việt (5 trang) | `python3 wb_u1_co.py` rồi `python3 wb_render.py out/wb_u1_co.html out/Canopy_Workbook_U1_ban-cua-co.pdf` |
| Chụp từng trang để soi mắt | `python3 wb_shots.py` |

- `wb_render.py` báo trang nào tràn khỏi khổ A4.
- Mã QR trỏ tới `https://ces-training.github.io/canopy/nghe/?t=<mã>`; trang `nghe/` phát file `nghe/t/<mã>.mp3`.
- Chữ Hán tập viết lấy nét từ `hanzi-writer-data` (Arphic Public License, xem `hanzi/ARPHICPL.TXT`).
- Thư mục `out/` (PDF, ảnh chụp) không đưa vào kho. Kho công khai nên PDF gửi qua chat, không đẩy lên đây.
- Trang cho con không có chữ Việt; chỉ bản của cô có tiếng Việt.

## Sách đọc (Reader) A5, tách riêng khỏi workbook
- 7 truyện web nguyên vẹn (ngày 5–10 và 12; ngày 11 là bản ôn nằm trọn trong ngày 12 nên không in), đủ cảnh, theo thứ tự: `node dump_reader.js story/reader_u1.json` → `python3 wb_reader.py` (→ `out/wb_reader_u1.html`) → `python3 wb_render.py out/wb_reader_u1.html out/Canopy_Reader_U1.pdf A5 .rp`.
- `python3 wb_reader.py tracks` dựng 11 track nghe (`nghe/t/u1-r*.mp3`: ding, câu Anh, câu Trung); `python3 wb_reader.py titles` in tên track cho `nghe/index.html`.
- Trang bổ trợ: từ vựng (12 thẻ có pinyin), vẽ và kể, kể lại, nhật ký đọc. Mọi dòng chữ Trung đều có pinyin (`TITLE_PY`, hàm `zhp`).
- Giao diện: `reader.css`. Tranh cảnh dùng chung với web (`tai-nguyen/canh/u1/sc_*.webp`).

## Bài tiếng Anh (2 trang mỗi buổi)
- `wb_en.py` là nguồn dữ liệu duy nhất: `SESS` (đề cho con) và `answers()` (đáp án cho bản của cô) cùng lấy từ đây nên không thể lệch nhau.
- Đủ 5 phần Starters Đọc–Viết (P1 tick, P2 yes/no, P3 xếp chữ, P4 điền từ trong khung, P5 đọc truyện trả lời 1–3 từ) cộng bài nâng cao (sắp xếp câu, hội thoại không khung từ, viết về em, nối hỏi – đáp). Mỗi buổi khoảng 40 câu.
- `python3 wb_render.py <html> <pdf> [KHỔ=A4] [CHỌN=.page]` báo trang tràn; với sách đọc dùng `A5 .rp`.
- Lưu ý CSS: tên phông có chữ số (`Baloo 2`) phải đặt trong dấu nháy, nếu không cả khai báo `font` bị bỏ. `wb_lib.doc()` tự bọc nháy.

## Tranh cảnh truyện (vẽ AI)
- Tranh vẽ bằng lưới 3×3 (Gemini `gemini-3.1-flash-image`, 2K, gửi lô): `ve/grids.py` (câu lệnh lưới A, B, C và lưới vẽ lại R), `ve/ve.py` (gửi, lấy, cắt ô), `ve/prep.py` (ô → webp), `ve/fix_r.py` (vẽ kim đồng hồ 7:00 và xoá chữ bằng phần mềm), `ve/spend.json` (sổ chi).
- Khoá Gemini chỉ đọc từ biến môi trường `GEMINI_API_KEY`, không bao giờ ghi vào tệp. `ve.py` nạp công cụ gọi API từ kho Seedling (`canopy-dot1/tools`).

## Ô mẫu chữ Hán (田字格)
- Mỗi chữ có **một dòng hiện từng nét**: ô thứ k vẽ k nét đầu, các nét đã viết màu đen, nét mới viết tô đỏ (`tzg(..., 'step', k)`, `tzg_steps()` trong `wb_lib.py`, màu `STEP_OLD`/`STEP_NEW`). Dưới đó là hàng viết: ô mẫu cả chữ (đen), 2 ô xám để tô, 3 ô trống. Không đánh số nét, không tô cầu vồng (chị đã chọn kiểu từng nét một). Thứ tự nét lấy từ `hanzi/*.json` (hanzi-writer-data).
- Chữ 12 nét (期) cần 12 ô: ô nét cỡ 8 mm, ô viết 13 mm; các trang Trung buổi 3–6 đã thu nhỏ tranh và khoảng cách để vừa 1 tờ A4 (`.page.zh{gap:2mm}`).
- Mọi chỗ viết chữ Hán dùng chung kiểu từng nét: (1) 描一描，写一写 = dòng từng nét + hàng viết; (2) bài 写一写 buổi 3–5 = dải "How to write" (`stroke_guide()`, 7,2 mm) cho các số trong đề (二三四五六 / 一三六十 / 七十二一); (3) trang đáp án đôi bạn Check-up có dòng từng nét cạnh 三 七 六. Đề Check-up không có dải để không lộ đáp án. Dữ liệu nét 一二三四五六七十 chép từ hanzi-writer-data 2.0.1 vào `hanzi/`.
