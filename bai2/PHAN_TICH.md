# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm                        | Đầu vào (kiểu dữ liệu)               | Trả về khi hợp lệ                                         | Trả về trong các bẫy                               |
| -------------------------- | ------------------------------------ | --------------------------------------------------------- | -------------------------------------------------- |
| `parse_hour(text)`         | dang chuỗi " 12:30"                  | "12:30"                                                   | None                                               |
| `count_by_hour(times)`     | ["13:10", "08:00", "13:55", "08:30"] | [0,0,0..2,..2,0,0...]24 vị trí index                      | trả về 0 số lượng giờ và 0 lỗi giờ                 |
| `peak_hour_message(times)` | list[str]                            | "Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 3 dòng lỗi." | "08:00 - 08:59",00:00 - 00:59, Không có đơn hợp lệ |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

vì 1 ngày chỉ có 24 giờ
| Giờ | Số đơn |
| --- | ------ |
| | |

## 3. Các bước kiểm tra trong parse_hour

kiểm tra đảm bảo chuỗi-làm sạch chuỗi, đếm ký tự, xét trong khoảng giờ-phút

## 4. Mã giả của peak_hour_message

## 5. Độ phức tạp

| Hàm                 | Thời gian | Bộ nhớ phụ |
| ------------------- | --------- | ---------- |
| `parse_hour`        | 1         | 1          |
| `count_by_hour`     | n         | 1          |
| `peak_hour_message` | n         | 1          |

So với cách lưu tất cả các giờ rồi sắp xếp:

## 6. Thêm khung giờ vắng nhất
