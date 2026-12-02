
PHÂN TÍCH BÀI TOÁN GHTK DAILY ORDERS CLI

1. MỤC TIÊU

Xây dựng chương trình quản lý đơn hàng giao trong ngày tại bưu cục GHTK bằng Python.

Chương trình sử dụng danh sách hai chiều (list lồng nhau) để lưu thông tin đơn hàng.

Mỗi đơn hàng gồm 4 trường:
- Mã đơn
- Người nhận
- Quận
- Tiền thu hộ

2. PHÂN TÍCH INPUT / OUTPUT

CHỨC NĂNG 1: Xem danh sách và tổng tiền thu hộ

Input:
- Danh sách đơn hàng.

Output:
- Danh sách đơn được đánh số thứ tự.
- Tổng số đơn.
- Tổng tiền thu hộ.

Trường hợp đặc biệt:
- Danh sách rỗng: thông báo danh sách trống và tổng 0 đơn.

CHỨC NĂNG 2: Thêm đơn mới

Input:
- Mã đơn.
- Tên người nhận.
- Quận.
- Tiền thu hộ.

Output:
- Thông báo thêm thành công.
- Số lượng đơn hiện tại.

Các trường hợp lỗi:
- Mã đơn trống.
- Mã đơn đã tồn tại.
- Người nhận trống.
- Quận trống.
- Tiền thu hộ không phải số nguyên không âm.

Khi có lỗi:
- Phát sinh ValueError.
- In thông báo lỗi.
- Không thay đổi danh sách đơn hàng.

Mã đơn được chuyển thành chữ in hoa và loại bỏ khoảng trắng ở hai đầu.

CHỨC NĂNG 3: Tra cứu đơn theo mã

Input:
- Mã đơn cần tìm.
- Danh sách đơn hàng.

Output:
- Thông tin đơn hàng nếu tìm thấy.
- Thông báo không tìm thấy nếu không tồn tại.
- Số lần so sánh mã.

Mã nhập được chuẩn hóa thành chữ in hoa.
Thuật toán sử dụng tìm kiếm tuyến tính.

CHỨC NĂNG 4: Đếm đơn theo quận

Input:
- Tên quận.
- Danh sách đơn hàng.

Output:
- Số đơn thuộc quận được nhập.

Tên quận được so sánh không phân biệt chữ hoa, chữ thường.

CHỨC NĂNG 5: Thoát

Input:
- Lựa chọn 5.

Output:
- Đã lưu ca làm việc. Tạm biệt!

Chương trình kết thúc.

3. LUỒNG CHƯƠNG TRÌNH

1. Khởi tạo danh sách đơn hàng bằng make_orders().
2. Hiển thị menu.
3. Nhận lựa chọn từ người dùng.
4. Kiểm tra lựa chọn có hợp lệ hay không.
5. Nếu không hợp lệ, thông báo lỗi và quay lại menu.
6. Nếu chọn 1, hiển thị danh sách và tính tổng tiền.
7. Nếu chọn 2, nhập thông tin và kiểm tra đơn mới.
8. Nếu chọn 3, tìm kiếm mã và đếm số lần so sánh.
9. Nếu chọn 4, đếm đơn theo quận.
10. Nếu chọn 5, thông báo và kết thúc.

4. THUẬT TOÁN TÌM KIẾM TUYẾN TÍNH

Duyệt danh sách từ phần tử đầu tiên.

Với mỗi đơn:
- Tăng biến comparisons lên 1.
- So sánh mã đơn với mã cần tìm.
- Nếu trùng, trả về đơn hàng và số lần so sánh.
- Nếu hết danh sách mà không tìm thấy, trả về None.

BẢNG SỐ LẦN SO SÁNH

Danh sách có 5 đơn:

Trường hợp             Mã đơn       Số lần so sánh
Đầu danh sách          GH1001       1
Thứ hai                GH1002       2
Thứ ba                 GH1003       3
Cuối danh sách         GH1005       5
Không tồn tại          GH9999       5

Với n đơn hàng:

- Tốt nhất: 1 lần so sánh.
- Xấu nhất: n lần so sánh.
- Trung bình: khoảng (n + 1) / 2 lần nếu vị trí tìm kiếm phân bố đều và mã chắc chắn tồn tại.

5. PHÂN TÍCH BIG-O

Gọi n là số lượng đơn hàng.

Chức năng                         Độ phức tạp
Xem danh sách và tổng tiền        O(n)
Thêm đơn mới                      O(n)
Tra cứu đơn                       O(n)
Đếm theo quận                     O(n)

Giải thích:

- Xem danh sách: duyệt toàn bộ danh sách.
- Thêm đơn: kiểm tra mã trùng trước khi thêm.
- Tra cứu: sử dụng tìm kiếm tuyến tính.
- Đếm theo quận: duyệt và kiểm tra từng đơn.

KẾT LUẬN

Chương trình sử dụng list lồng nhau và các thuật toán duyệt tuyến tính.

Độ phức tạp của các chức năng chính tối đa là O(n).

Cách triển khai phù hợp với bài tập Python cơ bản, đồng thời dễ mở rộng khi số lượng đơn hàng tăng.
