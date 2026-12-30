"""Các hàm nghiệp vụ tính toán khung giờ đông/vắng chuyến bằng cửa sổ trượt."""


def make_trips():
    """Trả về dữ liệu mẫu số chuyến theo từng giờ (0h đến 23h)."""
    return [
        40, 25, 15, 10, 20, 60, 180, 420,
        510, 300, 220, 260, 340, 280, 210, 230,
        310, 480, 510, 420, 300, 210, 130, 70,
    ]


def check_window(trips, k):
    """Kiểm tra k có phải số nguyên hợp lệ trong đoạn [1, len(trips)] không."""
    return isinstance(k, int) and not isinstance(k, bool) and 1 <= k <= len(trips)


def window_sums(trips, k):
    """Tính tổng số chuyến của mọi khung k giờ liên tiếp bằng cửa sổ trượt."""
    if not check_window(trips, k):
        return []

    # Tổng của khung đầu tiên từ giờ 0 đến giờ k - 1
    current_sum = sum(trips[:k])
    sums = [current_sum]

    # Trượt cửa sổ sang phải: cộng giờ mới vào, trừ giờ cũ ra
    for i in range(k, len(trips)):
        current_sum += trips[i] - trips[i - k]
        sums.append(current_sum)

    return sums


def busiest(trips, k):
    """Trả về (giờ_bắt_đầu, tổng_chuyến) của khung k giờ đông nhất (ưu tiên sớm nhất)."""
    sums = window_sums(trips, k)
    if not sums:
        return None

    best_start = 0
    best_sum = sums[0]
    for s in range(1, len(sums)):
        # Dùng '>' để giữ lại khung sớm nhất nếu hai khung có tổng bằng nhau
        if sums[s] > best_sum:
            best_sum = sums[s]
            best_start = s

    return (best_start, best_sum)


def quietest(trips, k):
    """Trả về (giờ_bắt_đầu, tổng_chuyến) của khung k giờ vắng nhất (ưu tiên sớm nhất)."""
    sums = window_sums(trips, k)
    if not sums:
        return None

    best_start = 0
    best_sum = sums[0]
    for s in range(1, len(sums)):
        # Dùng '<' để giữ lại khung sớm nhất nếu hai khung có tổng bằng nhau
        if sums[s] < best_sum:
            best_sum = sums[s]
            best_start = s

    return (best_start, best_sum)


def moving_average(trips, k):
    """Trả về danh sách trung bình trượt k giờ, làm tròn 1 chữ số thập phân."""
    sums = window_sums(trips, k)
    return [round(total / k, 1) for total in sums]