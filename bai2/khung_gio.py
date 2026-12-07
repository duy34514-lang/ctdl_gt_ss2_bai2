"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""
# ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", ...]


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ."""
    if not isinstance(text, str):
        return None

    clean = text.strip()
    if len(clean) != 5 or clean[2] != ":":
        return None

    gio_str = clean[:2]
    phut_str = clean[3:]
    if not (gio_str.isdecimal() and phut_str.isdecimal()):
        return None

    gio = int(gio_str)
    phut = int(phut_str)
    if 0 <= gio < 24 and 0 <= phut < 60:
        return gio
    return None
    raise NotImplementedError


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    counts = [0] * 24
    invalid = 0

    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid
    raise NotImplementedError


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid = count_by_hour(times)

    best_hour = 0
    max_orders = 0
    for h in range(24):
        if counts[h] > max_orders:
            max_orders = counts[h]
            best_hour = h

    if max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return (
        f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 "
        f"({max_orders} đơn). Bỏ qua {invalid} dòng lỗi."
    )
    raise NotImplementedError


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10",
             "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "),
          "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
