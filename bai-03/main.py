"""Chương trình giao diện dòng lệnh (CLI) Be Peak Hours."""

from chuyen_theo_gio import (
    make_trips,
    check_window,
    busiest,
    quietest,
    moving_average,
)


def print_menu():
    """In menu chính của chương trình."""
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def read_window_size(trips):
    """Đọc và kiểm tra số giờ k của khung từ người dùng."""
    n = len(trips)
    raw = input("Số giờ của khung: ").strip()
    try:
        k = int(raw)
    except ValueError:
        print(f"Lỗi: Số giờ phải là số nguyên từ 1 đến {n}")
        return None

    if not check_window(trips, k):
        print(f"Lỗi: Số giờ phải là số nguyên từ 1 đến {n}")
        return None

    return k


def main():
    trips = make_trips()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for hour, count in enumerate(trips):
                print(f"{hour}h: {count} chuyến")
            print(f"Có {len(trips)} giờ")

        elif choice == "2":
            k = read_window_size(trips)
            if k is not None:
                start, total = busiest(trips, k)
                end = start + k - 1
                print(f"Đông nhất: {start}h-{end}h, {total} chuyến")

        elif choice == "3":
            k = read_window_size(trips)
            if k is not None:
                start, total = quietest(trips, k)
                end = start + k - 1
                print(f"Vắng nhất: {start}h-{end}h, {total} chuyến")

        elif choice == "4":
            k = read_window_size(trips)
            if k is not None:
                avgs = moving_average(trips, k)
                formatted = " ".join(f"{val:.1f}" for val in avgs)
                print(f"Trung bình trượt {k} giờ ({len(avgs)} khung): {formatted}")

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()