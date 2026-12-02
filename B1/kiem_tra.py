
import unittest
import subprocess
import sys

from don_hang import (
    make_orders,
    format_money,
    get_order_summary,
    add_order,
    search_order,
    count_orders_by_district
)


class TestGHTK(unittest.TestCase):

    def test_make_orders(self):
        orders = make_orders()

        self.assertEqual(len(orders), 5)
        self.assertEqual(orders[0][0], "GH1001")

        orders.pop()
        self.assertEqual(len(make_orders()), 5)

    def test_order_summary(self):
        orders = make_orders()

        total_orders, total_cod = get_order_summary(orders)

        self.assertEqual(total_orders, 5)
        self.assertEqual(total_cod, 2149000)

    def test_format_money(self):
        self.assertEqual(format_money(350000), "350.000đ")
        self.assertEqual(format_money(0), "0đ")
        self.assertEqual(format_money(1250000), "1.250.000đ")

    def test_add_order(self):
        orders = make_orders()

        result = add_order(
            orders,
            " gh1006 ",
            "Nguyễn Văn Nam",
            "Cầu Giấy",
            "500000"
        )

        self.assertEqual(result[0], "GH1006")
        self.assertEqual(result[3], 500000)
        self.assertEqual(len(orders), 6)

    def test_invalid_order(self):
        orders = make_orders()
        original_orders = [order.copy() for order in orders]

        invalid_cases = [
            ("", "Nguyễn Văn Nam", "Cầu Giấy", "1000"),
            ("GH1001", "Nguyễn Văn Nam", "Cầu Giấy", "1000"),
            ("GH1006", "", "Cầu Giấy", "1000"),
            ("GH1006", "Nguyễn Văn Nam", "", "1000"),
            ("GH1006", "Nguyễn Văn Nam", "Cầu Giấy", "-5000"),
            ("GH1006", "Nguyễn Văn Nam", "Cầu Giấy", "12.5"),
            ("GH1006", "Nguyễn Văn Nam", "Cầu Giấy", "abc")
        ]

        for case in invalid_cases:
            with self.subTest(case=case):
                with self.assertRaises(ValueError):
                    add_order(orders, *case)

                self.assertEqual(orders, original_orders)

    def test_search_order(self):
        orders = make_orders()

        order, comparisons = search_order(orders, "gh1003")

        self.assertIsNotNone(order)
        self.assertEqual(order[0], "GH1003")
        self.assertEqual(comparisons, 3)

        order, comparisons = search_order(orders, "GH1005")

        self.assertIsNotNone(order)
        self.assertEqual(comparisons, 5)

        order, comparisons = search_order(orders, "GH9999")

        self.assertIsNone(order)
        self.assertEqual(comparisons, 5)

    def test_count_district(self):
        orders = make_orders()

        self.assertEqual(
            count_orders_by_district(orders, "cẦu GIẤY"),
            2
        )

        self.assertEqual(
            count_orders_by_district(orders, "Đống Đa"),
            1
        )

        self.assertEqual(
            count_orders_by_district(orders, "Ba Đình"),
            0
        )

    def test_main_cli(self):
        user_input = (
            "\n"
            "7\n"
            "2.5\n"
            "abc\n"
            "2\n"
            " gh1001 \n"
            "Nguyễn Văn Nam\n"
            "Cầu Giấy\n"
            "100000\n"
            "3\n"
            " gh1003 \n"
            "5\n"
        )

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            text=True,
            capture_output=True,
            timeout=10
        )

        output = result.stdout

        self.assertEqual(result.returncode, 0)

        self.assertIn(
            "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
            output
        )

        self.assertIn(
            "Lỗi: Mã đơn GH1001 đã tồn tại.",
            output
        )

        self.assertIn(
            "Tìm thấy: GH1003 | Lê Minh Châu | Hà Đông | 1.250.000đ "
            "(đã so sánh 3 mã).",
            output
        )

        self.assertIn(
            "Đã lưu ca làm việc. Tạm biệt!",
            output
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
