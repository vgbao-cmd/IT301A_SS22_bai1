"""Tra cứu mã sản phẩm trong kho trang sức PNJ: danh sách luôn xếp theo mã, tra và thêm bằng tìm kiếm nhị phân tự viết."""


def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code):
    """Mã dạng PNJ và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    code = code.strip().upper()
    digits = code[3:]
    if not code.startswith("PNJ") or len(digits) != 4 or not digits.isascii() or not digits.isdecimal():
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")
    return code


def find_item(items, code):
    """Tìm kiếm nhị phân theo mã trên items đã xếp; trả (vị trí hoặc None, số lần xét items[mid]).

    Tự viết trên đoạn đóng [lo, hi]; không dùng bisect, in, index(); không sửa items.
    """
    code = check_code(code)
    lo, hi = 0, len(items) - 1
    steps = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        mid_code = items[mid][0]
        # Mỗi lần xét một phần tử giữa chỉ tính một lượt.
        steps += 1
        if code == mid_code:
            return mid, steps
        if code < mid_code:
            hi = mid - 1
        else:
            lo = mid + 1
    return None, steps


def insert_position(items, code):
    """Vị trí đầu tiên i có items[i][0] >= code (len(items) nếu code lớn hơn mọi mã). Tự viết, không dùng bisect."""
    code = check_code(code)
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid][0] < code:
            lo = mid + 1
        else:
            # Kể cả khi bằng mã ở giữa, tiếp tục tìm vị trí sớm hơn.
            hi = mid - 1
    return lo


def add_item(items, code, name):
    """Thêm sản phẩm vào đúng chỗ để items vẫn xếp theo mã; trả (mã chuẩn hóa, vị trí đã chèn)."""
    code = check_code(code)
    position = insert_position(items, code)
    if position < len(items) and items[position][0] == code:
        raise ValueError(f"Mã sản phẩm đã có: {code}")

    name = name.strip()
    if not 1 <= len(name) <= 30:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")
    items.insert(position, (code, name))
    return code, position
