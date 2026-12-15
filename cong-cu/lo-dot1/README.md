# Lô giọng + tranh đợt 1 (15/12/2026)

Các script đã dùng để làm tranh, giọng và rà tiếng Trung cho web Canopy. Đường dẫn trong script trỏ vào thư mục làm việc tạm của phiên làm việc;
muốn chạy lại cần sửa biến `K`. **Khoá Gemini chỉ đọc từ biến môi trường `GEMINI_API_KEY`, không bao giờ ghi vào tệp.**

- `dung_lenh_tranh_moi.py` → 42 tờ lưới 3×3, bảng ghép ô (`cat_tranh.py` cắt theo viền trắng; `cat_tranh_lai.py` cắt tờ vẽ lại C1R01).
- `dung_the_chuong_trinh.py` → 40 thẻ do chương trình tự dựng (số thứ tự, lịch, đồng hồ…).
- `ra_zh.py` → rà tiếng Trung (từ điển + người rà độc lập).
- `dung_lenh_giong.py` → danh sách clip giọng (`../nguon/muc_giong.json`) và các file yêu cầu lô; `dung_asr_giong.py` / `doc_asr_giong.py` → nghe kiểm bằng ASR.
- `cho_lo_tranh.py` → chờ và lấy kết quả lô.
