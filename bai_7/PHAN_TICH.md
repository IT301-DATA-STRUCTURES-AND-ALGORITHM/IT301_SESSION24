# Phân tích và thiết kế: đếm cách dùng hết mã giảm giá Sendo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giá sản phẩm | Chọn `1` (chuỗi menu) | `Giá (nghìn đồng): 120, 80, 200, 120, 150, 50, 80, 120, 170, 100` và `Có 10 sản phẩm` | Danh sách rỗng hoặc 1 sản phẩm vẫn in bình thường, không lỗi |
| 2. Chọn giải pháp | Chọn `2`, sau đó nhập `"1"` hoặc `"2"` (chuỗi, cho phép khoảng trắng) | `Đang dùng giải pháp <1 hoặc 2>` | Nhập khác `"1"`/`"2"` (ví dụ `"3"`, `""`, `"hai"`): `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 3. Đếm cho một mã giảm giá | Chọn `3`, sau đó nhập mã (chuỗi số nguyên từ `1` đến `100000`) | `Mã <giá trị>: <c> cách ghép` | Không phải số nguyên hoặc ngoài `[1, 100000]`: `Lỗi: Mã giảm giá phải là số nguyên từ 1 đến 100000`. Gian hàng rỗng / 1 sản phẩm / không có cặp phù hợp: `0` cách ghép |
| 4. Đếm cho nhiều mã | Chọn `4`, sau đó nhập chuỗi các mã cách nhau bởi `;` (ví dụ `"200; 240"`) | In mỗi dòng một kết quả `Mã <giá trị>: <c> cách ghép` theo đúng thứ tự nhập | Chuỗi rỗng hoặc chỉ có `;`/khoảng trắng: `Lỗi: Chưa nhập mã giảm giá nào`. Mã thứ `k` sai: `Lỗi: Mã thứ <k>: Mã giảm giá phải là số nguyên từ 1 đến 100000` |
| 5. Đo so sánh hai giải pháp | Chọn `5` | Bảng đo cho `n = 500, 1000, 2000` dạng `n | giải pháp 1 (ms) | giải pháp 2 (ms)` | Không có dữ liệu người dùng nhập; dùng bộ dữ liệu ngẫu nhiên cố định (`seed=22`) |
| 6. Thoát | Chọn `6` | `Tạm biệt!` và kết thúc chương trình | — |
| Nhập menu sai | Chuỗi bất kỳ ngoài `"1"`..`"6"` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách giá `prices = make_prices()` (không sửa list trong suốt quá trình chạy).
2. Đặt giải pháp mặc định là giải pháp 2 (`current_choice = "2"`, `count_func = choose("2")`).
3. Lặp vô hạn:
   - In menu chính (`show_menu()`).
   - Đọc lựa chọn `choice` từ người dùng.
   - Dùng `match choice:` để rẽ nhánh:
     - `"1"`: In danh sách giá và số lượng sản phẩm.
     - `"2"`: Đọc lựa chọn giải pháp, gọi `choose()`, cập nhật `count_func` nếu hợp lệ; nếu lỗi thì in `Lỗi: <thông báo>`.
     - `"3"`: Đọc chuỗi mã giảm giá, gọi `check_voucher()`, tính số cách ghép bằng `count_func`, in kết quả; nếu lỗi thì in `Lỗi: <thông báo>`.
     - `"4"`: Đọc chuỗi nhiều mã, gọi `count_many(count_func, prices, text)`, in từng dòng kết quả; nếu lỗi thì in `Lỗi: <thông báo>`.
     - `"5"`: Gọi `benchmark()`, in tiêu đề và từng dòng `n=<size> | <ms1> | <ms2>`.
     - `"6"`: In `Tạm biệt!` và `break` thoát vòng lặp.
     - `_`: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### Giải pháp 1 — Thử mọi cặp vị trí `i < j` (`count_pairs_v1`)

- **Ý tưởng:** Dùng hai vòng lặp lồng nhau duyệt tất cả cặp chỉ số `0 <= i < j < n`. Nếu `prices[i] + prices[j] == voucher` thì tăng biến đếm lên 1.
- **Minh họa trên dữ liệu mẫu `[120, 80, 200, 120, 150, 50, 80, 120, 170, 100]` với mã `200`:**
  - `120` (vị trí 0) ghép với `80` (vị trí 1, 6) → 2 cách
  - `120` (vị trí 3) ghép với `80` (vị trí 1, 6) → 2 cách *(chỉ tính j > i: vị trí 3 với 6)*
  - `80` (vị trí 1) ghép với `120` (vị trí 3, 7) → 2 cách
  - `150` (vị trí 4) ghép với `50` (vị trí 5) → 1 cách
  - Tổng: 6 cách `(120, 80)` + 1 cách `(150, 50)` = **7 cách ghép**.
- **Mã giả:**
```text
count = 0
for i from 0 to n - 1:
    for j from i + 1 to n - 1:
        if prices[i] + prices[j] == voucher:
            count = count + 1
return count
```

### Giải pháp 2 — Bảng băm một lượt (`count_pairs_v2`)

- **Ý tưởng:** Duyệt `prices` đúng **một vòng lặp**. Dùng từ điển `seen` để lưu số lần xuất hiện của các mức giá **đã đi qua trước đó**.
  - **Từ điển lưu gì:** `key` là mức giá `price`, `value` là số lượng sản phẩm có giá đó đã duyệt qua trước vị trí hiện tại.
  - **Mỗi bước cộng thêm bao nhiêu và vì sao:** Với giá `price` đang xét, giá cần tìm là `need = voucher - price`. Nếu `need` đã có trong `seen`, cộng thêm `seen[need]` vào tổng vì mỗi sản phẩm có giá `need` xuất hiện trước đó đều tạo thành một cặp hợp lệ `i < j` với sản phẩm hiện tại.
  - **Tra trước hay ghi trước:** Phải **tra trước, ghi sau**. Nếu ghi `seen[price]` trước khi tra, khi `price * 2 == voucher` (ví dụ giá `50`, mã `100`), sản phẩm sẽ bị tự ghép với chính nó.
- **Minh họa trên dữ liệu mẫu với mã `200`:**
  - `120` → cần `80` (chưa có), ghi `{120: 1}`
  - `80` → cần `120` (có 1) → `+1`, ghi `{120: 1, 80: 1}`
  - `120` → cần `80` (có 1) → `+1`, ghi `{..., 120: 2}`
  - `150` → cần `50` (chưa có), ghi `{..., 150: 1}`
  - `50` → cần `150` (có 1) → `+1`, ghi `{..., 50: 1}`
  - `80` → cần `120` (có 2) → `+2`, ghi `{..., 80: 2}`
  - `120` → cần `80` (có 2) → `+2`, ghi `{..., 120: 3}`
  - Tổng cộng: `1 + 1 + 1 + 2 + 2 = 7` cách ghép.
- **Mã giả:**
```text
seen = {}
count = 0
for price in prices:
    need = voucher - price
    if need in seen:
        count = count + seen[need]
    seen[price] = seen.get(price, 0) + 1
return count
```

## 4. Chạy tay giải pháp 2 với mã 240

Dữ liệu mẫu: `[120, 80, 200, 120, 150, 50, 80, 120, 170, 100]`

| Giá đang xét | Giá cần tìm | Cộng thêm | Tổng số cách | Từ điển sau bước |
|---|---|---|---|---|
| 120 | 120 | 0 | 0 | `{120: 1}` |
| 80 | 160 | 0 | 0 | `{120: 1, 80: 1}` |
| 200 | 40 | 0 | 0 | `{120: 1, 80: 1, 200: 1}` |
| 120 | 120 | 1 | 1 | `{120: 2, 80: 1, 200: 1}` |
| 150 | 90 | 0 | 1 | `{120: 2, 80: 1, 200: 1, 150: 1}` |
| 50 | 190 | 0 | 1 | `{120: 2, 80: 1, 200: 1, 150: 1, 50: 1}` |
| 80 | 160 | 0 | 1 | `{120: 2, 80: 2, 200: 1, 150: 1, 50: 1}` |
| 120 | 120 | 2 | 3 | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1}` |
| 170 | 70 | 0 | 3 | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1, 170: 1}` |
| 100 | 140 | 0 | 3 | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1, 170: 1, 100: 1}` |

Kết quả: **3 cách ghép** (chọn 2 trong 3 sản phẩm giá 120).

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 (`count_pairs_v1`) | Giải pháp 2 (`count_pairs_v2`) |
|---|---|---|
| Tốc độ (Big-O) | $O(n^2)$ — rất chậm khi `n` lớn | $O(n)$ trung bình — duyệt đúng 1 lượt |
| Bộ nhớ phụ | $O(1)$ — chỉ dùng vài biến đếm | $O(n)$ — lưu từ điển `seen` theo số mức giá khác nhau |
| Độ dễ đọc | Rất dễ hiểu, trực quan theo định nghĩa bài toán | Dễ đọc với người quen cấu trúc bảng băm (`dict`) |
| Dễ bảo trì | Ngắn gọn, ít rủi ro sai thứ tự | Cần lưu ý quy tắc "tra trước, ghi sau" để không tự ghép |
| Phù hợp bối cảnh | Chỉ phù hợp gian hàng rất nhỏ hoặc dùng làm hàm đối chiếu kết quả | Rất phù hợp cho gian hàng lớn (lên tới 200.000+ sản phẩm) |

Phiên bản Python, máy đo: `Python 3.10.16 (Linux x86_64)`

Kết quả đo thực tế (chức năng 5):

```text
n | giải pháp 1 (ms) | giải pháp 2 (ms)
n=500 | 14.5 | 0.13
n=1000 | 57.5 | 0.26
n=2000 | 236.8 | 0.59
```

Tỉ lệ thời gian khi `n` gấp đôi:
- **Giải pháp 1:** `57.5 / 14.5 ≈ 3.97x` (từ 500 lên 1000) và `236.8 / 57.5 ≈ 4.12x` (từ 1000 lên 2000) — tăng xấp xỉ **4 lần**, đúng với độ phức tạp $O(n^2)$.
- **Giải pháp 2:** `0.26 / 0.13 = 2.00x` (từ 500 lên 1000) và `0.59 / 0.26 ≈ 2.27x` (từ 1000 lên 2000) — tăng xấp xỉ **2 lần**, đúng với độ phức tạp $O(n)$.

## 6. Lựa chọn

Chọn **Giải pháp 2 (`count_pairs_v2`)** làm giải pháp mặc định cho hệ thống Sendo. Với gian hàng lớn có 200.000 sản phẩm, giải pháp 1 ($O(n^2)$) phải thực hiện khoảng $2 	imes 10^{10}$ phép so sánh (mất rất nhiều thời gian), trong khi giải pháp 2 ($O(n)$) chỉ duyệt một lượt và hoàn thành dưới 2 giây. Bộ nhớ phụ $O(n)$ của từ điển hoàn toàn chấp nhận được trên máy chủ hiện đại. Giải pháp 1 vẫn được giữ lại để người dùng có thể chọn chuyển đổi, đo so sánh và dùng làm hàm đối chiếu kiểm thử.
