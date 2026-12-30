# Phân tích và thiết kế — Ahamove Batch Import CLI

## 1. Input / Output từng chức năng & luồng chương trình

- **Chức năng 1 — Xem các mã đã nhập:**
  - *Input:* Danh sách `stock`.
  - *Output:* Từng dòng `<stt>. <mã>` (tính từ 1), cuối cùng in `Có <n> mã`.
- **Chức năng 2 — Kiểm tra lô:**
  - *Input:* Chuỗi các mã cách nhau bởi dấu phẩy (không thay đổi `stock`).
  - *Output bình thường:* `Lô <n> mã: không có mã lặp` hoặc `Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)`.
  - *Edge cases:*
    - Viết thường/thừa khoảng trắng (`ah000201`): chuẩn hóa thành `AH000201` trước khi so.
    - Lô rỗng (`,`, ` `): in `Lỗi: Lô không có mã nào`.
    - Có mã sai định dạng (`AH12`, `BX000201`): in `Lỗi: Mã đơn không hợp lệ: <mã sai>`.
    - Có nhiều mã lặp: trả về cặp lặp gặp đầu tiên (chỉ số `j` nhỏ nhất).
- **Chức năng 3 — Nhập lô:**
  - *Input:* Chuỗi các mã cách nhau bởi dấu phẩy.
  - *Output bình thường:* `Đã nhập <a> mã, bỏ <b> mã trùng`. Nếu `b > 0` in thêm `Mã bị bỏ: <các mã, cách nhau bởi ", ">`.
  - *Edge cases:*
    - Trùng trong lô hoặc trùng với hệ thống: mã chỉ được nhập 1 lần, các bản lặp đưa vào `skipped` theo đúng thứ tự gặp.
    - Lô rỗng hoặc có 1 mã sai: báo lỗi và **không nhập bất kỳ mã nào** của lô (nhờ `parse_batch` chạy xong trước khi gọi `import_batch`).
- **Chức năng 4 — Tra một mã:**
  - *Input:* Chuỗi mã đơn.
  - *Output bình thường:* `Mã <mã> ở vị trí <i>` hoặc `Chưa có mã <mã>`.
  - *Edge cases:* Mã sai định dạng -> in `Lỗi: Mã đơn không hợp lệ: <mã>`. Tra cứu bằng dict `positions` ($O(1)$), không duyệt list.
- **Chức năng 5 — Thoát:** In `Hệ thống có <n> mã. Tạm biệt!` và kết thúc chương trình.
- **Lựa chọn menu sai:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu.

### Luồng chương trình (mã giả)
```text
Khởi tạo stock = make_stock(), known = set(stock), positions = {mã: vị_trí}
Lặp vô hạn:
    In menu chính
    Đọc choice
    Nếu choice == "1": in từng mã trong stock và tổng số mã
    Ngược lại nếu choice == "2":
        Thử parse_batch; nếu lỗi thì in "Lỗi: ..." và tiếp tục vòng lặp
        Gọi first_duplicate và in kết quả
    Ngược lại nếu choice == "3":
        Thử parse_batch; nếu lỗi thì in "Lỗi: ..." và tiếp tục vòng lặp
        Gọi import_batch, cập nhật positions cho các mã mới, in kết quả
    Ngược lại nếu choice == "4":
        Thử normalize và position_of; nếu lỗi thì in "Lỗi: ..." và tiếp tục vòng lặp
        In vị trí hoặc báo chưa có mã
    Ngược lại nếu choice == "5":
        In "Hệ thống có <n> mã. Tạm biệt!" và thoát
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."