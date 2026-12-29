# Phân tích thiết kế: Lịch khám trong ngày - Bệnh viện Tâm Anh

## 1. Bài toán

Lịch khám trong ngày của bệnh viện gồm nhiều lượt khám. Chương trình cần:

1. Xem toàn bộ lịch.
2. Tra mọi lượt khám của một bác sĩ, kèm vị trí trong lịch.
3. Thêm một lượt khám mà lịch vẫn giữ đúng thứ tự.

Một bác sĩ có thể có nhiều lượt khám, nên tìm thấy *một* lượt là chưa đủ. Phải xác định được **lượt đầu và lượt cuối** của bác sĩ đó.

### Dữ liệu vào và ra

| Chức năng | Dữ liệu vào | Kết quả |
|---|---|---|
| Xem lịch | Không có | Từng dòng `vị trí. mã bác sĩ \| giờ \| mã bệnh nhân` |
| Tra bác sĩ | Mã bác sĩ | Các lượt khám, số lượt, vị trí đầu và cuối; nếu chưa có thì in vị trí chèn |
| Thêm lượt khám | Mã bác sĩ, giờ khám, mã bệnh nhân | Vị trí đã chèn, hoặc `Lỗi: <thông báo>` |

### Ràng buộc

- Mã bác sĩ: `BS` và 3 chữ số. Mã bệnh nhân: `BN` và 4 chữ số. Không phân biệt hoa thường.
- Giờ khám: `HH:MM`, từ `07:00` đến `17:00`.
- Một bác sĩ không có hai lượt khám cùng giờ.
- Tự viết tìm kiếm nhị phân, không dùng module `bisect`.
- 20.000 lần tra trên 200.000 lượt khám phải xong trong 2 giây.

## 2. Cấu trúc dữ liệu

Mỗi lượt khám là một tuple `(mã bác sĩ, giờ khám, mã bệnh nhân)`. Lịch là một list các tuple, **luôn xếp tăng dần theo (mã bác sĩ, giờ khám)**.

- Các lượt khám của cùng một bác sĩ nằm liền nhau, nên chỉ cần hai vị trí đầu và cuối là lấy được tất cả.
- List cho phép đọc phần tử ở giữa trong O(1), điều kiện cần để tìm kiếm nhị phân đạt O(log n).
- Mã và giờ đều có độ dài cố định, có số 0 ở đầu. Vì vậy so sánh chuỗi cho đúng thứ tự: `"08:30" < "10:00"`.

## 3. Các giải pháp

**Giải pháp 1: Duyệt tuần tự.** Đi qua cả lịch, gặp lượt nào đúng mã bác sĩ thì lấy.

**Giải pháp 2: Tìm nhị phân một lượt bất kỳ rồi loang ra hai bên.** Tìm được một lượt của bác sĩ thì đi dần sang trái và sang phải đến khi gặp mã khác.

**Giải pháp 3: Hai lần tìm nhị phân theo biên.** Một lần tìm vị trí đầu tiên có mã `>=` mã cần tìm, một lần tìm vị trí đầu tiên có mã `>` mã cần tìm.

### So sánh

n là số lượt khám trong lịch, k là số lượt khám của bác sĩ cần tra.

| Tiêu chí | 1. Duyệt tuần tự | 2. Nhị phân rồi loang | 3. Nhị phân theo biên |
|---|---|---|---|
| Tìm vị trí đầu và cuối | O(n) | O(log n + k) | **O(log n)** |
| Lấy danh sách lượt khám | O(n) | O(log n + k) | O(log n + k) |
| Trường hợp xấu nhất khi tìm vị trí (mọi lượt cùng một bác sĩ) | O(n) | O(n) | **O(log n)** |
| Cần lịch có thứ tự | Không | Có | Có |
| Bác sĩ chưa có lịch | Phải xử lý riêng để biết chỗ chèn | Phải xử lý riêng để biết chỗ chèn | Có sẵn chỗ chèn |
| Độ khó cài đặt | Dễ | Trung bình, dễ sai khi loang ra ngoài list | Trung bình, dễ nhầm `<` và `<=` |

Thời gian đo thử trung bình cho một lần tra (Python 3.13, 200 lần tra, dữ liệu ngẫu nhiên):

| Số lượt khám | Duyệt tuần tự | Nhị phân theo biên (`visits_of`) |
|---:|---:|---:|
| 1.000 | 36 µs | 2,9 µs |
| 10.000 | 848 µs | 3,6 µs |
| 200.000 | 46.253 µs | 13,1 µs |

Số đo thay đổi theo máy, nhưng xu hướng thì rõ. Với 200.000 lượt khám, duyệt tuần tự mất khoảng 46 ms mỗi lần, vậy 20.000 lần tra cần khoảng 15 phút, vượt xa giới hạn 2 giây.

### Lựa chọn

Chọn **giải pháp 3**. Nó đáp ứng giới hạn thời gian, không chậm đi khi một bác sĩ có rất nhiều lượt khám, và cho luôn chỗ chèn khi bác sĩ chưa có lịch.

Đổi lại, lịch phải luôn có thứ tự, nên mỗi lần thêm tốn O(n) để dời các phần tử phía sau. Chấp nhận được, vì mỗi lần thêm chỉ chèn một phần tử, và cách này rẻ hơn xếp lại cả lịch.

## 4. Thiết kế thuật toán

### 4.1. Tìm hai biên

Đoạn đang xét là `[lo, hi)`: gồm `lo`, không gồm `hi`.

```
first_position(visits, doctor):
    lo = 0, hi = n
    trong khi lo < hi:
        mid = (lo + hi) // 2
        nếu mã tại mid < doctor:  lo = mid + 1
        ngược lại:                hi = mid
    trả về lo
```

`after_last` giống hệt, chỉ đổi `<` thành `<=`.

**Vì sao đúng.** Trong `first_position`, mọi phần tử trước `lo` luôn có mã `<` mã cần tìm, mọi phần tử từ `hi` trở đi luôn có mã `>=` mã cần tìm. Khi `lo == hi`, hai phần này gặp nhau, nên `lo` là vị trí đầu tiên có mã `>=` mã cần tìm.

**Vì sao luôn dừng.** Khi `lo < hi` thì `lo <= mid < hi`. Do đó `lo = mid + 1` làm `lo` tăng, còn `hi = mid` làm `hi` giảm. Đoạn xét ngắn lại sau mỗi bước.

### 4.2. Chạy tay với `BS104`

Lịch mẫu:

| Vị trí | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Mã bác sĩ | BS101 | BS101 | BS104 | BS104 | BS104 | BS108 | BS112 | BS112 |
| Giờ | 08:00 | 09:30 | 08:30 | 10:00 | 14:00 | 07:30 | 08:00 | 13:30 |

`first_position`:

| Bước | lo | hi | mid | Mã tại mid | Mã `<` BS104? | Đoạn mới |
|---|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | BS104 | Không | `[0, 4)` |
| 2 | 0 | 4 | 2 | BS104 | Không | `[0, 2)` |
| 3 | 0 | 2 | 1 | BS101 | Có | `[2, 2)`, dừng |

`after_last`:

| Bước | lo | hi | mid | Mã tại mid | Mã `<=` BS104? | Đoạn mới |
|---|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | BS104 | Có | `[5, 8)` |
| 2 | 5 | 8 | 6 | BS112 | Không | `[5, 6)` |
| 3 | 5 | 6 | 5 | BS108 | Không | `[5, 5)`, dừng |

Kết quả là 2 và 5, vậy `BS104` có 5 - 2 = 3 lượt khám, từ vị trí 2 đến 4.

### 4.3. Thêm lượt khám

1. Kiểm tra mã bác sĩ, giờ khám, mã bệnh nhân. Sai thì báo lỗi và dừng.
2. Tìm đoạn `[đầu, cuối)` của bác sĩ bằng hai hàm ở mục 4.1.
3. Tìm nhị phân theo giờ, chỉ trong đoạn đó, để có vị trí đầu tiên có giờ `>=` giờ cần thêm.
4. Nếu vị trí đó còn trong đoạn và trùng giờ thì báo lỗi.
5. Chèn vào vị trí tìm được rồi trả về vị trí đó.

Ví dụ thêm `BS104` lúc `09:15`: đoạn của bác sĩ là `[2, 5)`. Vị trí 3 (`10:00`) không nhỏ hơn `09:15` nên còn `[2, 3)`. Vị trí 2 (`08:30`) nhỏ hơn nên thu về vị trí 3. Chèn vào vị trí 3.

Mọi bước kiểm tra đều xong trước khi chèn, nên khi có lỗi thì lịch giữ nguyên.

### 4.4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ thêm |
|---|---|---|
| `first_position`, `after_last` | O(log n) | O(1) |
| `visits_of` | O(log n + k) | O(k) |
| `add_visit` | O(log n) để tìm chỗ, O(n) để chèn | O(1) |

## 5. Các trường hợp biên

| Trường hợp | Kết quả |
|---|---|
| Lịch rỗng | Hai biên đều bằng 0; lượt khám đầu tiên chèn vào vị trí 0 |
| Bác sĩ chưa có lịch, mã ở giữa (`BS105`) | Hai biên bằng nhau (5), in vị trí chèn 5 |
| Mã nhỏ hơn mọi mã (`BS100`) | Hai biên bằng 0 |
| Mã lớn hơn mọi mã (`BS120`) | Hai biên bằng độ dài lịch, chèn vào cuối |
| Mọi lượt khám cùng một bác sĩ | Biên là 0 và độ dài lịch |
| Trùng bác sĩ và trùng giờ | `Lỗi: Bác sĩ BS104 đã có lịch lúc 10:00` |
| Hai bác sĩ khác nhau cùng giờ | Hợp lệ |
| Mã viết thường, có khoảng trắng (`" bs104 "`) | Chuẩn hóa thành `BS104` |
| Giờ `07:00` và `17:00` | Hợp lệ, vì khoảng giờ gồm cả hai đầu |
| Giờ `18:00`, `07:60`, `9:15` | `Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00` |
| Giờ hoặc mã chứa chữ số không phải 0-9 (`09:1²`, `0９:15`) | Báo lỗi sai dạng như trên, nhờ `isascii()` |
| Lựa chọn menu ngoài 1-4 | Nhắc nhập lại, không thoát |

## 6. Tổ chức chương trình

| Tệp | Nhiệm vụ |
|---|---|
| `lich_kham.py` | Dữ liệu mẫu, kiểm tra dữ liệu, tìm kiếm, thêm lượt khám |
| `main.py` | Menu, nhập và in kết quả |
| `kiem_tra.py` | Kiểm tra tự động |

Các hàm trong `lich_kham.py` không gọi `input` hay `print`, nên `kiem_tra.py` gọi thẳng được. Dữ liệu sai được báo bằng `ValueError`; `main.py` bắt lỗi tại một chỗ, in thông báo rồi quay lại menu.

## 7. Kết quả kiểm tra và hạn chế

`python kiem_tra.py` đạt 4/4 mục, gồm cả mục 20.000 lần tra trên 200.000 lượt khám trong 2 giây.

Hạn chế:

- Lịch chỉ nằm trong bộ nhớ, thoát chương trình là mất các lượt đã thêm.
- Chưa có chức năng sửa hoặc xóa lượt khám.
- Chưa phát hiện một bệnh nhân bị xếp cho hai bác sĩ cùng giờ.