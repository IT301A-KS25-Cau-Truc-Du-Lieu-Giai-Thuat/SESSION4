
"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""

from functools import lru_cache


def choose_count_v1(n, k):
    """
    Giải pháp 1: Đệ quy có ghi nhớ bằng lru_cache.
    Thời gian: O(n * k).
    Bộ nhớ phụ: O(n * k) cho cache và O(n) cho call stack.
    """

    # Kiểm tra k nằm ngoài khoảng hợp lệ.
    if k < 0 or k > n:
        return 0

    # Chọn ít phần tử hơn để giảm số bài toán con.
    k = min(k, n - k)

    @lru_cache(maxsize=None)
    def calculate(n, k):
        # Trường hợp cơ sở: chọn 0 ô hoặc chọn hết n ô.
        if k == 0 or k == n:
            return 1

        # Công thức đệ quy: chọn ô cuối hoặc không chọn ô cuối.
        return calculate(n - 1, k - 1) + calculate(n - 1, k)

    return calculate(n, k)


def choose_count_v2(n, k):
    """
    Giải pháp 2: Quy hoạch động bằng mảng một chiều.
    Thời gian: O(n * k).
    Bộ nhớ phụ: O(k).
    """

    # Kiểm tra k nằm ngoài khoảng hợp lệ.
    if k < 0 or k > n:
        return 0

    # Chọn ít phần tử hơn để giảm kích thước bảng.
    k = min(k, n - k)

    # Trường hợp cơ sở: chỉ có một cách chọn 0 ô.
    dp = [0] * (k + 1)
    dp[0] = 1

    # Tính số cách chọn cho từng số ô từ 1 đến n.
    for i in range(1, n + 1):

        # Duyệt ngược để không ghi đè dữ liệu của lượt trước.
        for j in range(min(i, k), 0, -1):
            dp[j] = dp[j] + dp[j - 1]

    return dp[k]


@lru_cache(maxsize=None)
def prize_message(n, k):
    """
    Tạo thông báo cho trò chơi, sử dụng giải pháp quy hoạch động.
    Thời gian: O(n * k).
    Bộ nhớ phụ: O(k), không tính bộ nhớ lưu kết quả cache.
    """

    # Kiểm tra dữ liệu trò chơi không hợp lệ.
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."

    # Kiểm tra số ô cần chọn vượt quá số ô hiện có.
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    # Tính số cách chọn bằng giải pháp quy hoạch động.
    total = choose_count_v2(n, k)

    return f"Có {total} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
