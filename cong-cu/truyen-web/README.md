# Sách «Truyện web» (A5, 0 đồng)
Đóng truyện trên web thành PDF cho thư mục «Truyện web» trên Drive. Chỉ lấy truyện không trùng nhau, không trùng cốt truyện với reader và big book.

    node lay.js canopy.json                       # 106 truyện Canopy (bỏ 14 bản trùng, bản ôn: hằng BO)
    node lay-lssd.js <kho web lớp offline> ls.json   # Little Seed U4, 5, 10, 11; Seedling U7
    python3 sach.py Canopy canopy.json out/cp
    python3 sach.py "Little Seed" ls.json out/ls
    python3 sach.py Seedling ls.json out/sd

`cat-zh.json`: chỗ cắt lời Trung cho khớp từng tranh. `pinyin-ten.json`: pinyin tên truyện. Bảng SUA trong sach.py: lỗi ghép pinyin của dữ liệu web, mới sửa trên bản in.
