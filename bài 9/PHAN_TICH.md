# PHÂN TÍCH BÀI TẬP – IT301 SESSION 03 EX09

## 1. Phân tích Input / Output

### 1.1. Hàm `find_transaction(codes, target, index=0)`

**Input:**
- `codes`: List các chuỗi mã giao dịch (`list[str]`).
- `target`: Chuỗi mã giao dịch cần tìm (`str`).
- `index`: Vị trí bắt đầu tìm kiếm (`int`), mặc định bằng 0.

**Output:**
- Trả về `int` là vị trí xuất hiện đầu tiên của mã giao dịch sau khi chuẩn hóa.
- Trả về `-1` nếu không tìm thấy.

**Các trường hợp:**
- Mã viết thường hoặc thừa khoảng trắng: vẫn tìm được.
- Mã xuất hiện nhiều lần: trả về vị trí đầu tiên.
- Danh sách rỗng: trả về `-1`.
- Mã không tồn tại: trả về `-1`.
- Danh sách 600 phần tử: tìm được mã ở vị trí cuối cùng.

### 1.2. Hàm `count_matches(codes, target, index=0)`

**Input:**
- `codes`: List các chuỗi mã giao dịch (`list[str]`).
- `target`: Chuỗi mã cần đếm (`str`).
- `index`: Vị trí bắt đầu đếm (`int`), mặc định bằng 0.

**Output:**
- Trả về `int` là tổng số giao dịch có mã bằng `target` sau khi chuẩn hóa.

**Các trường hợp:**
- Mã xuất hiện nhiều lần: trả về tổng số lần xuất hiện.
- Mã không tồn tại: trả về `0`.
- Danh sách rỗng: trả về `0`.
- Mã viết thường hoặc thừa khoảng trắng: vẫn đếm chính xác.

### 1.3. Hàm `search_message(codes, target)`

**Input:**
- `codes`: List các chuỗi mã giao dịch (`list[str]`).
- `target`: Mã giao dịch cần tìm (`str`).

**Output:**
- Trả về `str` chứa thông báo kết quả tra cứu.

**Các trường hợp:**
- Tìm thấy một lần: thông báo vị trí dòng.
- Tìm thấy nhiều lần: thông báo vị trí đầu tiên và số lần trùng.
- Không tìm thấy: thông báo không tìm thấy giao dịch.
- Mã cần tìm trống: yêu cầu nhân viên nhập lại.
- Danh sách rỗng: thông báo không tìm thấy giao dịch.

---

## 2. Phân tích ba câu hỏi đệ quy (Lesson 01)

### 2.1. Hàm `find_transaction()`

**Câu 1: Trường hợp cơ sở là gì?**

Khi `index >= len(codes)`, nghĩa là đã duyệt hết danh sách nhưng chưa tìm thấy mã cần tìm.

Trả về `-1`.

**Câu 2: Phần ghép từ kết quả nhỏ hơn như thế nào?**

Nếu mã tại vị trí hiện tại bằng mã cần tìm sau khi chuẩn hóa thì trả về `index`.

Nếu không bằng, nhận kết quả từ lời gọi tiếp theo:

`find_transaction(codes, target, index + 1)`

**Câu 3: Mỗi lần gọi tiến về trường hợp cơ sở như thế nào?**

Mỗi lần gọi hàm, `index` tăng thêm 1. Vì vậy, hàm tiến dần đến cuối danh sách.

### 2.2. Hàm `count_matches()`

**Câu 1: Trường hợp cơ sở là gì?**

Khi `index >= len(codes)`, đã duyệt hết danh sách.

Trả về `0` vì không còn phần tử nào để đếm.

**Câu 2: Phần ghép từ kết quả nhỏ hơn như thế nào?**

- Nếu mã hiện tại trùng với mã cần tìm: cộng 1 vào kết quả của lời gọi tiếp theo.
- Nếu không trùng: giữ nguyên kết quả của lời gọi tiếp theo.

Công thức:

`1 + count_matches(codes, target, index + 1)`

hoặc:

`count_matches(codes, target, index + 1)`

**Câu 3: Mỗi lần gọi tiến về trường hợp cơ sở như thế nào?**

Mỗi lần gọi tăng `index` thêm 1 cho đến khi bằng hoặc vượt quá độ dài danh sách.

### 2.3. Hàm `search_message()`

Hàm này không cần đệ quy trực tiếp mà sử dụng hai hàm đệ quy đã xây dựng.

Các bước:
1. Chuẩn hóa mã cần tìm.
2. Kiểm tra mã có bị trống hay không.
3. Gọi `find_transaction()` để tìm vị trí đầu tiên.
4. Nếu không tìm thấy, trả về thông báo tương ứng.
5. Nếu tìm thấy, gọi `count_matches()` để kiểm tra số lần xuất hiện.
6. Tạo thông báo dựa trên kết quả.

---

## 3. So sánh hai cách đệ quy trên danh sách

### Cách 1: Cắt danh sách `codes[1:]`

Mỗi lần gọi đệ quy tạo một list mới chứa các phần tử còn lại.

Với danh sách có `n` phần tử:

- Lần 1 sao chép `n - 1` phần tử.
- Lần 2 sao chép `n - 2` phần tử.
- ...
- Lần cuối sao chép 1 phần tử.

Tổng số phần tử bị sao chép:

\[
(n-1)+(n-2)+...+1
\]

\[
=\frac{n(n-1)}{2}
\]

Độ phức tạp sao chép là O(n²).

### Cách 2: Truyền vị trí `index`

Mỗi lần gọi chỉ tăng `index` lên 1 và sử dụng lại list ban đầu.

Không tạo list mới nên số phần tử bị sao chép bằng 0.

Độ phức tạp thời gian là O(n).

### Bảng so sánh

| Tiêu chí | Cắt `codes[1:]` | Truyền `index` |
|---|---|---|
| Tạo list mới | Có | Không |
| Sửa list gốc | Không | Không |
| Sao chép phần tử | O(n²) | 0 |
| Thời gian tìm kiếm | O(n²) | O(n) |
| Bộ nhớ phụ | O(n²) tổng cấp phát | O(n) call stack |

Với 600 giao dịch:

\[
\frac{600 \times 599}{2}=179700
\]

Cách cắt list sao chép tổng cộng 179.700 phần tử.

Cách truyền `index` không sao chép phần tử nào.

**Kết luận:** Chọn cách truyền `index` vì tiết kiệm bộ nhớ, không tạo list mới và phù hợp với yêu cầu của nhóm hạ tầng.

---

## 4. Chạy tay `find_transaction(["A", "B", "C"], "C")`

Danh sách ban đầu:

`codes = ["A", "B", "C"]`

`target = "C"`

| Lần gọi | index | Mã hiện tại | Kết quả |
|---|---:|---|---|
| 1 | 0 | A | Không khớp, gọi tiếp |
| 2 | 1 | B | Không khớp, gọi tiếp |
| 3 | 2 | C | Khớp, trả về 2 |

**Quá trình quay lui:**

- Tại `index = 2`: trả về `2`.
- Tại `index = 1`: nhận kết quả `2`.
- Tại `index = 0`: nhận kết quả `2`.

Kết quả cuối cùng:

`find_transaction(["A", "B", "C"], "C") == 2`

Lưu ý: Khi tìm thấy mã, hàm trả về ngay vị trí hiện tại mà không cần duyệt các phần tử phía sau.

---

## 5. Call Stack và giới hạn đệ quy (Lesson 03)

### 5.1. Call Stack khi tìm mã ở dòng 600

Với danh sách 600 giao dịch, mã cần tìm nằm ở vị trí 599 (dòng 600).

Khi gọi `find_transaction()`, các lời gọi được xếp chồng lên nhau:

```text
find_transaction(index=0)
    |
find_transaction(index=1)
    |
find_transaction(index=2)
    |
   ...
    |
find_transaction(index=597)
    |
find_transaction(index=598)
    |
find_transaction(index=599)  <-- Tìm thấy
```

Lúc sâu nhất có 600 lời gọi hàm `find_transaction()` đang hoạt động.

Sau khi tìm thấy, các lời gọi lần lượt kết thúc và trả kết quả về lời gọi trước đó.

Đối với `count_matches()`, hàm tiếp tục đến trường hợp cơ sở tại `index = 600`, sau đó cộng kết quả khi quay lui.

### 5.2. Nếu có 5.000 giao dịch thì chuyện gì xảy ra?

Python có giới hạn độ sâu đệ quy mặc định thường khoảng 1.000 lời gọi.

Nếu danh sách có 5.000 giao dịch, hàm có thể vượt quá giới hạn này và phát sinh lỗi:

`RecursionError: maximum recursion depth exceeded`

**Đề xuất xử lý:**

- Với dữ liệu nhỏ, có thể sử dụng đệ quy theo yêu cầu bài học.
- Với dữ liệu lớn, nên chuyển sang vòng lặp `for` hoặc `while` để tránh giới hạn Call Stack.
- Không nên tùy tiện tăng giới hạn đệ quy bằng `sys.setrecursionlimit()` vì có nguy cơ tràn ngăn xếp hệ thống.

**Kết luận:** Đệ quy phù hợp để học tập và xử lý danh sách nhỏ. Trong hệ thống thực tế có thể có hàng nghìn hoặc hàng triệu giao dịch, nên ưu tiên giải pháp lặp.

---

## 6. Bộ dữ liệu thử

Danh sách giao dịch ban đầu:

```python
codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
```

### Bảng kiểm thử

| STT | Input target | Kết quả mong đợi | Kết quả chạy thực tế |
|---|---|---|---|
| 1 | `"MM2403"` | Tìm thấy ở dòng 3 | Tìm thấy ở dòng 3 |
| 2 | `"mm2405 "` | Tìm thấy ở dòng 5 | Tìm thấy ở dòng 5 |
| 3 | `"MM2402"` | Tìm thấy ở dòng 2, xuất hiện 2 lần | Tìm thấy ở dòng 2, xuất hiện 2 lần |
| 4 | `"MM9999"` | Không tìm thấy giao dịch | Không tìm thấy giao dịch |
| 5 | `"MM2401"` với `codes=[]` | Không tìm thấy giao dịch | Không tìm thấy giao dịch |
| 6 | `"   "` | Mã giao dịch trống | Mã giao dịch trống |
| 7 | `"MM00599"` với 600 phần tử | Trả về vị trí 599 | Trả về vị trí 599 |

### Kiểm tra kết quả

Các trường hợp trên bao phủ đầy đủ 5 bẫy:

- Bẫy 1: Chuẩn hóa chữ thường và khoảng trắng.
- Bẫy 2: Phát hiện mã trùng và trả về vị trí đầu tiên.
- Bẫy 3: Xử lý danh sách rỗng.
- Bẫy 4: Xử lý mã tìm kiếm trống.
- Bẫy 5: Tìm kiếm danh sách 600 giao dịch mà không cắt list.

---

## 7. Phân tích độ phức tạp Big-O

Gọi `n` là số giao dịch trong danh sách.

### 7.1. `find_transaction()`

- Mỗi phần tử được kiểm tra tối đa một lần.
- Trường hợp xấu nhất phải duyệt toàn bộ danh sách.
- Mỗi lần gọi đệ quy sử dụng thêm một Stack Frame.

Thời gian: O(n).

Bộ nhớ phụ: O(n) do Call Stack.

### 7.2. `count_matches()`

- Duyệt toàn bộ danh sách để đếm số lần xuất hiện.
- Mỗi lần gọi tạo một Stack Frame.

Thời gian: O(n).

Bộ nhớ phụ: O(n) do Call Stack.

### 7.3. `search_message()`

Hàm này gọi lần lượt hai hàm đệ quy:

- `find_transaction()`: tìm vị trí đầu tiên.
- `count_matches()`: đếm số lần xuất hiện nếu tìm thấy.

Trường hợp xấu nhất khi mã nằm ở phần tử cuối:

- `find_transaction()` có n lời gọi.
- `count_matches()` có n + 1 lời gọi, tính cả trường hợp cơ sở.
- `search_message()` có 1 lời gọi.

Tổng cộng:

\[
n+(n+1)+1=2n+2
\]

Tuy nhiên, hai quá trình đệ quy chạy lần lượt, không đồng thời giữ cả hai Call Stack.

Thời gian: O(n).

Bộ nhớ phụ: O(n).

### Bảng tổng hợp

| Hàm | Big-O thời gian | Big-O bộ nhớ phụ |
|---|---|---|
| `find_transaction()` | O(n) | O(n) |
| `count_matches()` | O(n) | O(n) |
| `search_message()` | O(n) | O(n) |

**Kết luận chung:**

Giải pháp sử dụng đệ quy theo vị trí `index` đáp ứng yêu cầu nghiệp vụ, không thay đổi danh sách đầu vào, không tạo list mới và có độ phức tạp thời gian O(n).

Đây là giải pháp phù hợp với phạm vi bài tập và giới hạn dữ liệu 600 giao dịch.