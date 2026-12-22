# Phân Tích Lỗi - Flash Sale (`insert_sorted`)

## 1. Chạy tay mã hiện tại khi thêm `89` vào `[49, 79, 99, 99, 149]`

- Sau lệnh `board.append(89)`: `board = [49, 79, 99, 99, 149, 89]` (độ dài `6`).
- Khởi tạo: `j = len(board) - 2 = 4`.

| Bước | `j` | Điều kiện `j > 0 and board[j] >= 89` | Hành động dịch ô | `j` sau bước | Trạng thái `board` |
| :---: | :---: | :--- | :--- | :---: | :--- |
| 1 | `4` | `4 > 0` (Đúng) và `149 >= 89` (Đúng) | `board[5] = board[4]` (`149`) | `3` | `[49, 79, 99, 99, 149, 149]` |
| 2 | `3` | `3 > 0` (Đúng) và `99 >= 89` (Đúng) | `board[4] = board[3]` (`99`) | `2` | `[49, 79, 99, 99, 99, 149]` |
| 3 | `2` | `2 > 0` (Đúng) và `99 >= 89` (Đúng) | `board[3] = board[2]` (`99`) | `1` | `[49, 79, 99, 99, 99, 149]` |
| 4 | `1` | `1 > 0` (Đúng) và `79 >= 89` (Sai) | Dừng vòng lặp | `1` | `[49, 79, 99, 99, 99, 149]` |

- **Ô được đặt giá mới:** `board[j + 1] = board[2] = 89` $\rightarrow$ `board = [49, 79, 89, 99, 99, 149]`.
- **Giá trị trả về:** `return j` $\rightarrow$ trả về **`1`** (sai, bị lệch 1 ô so với vị trí thực tế là `2`).

---

## 2. Chạy tay khi thêm `29` (rẻ nhất sàn)

Sau hai lượt thêm `89` và `99`, bảng hiện tại là `[49, 79, 89, 99, 99, 99, 149]`.
- Sau `board.append(29)`: `board = [49, 79, 89, 99, 99, 99, 149, 29]`, khởi tạo `j = 6`.
- Vòng lặp lần lượt kiểm tra và dịch các phần tử từ `j = 6` (`149`), `j = 5` (`99`), `j = 4` (`99`), `j = 3` (`99`), `j = 2` (`89`), `j = 1` (`79`) sang phải một ô.
- Khi `j` giảm xuống `0`, điều kiện `j > 0` (`0 > 0`) trả về **Sai**, nên **vòng dịch dừng ngay tại `j = 0`**.
- **Vì sao `29` không lên được ô `0`?** Vì điều kiện `j > 0` chặn không cho vòng lặp xét phần tử ở chỉ số `0` (`board[0] = 49`). Do `49` không được dịch sang ô `1`, lệnh `board[j + 1] = price` ghi `29` vào `board[1]`. Kết quả bảng bị sai thứ tự thành `[49, 29, 79, 89, 99, 99, 99, 149]`.

---

## 3. Thêm `99` khi bảng đã có hai món `99`

Xét bảng `[49, 79, 89, 99, 99, 149]` khi thêm `99`:
- **Vị trí món mới bị đặt trong mã hiện tại:** Sau khi dịch `149` (ô 5), vòng lặp tiếp tục dịch cả `board[4] = 99` và `board[3] = 99` sang phải rồi dừng ở `j = 2` (`89`). Món `99` mới bị đặt vào **`board[3]` (vị trí `3`)** — đứng **trước** hai món `99` cũ (và hàm còn trả về `j = 2`).
- **Vị trí đúng theo quy tắc của đề:** Món mới phải đứng **sau** mọi món cùng giá đã có, tức là phải nằm ở **vị trí `5`** (sau hai món `99` ở vị trí `3` và `4`).
- **Dòng gây khác biệt:** Dòng `while j > 0 and board[j] >= price:` — cụ thể là phép so sánh `>=` đã dịch luôn cả các phần tử có giá bằng `price` thay vì chỉ dịch phần tử lớn hơn (`>`).

---

## 4. Dòng làm vị trí trả về sai và lý do bảng trống trả về `-1`

- **Dòng gây lỗi:** `return j` ở cuối hàm.
- **Lý do:** Giá mới được đặt vào `board[j + 1]`, nên chỉ số thực sự của món mới sau khi chèn là `j + 1`, không phải `j`.
- **Vì sao bảng trống trả về `-1`?** Khi `board = []`, sau lệnh `board.append(59)` thì `len(board) == 1`, suy ra `j = 1 - 2 = -1`. Vòng `while` không chạy vì `j > 0` sai. Món mới vẫn được đặt đúng vào `board[-1 + 1] = board[0]`, nhưng hàm lại `return j` nên trả về `-1`.

---

## 5. Tổng số lỗi và dữ liệu nhỏ nhất làm lộ từng lỗi

Có tất cả **3 lỗi** trong hàm `insert_sorted`:

1. **Lỗi 1 — Sai điều kiện biên vòng lặp (`j > 0` thay vì `j >= 0`):** Không xét phần tử đầu tiên `board[0]`, khiến món rẻ nhất bị kẹt ở vị trí `1`.
   - *Dữ liệu nhỏ nhất làm lộ lỗi:* `board = [10]`, `price = 5` (kết quả sai ra `[10, 5]` thay vì `[5, 10]`).
2. **Lỗi 2 — Sai điều kiện so sánh (`board[j] >= price` thay vì `board[j] > price`):** Dịch cả món cùng giá, làm món mới chen lên trước món cũ cùng giá.
   - *Dữ liệu nhỏ nhất làm lộ lỗi:*
     - Xét riêng lỗi này (sau khi đã sửa `j >= 0`): `board = [10]`, `price = 10` (món mới bị chèn vào vị trí `0` thay vì `1`).
     - Trên mã nguồn gốc (khi chưa sửa `j > 0`): `board = [5, 10]`, `price = 10` (món mới bị chèn vào vị trí `1` thay vì `2`).
3. **Lỗi 3 — Sai giá trị trả về (`return j` thay vì `return j + 1`):** Chỉ số trả về luôn nhỏ hơn vị trí thực tế 1 đơn vị.
   - *Dữ liệu nhỏ nhất làm lộ lỗi:* `board = []`, `price = 59` (món mới nằm ở vị trí `0` nhưng hàm trả về `-1`).

---

## 6. Số phép so sánh sau khi sửa (bảng có `n` món)

Xét số lần so sánh giá trị `board[j] > price` khi chèn một món vào bảng đã có $n$ món:

- **Trường hợp bảng rỗng ($n = 0$):** Tốn **0 phép so sánh** giá trị (vì `j = -1`, điều kiện `j >= 0` sai ngay từ đầu).
- **Với $n \ge 1$:**
  - **Ít nhất:** **1 phép so sánh**. Xảy ra khi `price >= board[n - 1]` (món mới có giá đắt nhất hoặc bằng món đắt nhất hiện tại), vòng lặp kiểm tra `board[n - 1] > price` thấy sai và dừng ngay.
  - **Nhiều nhất:** **$n$ phép so sánh**. Xảy ra khi `price < board[0]` (món mới rẻ hơn tất cả các món hiện có), vòng lặp phải so sánh và dịch toàn bộ $n$ phần tử từ `n - 1` về `0` cho đến khi `j = -1`.

---

## 7. Lợi ích của chèn một lượt so với gọi lại Insertion sort cho cả bảng

Khi bảng đã có sẵn $n$ phần tử tăng dần và ta thêm 1 phần tử mới vào cuối (tổng $n + 1$ phần tử):
- **Chèn một lượt (`insert_sorted`):** Chỉ xử lý đúng phần tử mới ở cuối bảng $\rightarrow$ tốn từ **$1$ đến $n$ phép so sánh** (tốt nhất $O(1)$, xấu nhất $O(n)$).
- **Gọi lại Insertion sort cho cả bảng:** Thuật toán vẫn phải duyệt qua $n - 1$ phần tử đã xếp sẵn (từ chỉ số `1` đến `n - 1`), mỗi phần tử tốn 1 phép so sánh để xác nhận không cần dịch, rồi mới chèn phần tử cuối $\rightarrow$ tốn từ **$n$ đến $2n - 1$ phép so sánh** (luôn ít nhất $O(n)$).
- **Lợi ích:** Chèn một lượt **tiết kiệm được đúng $n - 1$ phép so sánh thừa**. Đặc biệt khi thêm món có giá cao nhất hoặc gần cuối bảng, thời gian chạy giảm từ $O(n)$ xuống $O(1)$.

---

## 8. Năm bộ dữ liệu thử và kết quả chạy thực tế

| STT | Tình huống | Bảng ban đầu | Giá thêm | Vị trí mong đợi | Bảng mong đợi | Kết quả chạy thực tế | Đánh giá |
| :-: | :--- | :--- | :-: | :-: | :--- | :--- | :-: |
| 1 | Bảng trống | `[]` | `59` | `0` | `[59]` | Vị trí `0`, `[59]` | Đạt |
| 2 | Giá rẻ nhất | `[49, 79, 89, 99, 99, 99, 149]` | `29` | `0` | `[29, 49, 79, 89, 99, 99, 99, 149]` | Vị trí `0`, `[29, 49, 79, 89, 99, 99, 99, 149]` | Đạt |
| 3 | Giá đắt nhất | `[29, 49, 79, 89, 99, 99, 99, 149]` | `199` | `8` | `[29, 49, 79, 89, 99, 99, 99, 149, 199]` | Vị trí `8`, `[29, 49, 79, 89, 99, 99, 99, 149, 199]` | Đạt |
| 4 | Giá trùng | `[49, 79, 89, 99, 99, 149]` | `99` | `5` | `[49, 79, 89, 99, 99, 99, 149]` | Vị trí `5`, `[49, 79, 89, 99, 99, 99, 149]` | Đạt |
| 5 | Giá ở giữa | `[49, 79, 99, 99, 149]` | `89` | `2` | `[49, 79, 89, 99, 99, 149]` | Vị trí `2`, `[49, 79, 89, 99, 99, 149]` | Đạt |
