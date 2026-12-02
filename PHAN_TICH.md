# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | chọn cách xem (str) | bảng theo thứ tự gốc hoặc xếp hạng giảm dần | bảng rỗng in Chưa có nhân viên nào. |
| 2 (2 thao tác) | chọn thao tác (str), mã NV (str), doanh số thêm (str) | đã cập nhật hoặc đã xóa kèm số NV còn lại | mã không có báo Lỗi: Không có nhân viên MÃ, doanh số sai báo Lỗi: Doanh số phải là số nguyên dương |
| 3 | không nhập | hai dòng Cao nhất và Thấp nhất | bằng nhau lấy người đứng trước, bảng rỗng in Chưa có nhân viên nào. |
| 4 (2 thống kê) | chọn thống kê (str), ngưỡng KPI (str) | số NV đạt KPI hoặc doanh số trung bình (dấu phẩy) | KPI sai báo Lỗi: Ngưỡng KPI phải là số nguyên dương, bảng rỗng in Chưa có nhân viên nào. |
| Menu chính, menu phụ | số lựa chọn (str) | chạy chức năng tương ứng, chọn 5 thì thoát | menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. / menu phụ sai: Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

1. Tạo bảng mẫu 5 nhân viên bằng make_staff().
2. Chạy vòng lặp menu: in menu chính, nhập lựa chọn 1 đến 5.
3. Với chức năng 1, 3, 4 nếu bảng rỗng thì in Chưa có nhân viên nào. rồi quay lại menu.
4. Các thao tác nhập sai bắt ValueError để in Lỗi, chọn 5 thì in câu tạm biệt và dừng.

## 3. Xếp hạng: sort() hay sorted()

- sort() sắp xếp trực tiếp lên bảng gốc nên làm mất thứ tự chấm công, bộ nhớ phụ O(n) (Timsort).
- sorted() trả về list mới đã sắp xếp, giữ nguyên bảng gốc, bộ nhớ phụ O(n).

Chọn sorted() vì đề yêu cầu xem xếp hạng không được làm đổi thứ tự bảng gốc.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) |

Duyệt 1 lượt chỉ dùng 2 biến best, worst nên nhanh hơn và đỡ tốn bộ nhớ hơn hẳn khi có hàng trăm nghìn nhân viên.
