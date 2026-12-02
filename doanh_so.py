"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Nhân viên có mã code (không phân biệt hoa thường, bỏ khoảng trắng) hoặc None."""
    ma = code.strip().upper()
    for s in staff:
        if s[0] == ma:
            return s
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó. Lỗi (bảng giữ nguyên):
    "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    ma = code.strip().upper()
    s = find_staff(staff, ma)
    if s is None:
        raise ValueError(f"Không có nhân viên {ma}")
    tien = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    s[2] += tien
    return s


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa; không có báo ValueError("Không có nhân viên <MÃ>")."""
    ma = code.strip().upper()
    for i in range(len(staff)):
        if staff[i][0] == ma:
            return staff.pop(i)
    raise ValueError(f"Không có nhân viên {ma}")


def _key_sales(s):
    return -s[2]


def ranking(staff):
    """List mới xếp doanh số giảm dần; bằng nhau giữ thứ tự trong bảng; không làm đổi thứ tự của staff."""
    # sorted() tạo list mới nên không đổi bảng gốc, sắp xếp O(n log n) và giữ thứ tự khi bằng nhau
    return sorted(staff, key=_key_sales)


def best_and_worst(staff):
    """(nhân viên doanh số cao nhất, thấp nhất) tìm trong MỘT lượt duyệt, không sắp xếp; bằng nhau lấy người đứng trước.
    Bảng rỗng trả (None, None)."""
    if len(staff) == 0:
        return None, None
    best = staff[0]
    worst = staff[0]
    for i in range(1, len(staff)):  # duyệt 1 lượt O(n), bộ nhớ phụ O(1)
        if staff[i][2] > best[2]:
            best = staff[i]
        if staff[i][2] < worst[2]:
            worst = staff[i]
    return best, worst


def count_kpi(staff, threshold_text):
    """Số nhân viên có doanh số >= ngưỡng; ngưỡng sai báo ValueError("Ngưỡng KPI phải là số nguyên dương")."""
    kpi = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    dem = 0
    for s in staff:
        if s[2] >= kpi:
            dem += 1
    return dem


def average_sales(staff):
    """Doanh số trung bình (số thực) hoặc None khi bảng rỗng."""
    if len(staff) == 0:
        return None
    tong = 0
    for s in staff:
        tong += s[2]
    return tong / len(staff)
