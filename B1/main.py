
from don_hang import (
    make_orders,
    format_money,
    format_order,
    get_order_summary,
    add_order,
    search_order,
    count_orders_by_district
)


def show_menu():
    print("\n===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def display_orders(orders):
    if not orders:
        print("Danh sách đơn hàng trống.")
    else:
        for index, order in enumerate(orders, start=1):
            print(f"{index}. {format_order(order)}")

    total_orders, total_cod = get_order_summary(orders)

    print(
        f"Tổng: {total_orders} đơn, "
        f"thu hộ {format_money(total_cod)}"
    )


def handle_add_order(orders):
    print("\n--- THÊM ĐƠN HÀNG MỚI ---")

    order_code = input("Nhập mã đơn: ")
    receiver = input("Nhập tên người nhận: ")
    district = input("Nhập quận: ")
    cod = input("Nhập tiền thu hộ: ")

    try:
        new_order = add_order(
            orders,
            order_code,
            receiver,
            district,
            cod
        )

        print(
            f"Đã thêm đơn {new_order[0]}. "
            f"Hiện có {len(orders)} đơn."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_search_order(orders):
    order_code = input("Nhập mã đơn: ").strip().upper()

    found_order, comparisons = search_order(orders, order_code)

    if found_order is not None:
        print(
            f"Tìm thấy: {format_order(found_order)} "
            f"(đã so sánh {comparisons} mã)."
        )
    else:
        print(
            f"Không tìm thấy đơn {order_code} "
            f"(đã so sánh {comparisons} mã)."
        )


def handle_count_district(orders):
    district = input("Nhập tên quận: ").strip()

    count = count_orders_by_district(orders, district)

    print(f"Quận {district} có {count} đơn.")


def main():
    orders = make_orders()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in ["1", "2", "3", "4", "5"]:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )
            continue

        if choice == "1":
            display_orders(orders)

        elif choice == "2":
            handle_add_order(orders)

        elif choice == "3":
            handle_search_order(orders)

        elif choice == "4":
            handle_count_district(orders)

        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
