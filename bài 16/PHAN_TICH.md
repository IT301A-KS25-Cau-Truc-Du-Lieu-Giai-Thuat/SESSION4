# PHÂN TÍCH BÀI 16 – ĐẾM SỐ CÁCH CHỌN Ô QUÀ

## 1. Mô tả bài toán

Trò chơi có `n` ô quà. Người chơi cần chọn `k` ô khác nhau, không phân biệt thứ tự.

Bài toán yêu cầu tính số cách chọn `k` ô trong `n` ô, sử dụng hai thuật toán khác nhau.

Công thức tổ hợp:

\[
C(n,k)=\frac{n!}{k!(n-k)!}
\]

Trong bài này, không sử dụng `math.comb()`, `math.factorial()` hoặc phép tính số thực.

### Các trường hợp đặc biệt

- Nếu `k < 0` hoặc `k > n`: kết quả bằng 0.
- Nếu `k = 0` hoặc `k = n`: kết quả bằng 1.
- Nếu dữ liệu trò chơi có `n <= 0` hoặc `k <= 0`: thông báo dữ liệu không hợp lệ.
- Nếu `k > n`: thông báo không đủ ô để chọn.

---

## 2. Giải pháp 1 – Đệ quy có ghi nhớ (Memoization)

### Ý tưởng

Sử dụng công thức Pascal:

\[
C(n,k)=C(n-1,k-1)+C(n-1,k)
\]

Trong đó:

- `C(n-1, k-1)`: Số cách chọn ô hiện tại.
- `C(n-1, k)`: Số cách không chọn ô hiện tại.

Điều kiện dừng:

\[
C(n,0)=1
\]

\[
C(n,n)=1
\]

Sử dụng `lru_cache` để lưu kết quả những bài toán con đã tính. Khi gặp lại bài toán cũ, chương trình lấy kết quả từ bộ nhớ đệm thay vì tính lại.

Ngoài ra, sử dụng:

```python
k = min(k, n - k)
```

Vì:

\[
C(n,k)=C(n,n-k)
\]

Việc này giúp giảm số bài toán con cần tính.

### Minh họa với C(5, 2)

Ta có:

\[
C(5,2)=C(4,1)+C(4,2)
\]

Tiếp tục phân tích:

\[
C(4,1)=C(3,0)+C(3,1)
\]

\[
C(4,2)=C(3,1)+C(3,2)
\]

Các bài toán con `C(3,1)` và `C(2,1)` được gọi lại nhiều lần. Nhờ `lru_cache`, chương trình chỉ cần tính mới mỗi trạng thái một lần.

Kết quả:

\[
C(5,2)=10
\]

Với ví dụ này, thuật toán có 11 trạng thái được tính mới và 2 lần lấy kết quả từ cache.

### Đánh giá

- Độ phức tạp thời gian: O(n × k).
- Bộ nhớ cho cache: O(n × k).
- Bộ nhớ ngăn xếp đệ quy: O(n).
- Ưu điểm: Cách triển khai gần với công thức toán học, tránh tính lại bài toán con.
- Nhược điểm: Tốn bộ nhớ cho cache và có nguy cơ vượt giới hạn đệ quy nếu dữ liệu quá lớn.

---

## 3. Giải pháp 2 – Quy hoạch động (Dynamic Programming)

### Ý tưởng

Sử dụng quy hoạch động để tính kết quả từ nhỏ đến lớn.

Tạo mảng một chiều:

```python
dp = [0] * (k + 1)
dp[0] = 1
```

Trong đó:

- `dp[j]` lưu số cách chọn `j` ô sau mỗi lượt tính.
- Ban đầu chỉ có một cách chọn 0 ô.

Áp dụng công thức:

\[
dp[j]=dp[j]+dp[j-1]
\]

Duyệt `j` theo thứ tự giảm dần để không ghi đè kết quả của lượt tính trước.

### Minh họa với C(5, 2)

Ban đầu:

```text
dp = [1, 0, 0]
```

Sau mỗi lượt cập nhật:

| Số ô đã xét | dp[0] | dp[1] | dp[2] |
|---|---:|---:|---:|
| Ban đầu | 1 | 0 | 0 |
| 1 | 1 | 1 | 0 |
| 2 | 1 | 2 | 1 |
| 3 | 1 | 3 | 3 |
| 4 | 1 | 4 | 6 |
| 5 | 1 | 5 | 10 |

Kết quả cuối cùng:

\[
C(5,2)=dp[2]=10
\]

### Đánh giá

- Độ phức tạp thời gian: O(n × k).
- Bộ nhớ phụ: O(k).
- Ưu điểm: Không sử dụng đệ quy, tiết kiệm bộ nhớ và không lo tràn ngăn xếp đệ quy.
- Nhược điểm: Cần xây dựng và cập nhật mảng quy hoạch động.

---

## 4. So sánh hai giải pháp

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thuật toán | Đệ quy có ghi nhớ | Quy hoạch động |
| Công thức | Pascal | Pascal |
| Thời gian | O(n × k) | O(n × k) |
| Bộ nhớ phụ | O(n × k) | O(k) |
| Sử dụng đệ quy | Có | Không |
| Nguy cơ tràn ngăn xếp | Có | Không |
| Khả năng xử lý dữ liệu lớn | Tốt với cache | Tốt hơn về bộ nhớ |

**Nhận xét:** Cả hai giải pháp đều cho kết quả chính xác. Tuy nhiên, giải pháp 2 phù hợp hơn để sử dụng trong hàm `prize_message` vì không cần đệ quy và tiết kiệm bộ nhớ hơn.

---

## 5. Kiểm thử và đo thời gian thực thi

Sử dụng thư viện `timeit` để đo thời gian thực thi của hai giải pháp.

Các trường hợp kiểm thử:

| n | k |
|---:|---:|
| 16 | 8 |
| 18 | 9 |
| 20 | 10 |
| 22 | 11 |

### Số trạng thái của giải pháp 1

Số trạng thái được tính mới và số lần truy xuất cache khi chạy thuật toán với từng bộ dữ liệu:

| n | k | Cache misses | Cache hits |
|---:|---:|---:|---:|
| 16 | 8 | 80 | 49 |
| 18 | 9 | 99 | 64 |
| 20 | 10 | 120 | 81 |
| 22 | 11 | 143 | 100 |

`Cache misses` là số trạng thái thực sự được tính mới. `Cache hits` là số lần lấy lại kết quả đã lưu.

### Đo thời gian thực thi

Kết quả tham khảo trong môi trường Python 3.13.5, chạy 1.000 lần cho mỗi trường hợp:

| n | k | Giải pháp 1 (µs/lần) | Giải pháp 2 (µs/lần) |
|---:|---:|---:|---:|
| 16 | 8 | 52.747 | 7.755 |
| 18 | 9 | 38.611 | 7.548 |
| 20 | 10 | 46.859 | 7.998 |
| 22 | 11 | 58.331 | 9.664 |

*Lưu ý: Đây là số liệu đo trong môi trường thực thi tham khảo, không phải kết quả đo trên máy tính cá nhân. Thời gian thực tế có thể khác nhau tùy cấu hình máy và phiên bản Python.*

---

## 6. Kiểm thử dữ liệu lớn

Kiểm tra khả năng xử lý các trường hợp có số lượng ô lớn:

| Trường hợp | Kết quả |
|---|---|
| C(40, 20) | 137846528820 |
| C(60, 30) | 118264581564861424 |
| C(300, 150) | 93759702772827452793193754439064084879232655700081358920472352712975170021839591675861424 |

Kết quả C(300, 150) là số nguyên chính xác có 89 chữ số.

Giải pháp quy hoạch động xử lý trường hợp này mà không cần sử dụng số thực hoặc thư viện tính tổ hợp có sẵn.

---

## 7. Kết luận

Qua bài tập, em đã triển khai hai phương pháp giải quyết bài toán tổ hợp:

1. Đệ quy kết hợp ghi nhớ bằng `lru_cache`.
2. Quy hoạch động bằng mảng một chiều.

Cả hai phương pháp đều sử dụng công thức Pascal và cho kết quả giống nhau.

Qua việc so sánh, giải pháp quy hoạch động có ưu thế về bộ nhớ và không gặp giới hạn độ sâu đệ quy. Vì vậy, em lựa chọn giải pháp 2 để sử dụng trong hàm `prize_message`.

Bài tập giúp em hiểu rõ hơn về đệ quy, ghi nhớ kết quả, quy hoạch động và cách phân tích độ phức tạp thuật toán.