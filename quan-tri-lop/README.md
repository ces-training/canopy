# Trang quản trị lớp Canopy 60 buổi (cho cô giáo)

Link: https://ces-training.github.io/canopy/quan-tri-lop/  (không đưa link này cho phụ huynh; trang đã đặt `noindex`)
Xem thử không cần máy chủ: thêm `?demo=1` (PIN 2468, dữ liệu giả lưu trên máy này).

Dựng từ trang quản trị của Seedling (kho `hoc.mot.lan.duoc.hai.ngon.ngu`, thư mục `quan-tri-lop/`), chỉnh cho Canopy: một lớp, 60 buổi, 120 ngày web.
**PIN lớp (tuỳ chọn, từ máy chủ bản 8):** ở tab `CaiDat` của Google Sheet "Canopy 60 buổi – Quản lý học sinh và tiến độ", ô `pin` của dòng `sd`:
- **để trống** = không cần PIN: trang quản trị và Bảng của cô vào thẳng (chị Duyên chọn cách này 16/12 vì hay quên PIN). Khi đó **bất kỳ ai biết link web đều xem được** tên, tiến độ, ghi chú, PIN từng con và thưởng sao, duyệt quà;
- **có số** = như cũ: nhập PIN để vào (PIN chỉ nhớ trong tab trình duyệt, không nằm trên đường link, không có trong kho). Lớp chưa có dòng trong `CaiDat` luôn bị từ chối.
Muốn khoá lại: gõ một PIN vào ô `pin`, không cần sửa mã.

## Sáu mục
| Mục | Làm gì |
|---|---|
| Tổng quan | Sĩ số, số buổi đã dạy (/60), chuyên cần, ai học web trong 3 ngày qua, phiếu quà chờ duyệt; buổi tiếp theo kèm 2 link xem trước ngày web; "cần chú ý"; tiến độ web từng bạn (/120 ngày); bản đồ các buổi học |
| Học sinh | Hồ sơ từng bạn: ngày web, chuyên cần, tham gia, nói EN/ZH, nhật ký từng buổi, ghi chú (có nút chia sẻ với con và ba mẹ), đổi tên, đánh dấu nghỉ học, chép link `?con=MÃ` |
| Điểm danh & buổi học | Chọn buổi 1–60, ngày dạy, đã dạy chưa, ghi chú buổi; mỗi bạn: có mặt / muộn / phép / vắng, tham gia, nói EN, nói ZH, bài tập (mức 1–3), ghi chú nhanh; ngày khai giảng |
| Tài khoản con | Tạo hàng loạt tài khoản từ danh sách tên, cấp/đổi PIN 4 số, duyệt/gỡ máy (tối đa 2 máy một con), in thẻ có mã QR |
| Sao & quà | Thưởng sao (một bạn hoặc cả lớp), huỷ lượt thưởng, duyệt phiếu đổi quà, thêm bạn |
| Tài nguyên | Link web học, bản xem trước cho giáo viên, bản đồ, Bảng của cô, 60 nút buổi và 120 nút ngày web; link riêng cô tự thêm (Drive, Zalo…) lưu ở tab `TaiNguyen` của Sheet |

## Buổi và ngày web
Mỗi tuần 2 buổi lớp; **buổi n đi với 2 ngày web 2n-1 và 2n** (buổi 1 = ngày 1–2, buổi 60 = ngày 119–120), đủ 30 tuần. Vạch "tiến độ theo lịch" trên Tổng quan tính từ ngày khai giảng: tuần w ứng với 4w ngày web.
`khung.js` (tên và nội dung từng buổi) **sinh từ `canopy-data.js`**: chạy ở gốc kho `node cong-cu/build_khung_quantri.js`, rồi đổi `?v=` trong `index.html`. Đừng sửa tay.

## Máy chủ
Máy chủ **riêng của Canopy** (`apps-script/Code.gs`, link /exec ở `cong-cu/may_chu.txt`; `cong-cu/dong_goi.py` gắn link vào `app.js` cùng với web học). Cần bản 5 trở lên; PIN trống cần bản 8 (kiểm: mở `…/exec?action=ping` ra `"v":8`).
Trên máy chủ, lớp Canopy mang **mã lớp `sd`** (cùng mã mà web học gửi, xem `LOP` trong `seedling-may-chu.js`); đây chỉ là tên mã, không liên quan lớp Seedling. Dòng `ls` trong tab `CaiDat` không dùng. Cô có thể đổi cột `ten_lop` của dòng `sd` thành "Canopy 60 buổi".
Trang gọi máy chủ bằng POST nên PIN không nằm trên đường link. Chỉ ghi tên gọi ở lớp, không ghi họ tên đầy đủ hay thông tin liên hệ của con.

## Thử
`node cong-cu/kiem-tra-quan-tri/test_quan_tri.js` (cần playwright). Bộ thử dùng nguyên `Code.gs` chạy trong Node với Google Sheet giả, Chromium cỡ máy tính và điện thoại: đăng nhập, tạo tài khoản, in thẻ QR, ghi chú, điểm danh, thưởng sao, thêm tài nguyên, `?demo=1`.
