# Phân tích và thiết kế — Be Peak Hours CLI

## 1. Input / Output từng chức năng & luồng chương trình

- **Chức năng 1 — Xem số chuyến từng giờ:**
  - *Input:* Danh sách `trips` (24 phần tử).
  - *Output:* In từng dòng `<giờ>h: <số> chuyến`, cuối cùng in `Có 24 giờ`.
- **Chức năng 2 — Khung giờ đông nhất:**
  - *Input:* `trips`, số nguyên `k`.
  - *Output bình thường:* `Đông nhất: <s>h-<s+k-1>h, <tổng> chuyến`.
  - *Edge cases:* `k` không hợp lệ (`0`, `25`, `-3`, chuỗi chữ) -> hàm trả `None`, CLI in `Lỗi: Số giờ phải là số nguyên từ 1 đến 24`. Hai khung bằng nhau -> chọn khung sớm hơn.
- **Chức năng 3 — Khung giờ vắng nhất:**
  - *Input:* `trips`, số nguyên `k`.
  - *Output bình thường:* `Vắng nhất: <s>h-<s+k-1>h, <tổng> chuyến`.
  - *Edge cases:* Tương tự chức năng 2.
- **Chức năng 4 — Trung bình trượt:**
  - *Input:* `trips`, số nguyên `k`.
  - *Output bình thường:* `Trung bình trượt <k> giờ (<m> khung): <giá trị làm tròn 1 chữ số thập phân cách nhau 1 dấu cách>`.
  - *Edge cases:* `k` không hợp lệ -> hàm trả `[]`, CLI in thông báo lỗi.
- **Chức năng 5 — Thoát:** In `Tạm biệt!` và kết thúc vòng lặp.
- **Lựa chọn menu sai:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu.

### Luồng chương trình (mã giả)
```text
Khởi tạo trips = make_trips()
Lặp vô hạn:
    In menu chính
    Đọc choice
    Nếu choice == "1": in từng giờ và tổng số giờ
    Ngược lại nếu choice in ("2", "3", "4"):
        Đọc và kiểm tra k
        Nếu hợp lệ: gọi hàm nghiệp vụ tương ứng và in kết quả
    Ngược lại nếu choice == "5":
        In "Tạm biệt!" và thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."