
SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    return [order.copy() for order in SAMPLE_ORDERS]


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    return (
        f"{order[0]} | {order[1]} | "
        f"{order[2]} | {format_money(order[3])}"
    )


def get_order_summary(orders):
    total_cod = 0

    for order in orders:
        total_cod += order[3]

    return len(orders), total_cod


def add_order(orders, order_code, receiver, district, cod):
    order_code = order_code.strip().upper()
    receiver = receiver.strip()
    district = district.strip()

    if not order_code:
        raise ValueError("Mã đơn không được để trống.")

    for order in orders:
        if order[0].upper() == order_code:
            raise ValueError(f"Mã đơn {order_code} đã tồn tại.")

    if not receiver:
        raise ValueError("Tên người nhận không được để trống.")

    if not district:
        raise ValueError("Tên quận không được để trống.")

    try:
        if isinstance(cod, bool):
            raise ValueError

        if isinstance(cod, int):
            cod_value = cod
        elif isinstance(cod, str):
            cod_text = cod.strip()

            if not cod_text or not cod_text.isdecimal():
                raise ValueError

            cod_value = int(cod_text)
        else:
            raise ValueError

        if cod_value < 0:
            raise ValueError

    except (ValueError, TypeError):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    new_order = [order_code, receiver, district, cod_value]
    orders.append(new_order)

    return new_order


def search_order(orders, order_code):
    order_code = order_code.strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1

        if order[0].upper() == order_code:
            return order, comparisons

    return None, comparisons


def count_orders_by_district(orders, district):
    district = district.strip().casefold()
    count = 0

    for order in orders:
        if order[2].strip().casefold() == district:
            count += 1

    return count
