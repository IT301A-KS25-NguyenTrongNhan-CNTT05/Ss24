"""Chương trình giao diện dòng lệnh (CLI) Ahamove Batch Import."""

from nhap_lo import (
    make_stock,
    normalize,
    parse_batch,
    first_duplicate,
    import_batch,
    position_of,
)


def print_menu():
    """In menu chính của chương trình."""
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    stock = make_stock()
    known = set(stock)
    positions = {code: idx for idx, code in enumerate(stock, 1)}

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for idx, code in enumerate(stock, 1):
                print(f"{idx}. {code}")
            print(f"Có {len(stock)} mã")

        elif choice == "2":
            raw_text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(raw_text)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue

            dup = first_duplicate(codes)
            if dup is None:
                print(f"Lô {len(codes)} mã: không có mã lặp")
            else:
                i, j = dup
                print(f"Lô {len(codes)} mã: mã thứ {j} lặp lại mã thứ {i} ({codes[j - 1]})")

        elif choice == "3":
            raw_text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(raw_text)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue

            old_len = len(stock)
            added, skipped = import_batch(stock, known, codes)
            # Cập nhật positions cho các mã vừa được thêm vào cuối stock
            for idx in range(old_len, len(stock)):
                positions[stock[idx]] = idx + 1

            print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")
            if skipped:
                print(f"Mã bị bỏ: {', '.join(skipped)}")

        elif choice == "4":
            raw_code = input("Mã đơn cần tra: ")
            try:
                code = normalize(raw_code)
                pos = position_of(positions, raw_code)
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue

            if pos is None:
                print(f"Chưa có mã {code}")
            else:
                print(f"Mã {code} ở vị trí {pos}")

        elif choice == "5":
            print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()