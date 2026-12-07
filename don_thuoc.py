SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    return [order[:] for order in SAMPLE]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def normalize_code(code):
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    normalized = code.strip().upper()

    if len(normalized) != 6 or normalized[:2] != "PC" or any(char not in "0123456789" for char in normalized[2:]):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    return normalized


def add_order(orders, code, amount_text):
    normalized = normalize_code(code)

    if isinstance(amount_text, bool):
        raise ValueError("Số tiền phải là số nguyên dương")

    if isinstance(amount_text, int):
        amount = amount_text
    elif isinstance(amount_text, str):
        value = amount_text.strip()
        if not value or any(char not in "0123456789" for char in value):
            raise ValueError("Số tiền phải là số nguyên dương")
        amount = int(value)
    else:
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [normalized, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    normalized = normalize_code(code)
    cancelled = 0

    for order in orders:
        if order[0] == normalized and order[1] == "MOI":
            order[1] = "HUY"
            cancelled += 1

    if cancelled == 0:
        raise ValueError(f"Không có đơn {normalized} đang chờ")

    return cancelled


def compact(orders):
    write_idx = 0
    assignments = 0
    total = len(orders)

    for read_idx in range(total):
        if orders[read_idx][1] == "MOI":
            if write_idx != read_idx:
                temp = orders[write_idx]
                orders[write_idx] = orders[read_idx]
                orders[read_idx] = temp
                assignments += 2
            write_idx += 1

    return write_idx, assignments


def drop_cancelled(orders):
    write_idx = 0
    total = len(orders)

    for read_idx in range(total):
        if orders[read_idx][1] != "HUY":
            if write_idx != read_idx:
                orders[write_idx] = orders[read_idx]
            write_idx += 1

    removed = total - write_idx
    del orders[write_idx:]
    return removed


def merge_duplicates(orders):
    total = len(orders)
    if total == 0:
        return 0

    write_idx = 1

    for read_idx in range(1, total):
        if orders[read_idx][0] != orders[write_idx - 1][0]:
            if write_idx != read_idx:
                orders[write_idx] = orders[read_idx]
            write_idx += 1

    removed = total - write_idx
    del orders[write_idx:]
    return removed


def reverse_in_place(orders):
    left_idx = 0
    right_idx = len(orders) - 1

    while left_idx < right_idx:
        temp = orders[left_idx]
        orders[left_idx] = orders[right_idx]
        orders[right_idx] = temp
        left_idx += 1
        right_idx -= 1
