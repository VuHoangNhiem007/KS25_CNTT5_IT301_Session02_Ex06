"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")



def format_tx(tx):
    """Định dạng một giao dịch."""
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    """Menu xem sổ quỹ."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        # Tính số dư sau từng giao dịch trong một lượt duyệt.
        balances = running_balances(book)

        for tx, current_balance in zip(book, balances):
            print(
                f"{format_tx(tx)} | số dư {money(current_balance)}"
            )

    elif choice == "2":
        try:
            k = int(input("Số giao dịch: ").strip())

            if k <= 0:
                raise ValueError

        except ValueError:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return

        # Hiển thị giao dịch mới nhất trước.
        recent = book[-k:]

        for tx in reversed(recent):
            print(format_tx(tx))

    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Nhập và ghi giao dịch."""
    kind = input("Loại (THU/CHI): ")
    amount = input("Số tiền (đồng): ")

    try:
        tx = add_tx(book, kind, amount)

        print(
            f"Đã ghi {tx[0]}. "
            f"Số dư: {money(balance(book))}"
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def report_menu(book):
    """Menu báo cáo thu chi."""
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi")
    choice = input("Chọn báo cáo: ").strip()

    if choice == "1":
        total_income, total_expense, current_balance = totals(book)

        print(
            f"Tổng thu: {money(total_income)} | "
            f"Tổng chi: {money(total_expense)} | "
            f"Số dư: {money(current_balance)}"
        )

    elif choice == "2":
        expenses = top_expenses(book, 3)

        if not expenses:
            print("Chưa có khoản chi nào.")
        else:
            for i, tx in enumerate(expenses, start=1):
                print(f"{i}. {format_tx(tx)}")

    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Đo hiệu năng với các kích thước sổ mẫu."""
    rows = benchmark(SIZES)

    print("n | tính số dư (ms) | getsizeof list sổ (byte)")

    previous_time = None

    for n, milliseconds, book_size in rows:
        if previous_time is None:
            print(f"{n} | {milliseconds:.2f} | {book_size}")
        else:
            ratio = milliseconds / previous_time
            print(
                f"{n} | {milliseconds:.2f} (x{ratio:.1f}) | "
                f"{book_size}"
            )

        previous_time = milliseconds


def main():
    """Vòng lặp menu chính."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(book)

        elif choice == "2":
            add_menu(book)

        elif choice == "3":
            report_menu(book)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print(
                f"Chốt ca với số dư {money(balance(book))}. "
                "Tạm biệt!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
