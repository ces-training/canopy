# Workbook Canopy (mẫu Unit 1)

Dựng workbook in A4 cho con từ dữ liệu web Canopy, không gọi API trả phí, không tốn tiền.

| Việc | Lệnh (chạy trong thư mục này) |
|---|---|
| Danh mục giọng đã có | `node dump_clips.js out/clips.json` |
| Dựng 9 track nghe cho mã QR | `python3 wb_tracks.py` (ghi vào `../../nghe/t/`) |
| Trang cho con (12 trang) | `python3 wb_u1.py` rồi `python3 wb_render.py out/wb_u1_con.html out/Canopy_Workbook_U1_mau.pdf` |
| Bản của cô, tiếng Việt (4 trang) | `python3 wb_u1_co.py` rồi `python3 wb_render.py out/wb_u1_co.html out/Canopy_Workbook_U1_ban-cua-co.pdf` |
| Chụp từng trang để soi mắt | `python3 wb_shots.py` |

- `wb_render.py` báo trang nào tràn khỏi khổ A4.
- Mã QR trỏ tới `https://ces-training.github.io/canopy/nghe/?t=<mã>`; trang `nghe/` phát file `nghe/t/<mã>.mp3`.
- Chữ Hán tập viết lấy nét từ `hanzi-writer-data` (Arphic Public License, xem `hanzi/ARPHICPL.TXT`).
- Thư mục `out/` (PDF, ảnh chụp) không đưa vào kho. Kho công khai nên PDF gửi qua chat, không đẩy lên đây.
- Trang cho con không có chữ Việt; chỉ bản của cô có tiếng Việt.
