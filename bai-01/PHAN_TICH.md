# Phân tích và thiết kế: Ghép sách Fahasa

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem sách | Lựa chọn 1 | Danh sách sách và tổng số cuốn |
| Tìm một phiếu | Giá trị phiếu | Hai cuốn phù hợp hoặc thông báo không có |
| Tìm nhiều phiếu | Các phiếu cách nhau bằng dấu ; | Kết quả từng phiếu |
| Thêm sách | Mã, tên, giá | Thông báo thêm thành công |
| Thoát | Lựa chọn 5 | Tổng số sách và lời chào |

### Các trường hợp lỗi

- Tiền không hợp lệ: Số tiền phải là số nguyên từ 1000 đến 5000000.
- Không nhập phiếu: Chưa nhập phiếu nào.
- Phiếu sai: Phiếu thứ k: thông báo lỗi.
- Mã sai: Mã sách phải có dạng FH và 3 chữ số.
- Mã trùng: Mã sách đã có: <mã>.
- Tên sai: Tên sách phải có từ 1 đến 40 ký tự.
- Kho rỗng hoặc không có cặp: trả về None.

## 2. Luồng chương trình

B1. Khởi tạo danh sách sách và tập mã sách.

B2. Hiển thị menu.

B3. Nhập lựa chọn.

B4. Xử lý chức năng tương ứng.

B5. Nếu dữ liệu sai thì thông báo lỗi.

B6. Quay lại menu.

B7. Nếu chọn 5 thì kết thúc.

## 3. Thuật toán find_pair

B1. Tạo từ điển seen rỗng.

B2. Duyệt từng cuốn sách.

B3. Tính giá cần tìm = voucher - price.

B4. Nếu giá cần tìm có trong seen thì trả về hai cuốn.

B5. Nếu chưa tìm thấy, lưu giá sách hiện tại vào seen.

B6. Nếu duyệt hết thì trả về None.

### Lưu đồ

Bắt đầu
↓
Tạo seen rỗng
↓
Duyệt sách
↓
Tính giá cần tìm
↓
Giá cần tìm có trong seen?
- Có: Trả về cặp sách.
- Không: Lưu sách vào seen và tiếp tục.
↓
Hết sách: Trả về None.

### Chạy tay phiếu 200.000đ

| Sách | Giá | Giá cần tìm | Có trong seen? | seen sau bước |
|---|---:|---:|---|---|
| FH101 | 65000 | 135000 | Không | {65000: FH101} |
| FH102 | 120000 | 80000 | Không | {65000: FH101, 120000: FH102} |
| FH103 | 85000 | 115000 | Không | {65000: FH101, 120000: FH102, 85000: FH103} |
| FH104 | 135000 | 65000 | Có | Không cần thêm |

Kết quả: FH101 + FH104 = 200.000đ.

## 4. Tra trước, ghi sau

Với phiếu 240.000đ, khi xét FH102 có giá 120.000đ,
giá cần tìm cũng là 120.000đ.

Nếu ghi trước rồi tra thì có thể ghép FH102 với chính nó.

Vì vậy phải tra trước rồi mới ghi.

Với phiếu 170.000đ, FH103 và FH105 đều có giá 85.000đ.
Đây là hai cuốn khác nhau nên được phép ghép.

## 5. Số cặp và độ phức tạp

### Vét cạn

Số cặp = n * (n - 1) / 2.

- 8 cuốn: 8 * 7 / 2 = 28 cặp.
- 200.000 cuốn: 200.000 * 199.999 / 2
  = 19.999.900.000 cặp.

Thời gian: O(n²).

Bộ nhớ phụ: O(1).

### Bảng băm

Duyệt danh sách một lần và tra cứu bằng từ điển.

Thời gian trung bình: O(n).

Bộ nhớ phụ: O(n).

Bảng băm nhanh hơn khi kho sách lớn nhưng cần thêm
bộ nhớ để lưu các giá đã duyệt.