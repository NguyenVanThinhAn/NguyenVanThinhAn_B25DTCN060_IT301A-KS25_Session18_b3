"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    # Ý tưởng: kiểm tra đúng độ dài 5, dấu ':' ở vị trí 2, hai phần giờ/phút là chữ số và nằm trong 08:00..23:59.
    # Độ phức tạp: thời gian O(1), bộ nhớ phụ O(1).
    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour_text, minute_text = cleaned[:2], cleaned[3:]
    if not (hour_text.isdigit() and minute_text.isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(hour_text)
    minute = int(minute_text)
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return cleaned


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    # Ý tưởng: chuẩn hóa mã in hoa và duyệt tuyến tính tìm suất trùng mã.
    # Độ phức tạp: thời gian O(n), bộ nhớ phụ O(1).
    target = code.strip().upper()
    for show in shows:
        if show[0].upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    # Ý tưởng: chuẩn hóa và kiểm tra lần lượt mã suất (không trống/trùng), tên phim, giờ chiếu và số ghế (0..200).
    # Độ phức tạp: thời gian O(n), bộ nhớ phụ O(1).
    show_code = code.strip().upper()
    if not show_code:
        raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")
    for show in shows:
        if show[0].upper() == show_code:
            raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")

    film_name = film.strip()
    if not film_name:
        raise ValueError("Tên phim không được để trống")

    show_time = check_time(time_text)

    seats_clean = seats_text.strip()
    if not seats_clean.isdigit():
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    seats = int(seats_clean)
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([show_code, film_name, show_time, seats])
    return show_code


def comes_before(a, b, mode):
    """Trả True nếu suất a đứng trước suất b theo mode ("gio" hoặc "ghe")."""
    # Ý tưởng: so sánh theo khóa (giờ, mã) khi mode == "gio" và (-ghế, mã) khi mode == "ghe".
    # Độ phức tạp: thời gian O(1), bộ nhớ phụ O(1).
    if mode == "gio":
        return (a[2], a[0]) < (b[2], b[0])
    return (-a[3], a[0]) < (-b[3], b[0])


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    # Ý tưởng: sao chép list để không sửa lịch gốc, chạy Bubble sort có cờ swapped dừng sớm khi một lượt không đổi chỗ.
    # Độ phức tạp: thời gian tốt nhất O(n), xấu nhất O(n^2); bộ nhớ phụ O(n) cho bản chép.
    if not shows:
        return ([], 0)

    result = [show[:] for show in shows]
    n = len(result)
    passes = 0
    for i in range(n):
        passes += 1
        swapped = False
        for j in range(n - 1 - i):
            if comes_before(result[j + 1], result[j], mode):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return (result, passes)


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    # Ý tưởng: kiểm tra số vé hợp lệ (1..10) và tìm suất tồn tại, đủ ghế rồi mới trừ số ghế trống.
    # Độ phức tạp: thời gian O(n), bộ nhớ phụ O(1).
    qty_clean = qty_text.strip()
    if not qty_clean.isdigit():
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_clean)
    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    show = find_show(shows, code)
    if show[3] < qty:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]
