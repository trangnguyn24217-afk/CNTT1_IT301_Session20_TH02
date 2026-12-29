"""Menu dòng lệnh quản lý lịch khám: nhập, xuất và báo lỗi.

Phần tìm kiếm và kiểm tra dữ liệu nằm trong lich_kham.py.
"""

from lich_kham import make_visits, check_doctor, visits_of, add_visit


def show_menu():
    """In các chức năng của chương trình."""
    print()
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_rows(rows, start):
    """In từng lượt khám kèm vị trí của nó trong lịch; start là vị trí của dòng đầu tiên."""
    for k, (doctor, time, patient) in enumerate(rows, start):
        print("%d. %s | %s | %s" % (k, doctor, time, patient))


def main():
    """Lặp lại menu cho đến khi người dùng chọn Thoát."""
    visits = make_visits()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                show_rows(visits, 0)
            elif choice == "2":
                doctor = check_doctor(input("Mã bác sĩ: "))
                start, rows = visits_of(visits, doctor)
                if rows:
                    show_rows(rows, start)
                    print(f"{doctor}: {len(rows)} lượt khám, từ vị trí {start} đến {start + len(rows) - 1}")
                else:
                    print(f"{doctor}: chưa có lượt khám (vị trí chèn {start})")
            elif choice == "3":
                doctor = input("Mã bác sĩ: ")
                time_text = input("Giờ khám (HH:MM): ")
                patient = input("Mã bệnh nhân: ")
                pos = add_visit(visits, doctor, time_text, patient)
                print(f"Đã thêm {visits[pos][0]} lúc {visits[pos][1]} ở vị trí {pos}")
            elif choice == "4":
                print(f"Lịch có {len(visits)} lượt khám. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()