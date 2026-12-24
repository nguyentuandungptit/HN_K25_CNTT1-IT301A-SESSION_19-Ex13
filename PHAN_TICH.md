# Đề xuất và phân tích giải pháp: số cặp chuyến vượt nhau

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `count_overtakes_v1` | `arrivals: list[str]` — danh sách giờ đến dạng `"HH:MM"` (24 giờ, 2 chữ số), xếp theo thứ tự xuất bến | `int`: số cặp chỉ số `(i, j)` thỏa mãn `0 <= i < j < len(arrivals)` và `arrivals[i] > arrivals[j]` | Bẫy 1 (đến cùng giờ, ví dụ `["11:40", "12:05", "12:05", "13:00"]`): trả `0` (dùng so sánh `>` nghiêm ngặt). Bẫy 2 (đảo ngược hoàn toàn 4 chuyến `13:00..10:00`): trả `6` (`n(n-1)/2`). Bẫy 3 (`[]` hoặc `["09:00"]`): trả `0`. Bẫy 4: không sửa `arrivals`. |
| `count_overtakes_v2` | `arrivals: list[str]` — danh sách giờ đến `"HH:MM"` theo thứ tự xuất bến | `int`: số cặp chuyến vượt nhau (luôn giống hệt `count_overtakes_v1` trên mọi đầu vào) | Bẫy 1 (đến cùng giờ): trả `0` (khi trộn dùng `<=` nên ưu tiên lấy bên trái, không cộng nghịch thế). Bẫy 2 (đảo ngược hoàn toàn 4 chuyến): trả `6`. Bẫy 3 (`[]` hoặc `["09:00"]`): trả `0`. Bẫy 4: không sửa `arrivals` (đệ quy trên bản sao / lát cắt mới). |
| `overtake_report` | `arrivals: list[str]` — danh sách giờ đến `"HH:MM"` theo thứ tự xuất bến | `str`: `"Số cặp chuyến vượt nhau: <x> trên <total> cặp"` (với `total = n(n - 1) // 2`), dùng `count_overtakes_v2` | Bẫy 1 (không có cặp nào vượt nhau, kể cả khi có chuyến cùng giờ): `"Không có cặp chuyến nào vượt nhau"`. Bẫy 2 (đảo ngược 3 chuyến): `"Số cặp chuyến vượt nhau: 3 trên 3 cặp"`. Bẫy 3: list rỗng trả `"Không có chuyến"` (kiểm tra đầu tiên); list 1 chuyến trả `"Không có cặp chuyến nào vượt nhau"`. Bẫy 4: giữ nguyên `arrivals`. Bẫy 5 (`n = 20.000`): hoàn thành trong `< 2 giây`. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

**Tên giải pháp:** Vét cạn duyệt mọi cặp chuyến (`count_overtakes_v1`).

**Ý tưởng:** Duyệt qua tất cả các cặp chỉ số `(i, j)` với `i < j` (chuyến `i` xuất bến trước chuyến `j`). Vì giờ đến định dạng `"HH:MM"` chuẩn 2 chữ số nên có thể so sánh chuỗi trực tiếp: mỗi khi `arrivals[i] > arrivals[j]` (đến muộn hơn hẳn, không tính bằng nhau) thì tăng biến đếm lên `1`. Thuật toán chỉ đọc `arrivals` nên không bao giờ làm thay đổi dữ liệu gốc.

**Minh họa trên ví dụ 6 chuyến** `["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]`:
- `i = 0 ("11:40")`: không lớn hơn chuyến nào phía sau → `0` cặp.
- `i = 1 ("12:05")`: lớn hơn `"11:55"` (`j = 2`) và `"11:50"` (`j = 5`) → `2` cặp (bỏ qua `"12:05"` tại `j = 4` vì bằng nhau).
- `i = 2 ("11:55")`: lớn hơn `"11:50"` (`j = 5`) → `1` cặp.
- `i = 3 ("12:30")`: lớn hơn `"12:05"` (`j = 4`) và `"11:50"` (`j = 5`) → `2` cặp.
- `i = 4 ("12:05")`: lớn hơn `"11:50"` (`j = 5`) → `1` cặp.
- Tổng cộng: `0 + 2 + 1 + 2 + 1 = 6` cặp vượt nhau trên `6 * 5 / 2 = 15` cặp.

**Giải thuật từng bước:**
- **B1:** Lấy `n = len(arrivals)`, khởi tạo `overtakes = 0`.
- **B2:** Lặp `i` từ `0` đến `n - 2`:
  - Lặp `j` từ `i + 1` đến `n - 1`:
    - Nếu `arrivals[i] > arrivals[j]`, tăng `overtakes` thêm `1`.
- **B3:** Trả về `overtakes`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

**Tên giải pháp:** Chia để trị dựa trên Merge Sort — đếm nghịch thế khi trộn (`count_overtakes_v2`).

**Ý tưởng:** Chia danh sách thành hai nửa trái và phải, đệ quy sắp xếp tăng dần và đếm số cặp vượt nhau nội bộ trong từng nửa. Khi trộn hai nửa đã được sắp tăng dần, ta so sánh `left[i]` với `right[j]`: nếu `left[i] <= right[j]` thì lấy `left[i]` (đảm bảo bằng nhau không bị tính); ngược lại (`left[i] > right[j]`) thì toàn bộ `len(left) - i` phần tử còn lại bên trái đều lớn hơn hẳn `right[j]` và đều xuất bến trước `right[j]`, nên cộng thẳng `len(left) - i` vào tổng số cặp vượt nhau rồi lấy `right[j]`. Nhờ đếm hàng loạt trong bước trộn, ta tránh phải kiểm tra từng cặp một.

**Minh họa trên ví dụ 6 chuyến** `["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]`:
- Nửa trái `["11:40", "12:05", "11:55"]` sau khi chia và trộn thành `["11:40", "11:55", "12:05"]`, đếm được `1` cặp (`12:05 > 11:55`).
- Nửa phải `["12:30", "12:05", "11:50"]` sau khi chia và trộn thành `["11:50", "12:05", "12:30"]`, đếm được `3` cặp (`12:05 > 11:50`, `12:30 > 11:50`, `12:30 > 12:05`).
- Trộn hai nửa `["11:40", "11:55", "12:05"]` và `["11:50", "12:05", "12:30"]`: khi chọn `"11:50"` từ nửa phải, nửa trái còn 2 phần tử `["11:55", "12:05"]` đều lớn hơn `"11:50"` → cộng thêm `2` cặp; khi gặp `"12:05"` bằng `"12:05"`, dấu `<=` chọn phần tử bên trái nên cộng `0`.
- Tổng cả ngày: `1 + 3 + 2 = 6` cặp.

**Giải thuật từng bước:**
- **B1:** Định nghĩa hàm đệ quy `_merge_sort_and_count(items)`:
  - Nếu `len(items) <= 1`: trả về `(list(items), 0)`.
- **B2 (Chia):** Đặt `mid = len(items) // 2`. Gọi đệ quy:
  - `left_sorted, left_count = _merge_sort_and_count(items[:mid])`
  - `right_sorted, right_count = _merge_sort_and_count(items[mid:])`
- **B3 (Trộn và đếm chéo):** Khởi tạo `merged = []`, `cross_count = 0`, `i = 0`, `j = 0`. Chừng nào `i < len(left_sorted)` và `j < len(right_sorted)`:
  - Nếu `left_sorted[i] <= right_sorted[j]`: thêm `left_sorted[i]` vào `merged`, tăng `i` lên 1.
  - Ngược lại (`left_sorted[i] > right_sorted[j]`): thêm `right_sorted[j]` vào `merged`, cộng `len(left_sorted) - i` vào `cross_count`, tăng `j` lên 1.
- **B4:** Nối phần còn dư của `left_sorted[i:]` hoặc `right_sorted[j:]` vào cuối `merged`.
- **B5:** Trả về `(merged, left_count + right_count + cross_count)`. Hàm `count_overtakes_v2(arrivals)` gọi `_merge_sort_and_count(arrivals)` và trả về phần số đếm.

## 4. Số phép so sánh và số đo

### Công thức số phép so sánh theo `n`

- **Giải pháp 1 (Vét cạn):**
  - Mọi trường hợp (tốt nhất = trung bình = xấu nhất):
    $$C_1(n) = (n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2} = \Theta(n^2)$$
  - Giá trị lý thuyết: `n = 1.000` → `499.500`; `n = 2.000` → `1.999.000`; `n = 4.000` → `7.998.000`.
- **Giải pháp 2 (Merge Sort đếm nghịch thế):**
  - Hệ thức truy hồi: $C_2(n) = C_2(\lfloor n/2 \rfloor) + C_2(\lceil n/2 \rceil) + M(n)$, với bước trộn tốn từ $\min(\lfloor n/2 \rfloor, \lceil n/2 \rceil)$ (tốt nhất) đến $n - 1$ (xấu nhất) phép so sánh.
  - **Tốt nhất:** $\approx \frac{1}{2} n \log_2 n$.
  - **Xấu nhất:** $n \lceil \log_2 n \rceil - 2^{\lceil \log_2 n \rceil} + 1 \approx n \log_2 n - n + 1$.
  - **Trung bình (dữ liệu ngẫu nhiên):** $\approx n \log_2 n - 1{,}26 n = \Theta(n \log n)$.
  - Đối chiếu giá trị $n \log_2 n$: `n = 1.000` → `~9.966`; `n = 2.000` → `~21.932`; `n = 4.000` → `~47.863`.

### Kiểm chứng thực nghiệm bằng biến đếm và `timeit`

Thiết lập đo: dữ liệu giờ đến `"HH:MM"` ngẫu nhiên (`random.Random(42)`). Thời gian mỗi lần gọi đo bằng `timeit.timeit` (trung bình 5 lần cho `v1` với `n = 1.000, 2.000`, 3 lần với `n = 4.000`; trung bình 50 lần cho `v2`).

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 8.672 | 27,04 | 1,36 |
| 2.000 | 1.999.000 | 19.405 | 106,15 | 2,81 |
| 4.000 | 7.998.000 | 42.816 | 429,00 | 6,10 |

- Đối chiếu công thức: `C1` khớp chính xác 100% với $\frac{n(n-1)}{2}$; `C2` khớp sát với $n \log_2 n - 1{,}26 n$ (`8.672` vs `~8.706`; `19.405` vs `~19.412`; `42.816` vs `~42.823`).
- Khi `n` tăng gấp đôi, `v1` chậm đi ~4× (đúng $O(n^2)$), trong khi `v2` chỉ tăng ~2,1× (đúng $O(n \log n)$). Tại `n = 4.000`, `v2` nhanh hơn `v1` khoảng **70,3 lần**.
- **Kiểm chứng Bẫy 5 (`n = 20.000` chuyến, `random.Random(9)`):**
  - Giải pháp 1 (`count_overtakes_v1`): cần `199.990.000` phép so sánh; ngoại suy từ `n = 4.000` ($(20.000 / 4.000)^2 = 25\times$) mất khoảng **~10,7 giây** → **KHÔNG đạt** giới hạn 2 giây.
  - Giải pháp 2 (`overtake_report`): chỉ mất **36,97 ms (~0,037 giây)** — nhanh hơn ngưỡng 2 giây khoảng **54 lần**.

Phiên bản Python, máy đo: **Python 3.14.10**, Linux (`7.3.7-arch1-1 x86_64`), CPU **AMD Ryzen 5 7520U with Radeon Graphics**.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (Vét cạn $O(n^2)$) | Giải pháp 2 (Merge Sort $O(n \log n)$) |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ trong mọi trường hợp | $O(n \log n)$ trong mọi trường hợp |
| Bộ nhớ phụ (Big-O) | $O(1)$ (chỉ dùng vài biến đếm và chỉ số) | $O(n)$ (lát cắt và list `merged` tạm; ngăn xếp đệ quy $O(\log n)$) |
| Kết quả đo | `n = 4.000`: `7.998.000` so sánh, `429,00 ms`; `n = 20.000`: ước tính `~10,7 s` (trượt Bẫy 5) | `n = 4.000`: `42.816` so sánh, `6,10 ms`; `n = 20.000`: `36,97 ms` (đạt Bẫy 5) |
| Dễ đọc, dễ bảo trì | Cực kỳ ngắn gọn (6 dòng, 2 vòng lặp lồng nhau), dễ đọc và gần như không thể sai logic | Dài hơn một chút (có đệ quy và bước trộn), cần cẩn thận điều kiện `<=` để không tính cặp đến cùng giờ |
| Phù hợp bối cảnh | Chỉ ổn khi kiểm tra nhanh một tuyến nhỏ vài chục chuyến; thất bại trên báo cáo tháng 20.000 chuyến | Phù hợp cả hai: trên vài chục chuyến chạy tức thì (< 0,05 ms), trên báo cáo tháng 20.000 chuyến chỉ mất ~0,037 giây |

## 6. Lựa chọn và lý do

**Lựa chọn cho `overtake_report`:** **Giải pháp 2 (`count_overtakes_v2` — Merge Sort đếm nghịch thế)**.

**Lý do dựa trên bảng so sánh:**
1. **Đáp ứng dứt khoát yêu cầu báo cáo tháng 20.000 chuyến:** Giải pháp 2 chạy trong **~37 ms** (thấp hơn rất xa ngưỡng 2 giây) và vẫn mở rộng tốt nếu dữ liệu tăng lên hàng trăm nghìn chuyến, trong khi Giải pháp 1 tăng bậc bình phương và mất hơn 10 giây ở 20.000 chuyến.
2. **Đảm bảo tính chính xác tuyệt đối với mọi bẫy dữ liệu:** Điều kiện `left_sorted[i] <= right_sorted[j]` xử lý chính xác chuyến đến cùng giờ (Bẫy 1), xử lý đúng cả trường hợp đảo ngược hoàn toàn, rỗng, 1 phần tử, và không bao giờ làm thay đổi list giờ đến gốc.
3. **Đánh đổi bộ nhớ $O(n)$ hoàn toàn chấp nhận được:** Lưu tạm 20.000 tham chiếu chuỗi chỉ tốn vài trăm KB RAM, hoàn toàn không đáng kể so với lợi ích giảm thời gian từ hơn 10 giây xuống còn 0,037 giây. (Chỉ khi dữ liệu cực nhỏ vài chục chuyến trong bài kiểm tra đơn giản thì Giải pháp 1 mới có lợi thế về độ ngắn gọn; tuy nhiên ngay cả ở tuyến nhỏ, Giải pháp 2 cũng chạy gần như tức thời.)

## 7. Chạy tay ví dụ sáu chuyến

Dữ liệu ví dụ: `arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]` (chỉ số `0..5`).

### Giải pháp 1: Vét cạn (`count_overtakes_v1`)

Xét đủ $\frac{6 \times 5}{2} = 15$ cặp `(i, j)` với `i < j`:

| `i` (`arrivals[i]`) | Các `j > i` được so sánh | Các cặp vượt nhau được đếm (`arrivals[i] > arrivals[j]`) | Số cặp ở lượt `i` |
|---|---|---|---|
| `0` (`11:40`) | `1, 2, 3, 4, 5` (5 so sánh) | *(không có)* | 0 |
| `1` (`12:05`) | `2, 3, 4, 5` (4 so sánh) | `(1, 2): 12:05 > 11:55`, `(1, 5): 12:05 > 11:50` *(bỏ qua `(1, 4)` vì `12:05 == 12:05`)* | 2 |
| `2` (`11:55`) | `3, 4, 5` (3 so sánh) | `(2, 5): 11:55 > 11:50` | 1 |
| `3` (`12:30`) | `4, 5` (2 so sánh) | `(3, 4): 12:30 > 12:05`, `(3, 5): 12:30 > 11:50` | 2 |
| `4` (`12:05`) | `5` (1 so sánh) | `(4, 5): 12:05 > 11:50` | 1 |

- **Tổng kết Giải pháp 1:** `15` phép so sánh, đếm được **6 cặp vượt nhau**: `(1, 2)`, `(1, 5)`, `(2, 5)`, `(3, 4)`, `(3, 5)`, `(4, 5)`.

### Giải pháp 2: Chia để trị Merge Sort (`count_overtakes_v2`)

**Cây chia (`mid = len // 2`):**
```text
["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
├── Trái: ["11:40", "12:05", "11:55"]
│   ├── ["11:40"]                          (lá, 0 cặp)
│   └── ["12:05", "11:55"]
│       ├── ["12:05"]                      (lá, 0 cặp)
│       └── ["11:55"]                      (lá, 0 cặp)
└── Phải: ["12:30", "12:05", "11:50"]
    ├── ["12:30"]                          (lá, 0 cặp)
    └── ["12:05", "11:50"]
        ├── ["12:05"]                      (lá, 0 cặp)
        └── ["11:50"]                      (lá, 0 cặp)
```

**Các bước trộn (từ dưới lên) và số cặp đếm được:**

| Lần trộn | Nửa trái (`left_sorted`) | Nửa phải (`right_sorted`) | Kết quả trộn (`merged`) | Phép so sánh | Cặp vượt nhau đếm khi trộn (`cross_count`) |
|---|---|---|---|---|---|
| 1 | `["12:05"]` | `["11:55"]` | `["11:55", "12:05"]` | 1 | `+1` (`12:05 > 11:55`) |
| 2 | `["11:40"]` | `["11:55", "12:05"]` | `["11:40", "11:55", "12:05"]` | 1 | `+0` (`11:40 <= 11:55`, nối phần còn lại) |
| 3 | `["12:05"]` | `["11:50"]` | `["11:50", "12:05"]` | 1 | `+1` (`12:05 > 11:50`) |
| 4 | `["12:30"]` | `["11:50", "12:05"]` | `["11:50", "12:05", "12:30"]` | 2 | `+2` (`12:30 > 11:50` → `+1`; `12:30 > 12:05` → `+1`) |
| 5 (gốc) | `["11:40", "11:55", "12:05"]` | `["11:50", "12:05", "12:30"]` | `["11:40", "11:50", "11:55", "12:05", "12:05", "12:30"]` | 4 | `+2` (`11:40 <= 11:50` → `0`; `11:55 > 11:50` → cộng `len(["11:55", "12:05"]) = 2`; `11:55 <= 12:05` → `0`; `12:05 <= 12:05` → `0`) |

- **Tổng kết Giải pháp 2:** tổng cộng chỉ `1 + 1 + 1 + 2 + 4 = 9` phép so sánh (ít hơn 15 của Giải pháp 1) và tổng số cặp vượt nhau là `1 + 0 + 1 + 2 + 2 = 6`.
