# Lịch khám trong ngày - Bệnh viện Tâm Anh

Chương trình dòng lệnh quản lý lịch khám. Lịch là một list luôn xếp theo (mã bác sĩ, giờ khám), nhờ đó tra mọi lượt khám của một bác sĩ bằng tìm kiếm nhị phân.

## Các tệp

| Tệp | Nội dung |
|---|---|
| `lich_kham.py` | Dữ liệu mẫu và các hàm nghiệp vụ |
| `main.py` | Menu dòng lệnh |
| `kiem_tra.py` | Tự kiểm tra bài làm |

## Cách chạy

Để ba tệp trong cùng một thư mục, mở cửa sổ lệnh tại đó:

```
python main.py
python kiem_tra.py
```

Chỉ dùng thư viện chuẩn của Python 3, không cần cài thêm gì.

## Menu

1. Xem lịch khám
2. Tra lượt khám của bác sĩ
3. Thêm lượt khám
4. Thoát

Ví dụ tra bác sĩ `BS104`:

```
2. BS104 | 08:30 | BN2002
3. BS104 | 10:00 | BN2006
4. BS104 | 14:00 | BN2009
BS104: 3 lượt khám, từ vị trí 2 đến 4
```

## Quy tắc dữ liệu

| Dữ liệu | Dạng đúng | Ví dụ |
|---|---|---|
| Mã bác sĩ | BS và 3 chữ số, không phân biệt hoa thường | `BS104` |
| Mã bệnh nhân | BN và 4 chữ số, không phân biệt hoa thường | `BN2010` |
| Giờ khám | HH:MM, từ 07:00 đến 17:00 | `09:15` |

Một bác sĩ không được có hai lượt khám cùng giờ. Dữ liệu sai thì chương trình in `Lỗi: <thông báo>`, không thay đổi lịch và quay lại menu.

## Các hàm chính

Với n là số lượt khám trong lịch, k là số lượt khám của bác sĩ cần tra:

| Hàm | Việc làm | Độ phức tạp |
|---|---|---|
| `first_position` | Vị trí đầu tiên có mã bác sĩ >= mã cần tìm | O(log n) |
| `after_last` | Vị trí đầu tiên có mã bác sĩ > mã cần tìm | O(log n) |
| `visits_of` | Vị trí đầu và list các lượt khám của bác sĩ | O(log n + k) |
| `add_visit` | Chèn lượt khám đúng chỗ, trả về vị trí đã chèn | O(log n) để tìm chỗ, O(n) để chèn |

## Ý tưởng tìm kiếm nhị phân

Mỗi bước so sánh phần tử ở giữa đoạn `[lo, hi)` rồi bỏ đi một nửa, đến khi `lo == hi`.

- `first_position` đi sang phải khi mã ở giữa `<` mã cần tìm, nên dừng ở lượt đầu tiên của bác sĩ.
- `after_last` đi sang phải khi mã ở giữa `<=` mã cần tìm, nên dừng ngay sau lượt cuối.

Các lượt khám của bác sĩ là `visits[first_position:after_last]`. Hai vị trí bằng nhau nghĩa là bác sĩ chưa có lượt khám, và đó cũng là chỗ để chèn.

Khi thêm lượt khám, `add_visit` tìm nhị phân thêm một lần theo giờ, chỉ trong đoạn của bác sĩ đó.

## Kết quả kiểm tra

`kiem_tra.py` đạt 4/4 mục:

- Vị trí đầu và vị trí sau cuối, gồm cả bác sĩ chưa có lịch và lịch rỗng
- Thêm lượt khám đúng chỗ, trùng giờ, thông báo lỗi
- 20.000 lần tra trên 200.000 lượt khám trong 2 giây
- Chạy `main.py` theo kịch bản phím
