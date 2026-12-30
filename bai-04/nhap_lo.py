"""Các hàm nghiệp vụ kiểm tra, nhập lô và tra cứu mã đơn Ahamove bằng bảng băm."""


def make_stock():
    """Trả về danh sách 5 mã đơn mẫu đã có trong hệ thống."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(raw):
    """Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa và kiểm tra định dạng AH + 6 chữ số."""
    code = raw.strip().upper()
    if len(code) != 8 or not code.startswith("AH") or not code[2:].isdigit():
        raise ValueError(f"Mã đơn không hợp lệ: {raw.strip()}")
    return code


def parse_batch(raw_text):
    """Tách chuỗi các mã cách nhau bởi dấu phẩy và chuẩn hóa từng mã."""
    parts = [p.strip() for p in raw_text.split(",") if p.strip()]
    if not parts:
        raise ValueError("Lô không có mã nào")
    return [normalize(p) for p in parts]


def first_duplicate(codes):
    """Tìm lần lặp đầu tiên (i, j) tính từ 1 sao cho codes[i-1] == codes[j-1], không có trả None."""
    seen = {}
    for index, code in enumerate(codes, 1):
        # Tra trong dict O(1) trước khi ghi nhận mã mới
        if code in seen:
            return (seen[code], index)
        seen[code] = index
    return None


def import_batch(stock, known, codes):
    """Nhập các mã chưa có trong known vào stock và known; trả về (số_mã_đã_nhập, list_mã_bị_bỏ)."""
    added = 0
    skipped = []
    for code in codes:
        if code in known:
            skipped.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1
    return (added, skipped)


def position_of(positions, raw_code):
    """Chuẩn hóa raw_code và trả về vị trí (từ 1) bằng từ điển positions, không có trả None."""
    code = normalize(raw_code)
    return positions.get(code)