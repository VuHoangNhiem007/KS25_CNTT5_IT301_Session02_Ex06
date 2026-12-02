"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""
import sys
import timeit

OPENING = 2000000          # tiền quỹ đầu ca
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"



def balance(book):
    """Tính số dư cuối sổ."""
    current_balance = OPENING

    for tx in book:
        if tx[1] == "THU":
            current_balance += tx[2]
        else:
            current_balance -= tx[2]

    return current_balance


def running_balances(book):
    """Tính số dư sau từng giao dịch trong một lượt duyệt."""
    current_balance = OPENING
    balances = []

    for tx in book:
        if tx[1] == "THU":
            current_balance += tx[2]
        else:
            current_balance -= tx[2]

        balances.append(current_balance)

    return balances


def next_code(book):
    """Tạo mã giao dịch tiếp theo."""
    number = len(book) + 1
    return f"GD{number:03d}"


def add_tx(book, kind_text, amount_text):
    """Kiểm tra và ghi giao dịch mới vào cuối sổ."""
    kind = kind_text.strip().upper()

    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    # Kiểm tra số dư trước khi ghi khoản chi.
    current_balance = balance(book)

    if kind == "CHI" and amount > current_balance:
        raise ValueError(
            f"Không đủ tiền trong quỹ: số dư {money(current_balance)}"
        )

    tx = [next_code(book), kind, amount]
    book.append(tx)

    return tx


def totals(book):
    """Tính tổng thu, tổng chi và số dư cuối."""
    total_income = 0
    total_expense = 0

    for tx in book:
        if tx[1] == "THU":
            total_income += tx[2]
        else:
            total_expense += tx[2]

    current_balance = OPENING + total_income - total_expense

    return total_income, total_expense, current_balance


def top_expenses(book, k):
    """Lấy k khoản chi lớn nhất, giữ thứ tự sổ nếu bằng tiền."""
    expenses = []

    for tx in book:
        if tx[1] == "CHI":
            expenses.append(tx)

    # sort ổn định: khoản chi bằng nhau vẫn giữ thứ tự ban đầu.
    expenses.sort(key=lambda tx: tx[2], reverse=True)

    return expenses[:k]


def benchmark(sizes, number=10):
    """Đo thời gian tính số dư và kích thước list sổ."""
    rows = []

    for n in sizes:
        book = make_big_book(n)

        # Đo thời gian trung bình cho một lần tính số dư.
        elapsed = timeit.timeit(
            lambda: balance(book),
            number=number,
        )

        milliseconds = elapsed / number * 1000
        book_size = sys.getsizeof(book)

        rows.append((n, milliseconds, book_size))

    return rows
