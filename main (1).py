"""Chương trình menu dòng lệnh quầy đổi tiền Tết Vietcombank. Chạy: python main.py"""
from doi_tien import money, parse_amount, count_ways_v1, count_ways_v2, fewest_notes, benchmark

AMOUNTS = (500000, 1000000, 1500000)


def show_menu():
    print()
    print("===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====")
    print("1. Phương án ít tờ nhất")
    print("2. Số cách đổi")
    print("3. Lịch sử đổi trong phiên")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def _format_notes(notes):
    return ", ".join(f"{count} tờ {money(denom)}" for denom, count in notes)


def main():
    history = []
    invalid_count = 0

    while True:
        show_menu()
        choice = input("Nhập lựa chọn (1-5): ").strip()

        if choice == "1":
            try:
                amount = parse_amount(input("Nhập số tiền: "))
                notes = fewest_notes(amount)
                print(f"Đổi: {_format_notes(notes)}")
                history.append(amount)
                print(f"Đã đổi: {money(amount)}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "2":
            try:
                sub = input("Chọn giải pháp (1/2): ").strip()
                amount = parse_amount(input("Nhập số tiền: "))
                if sub == "2":
                    ways = count_ways_v2(amount)
                else:
                    ways = count_ways_v1(amount)
                print(f"Có {ways} cách đổi {money(amount)}.")
            except ValueError as err:
                print(f"Lỗi: {err}")


        elif choice == "3":
            if not history:
                print("Chưa có lượt đổi nào.")
            else:
                print("Lịch sử đổi trong phiên:", ", ".join(money(a) for a in history))

        elif choice == "4":
            for amount, ms1, ms2 in benchmark(AMOUNTS):
                print(f"{money(amount)}: Giải pháp 1 = {ms1:.3f} ms | Giải pháp 2 = {ms2:.3f} ms")

        elif choice == "5":
            print("Chúc mừng năm mới! Hẹn gặp lại.")
            break

        else:
            invalid_count += 1
            if invalid_count == 1:
                print("Lựa chọn không hợp lệ.")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
