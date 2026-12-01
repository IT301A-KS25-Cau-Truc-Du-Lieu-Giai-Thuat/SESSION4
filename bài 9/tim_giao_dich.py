"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Tìm vị trí giao dịch đầu tiên từ index trở đi."""
    # Trường hợp cơ sở: đã duyệt hết danh sách.
    if index >= len(codes):
        return -1

    # Chuẩn hóa mã cần tìm và mã giao dịch hiện tại.
    normalized_target = normalize(target)
    normalized_code = normalize(codes[index])

    # Nếu tìm thấy, trả về vị trí hiện tại.
    if normalized_code == normalized_target:
        return index

    # Phần đệ quy: chuyển sang vị trí tiếp theo.
    return find_transaction(codes, normalized_target, index + 1)


def count_matches(codes, target, index=0):
    """Đếm số giao dịch trùng mã từ index trở đi."""
    # Trường hợp cơ sở: đã duyệt hết danh sách.
    if index >= len(codes):
        return 0

    # Chuẩn hóa và kiểm tra mã hiện tại.
    normalized_target = normalize(target)
    normalized_code = normalize(codes[index])

    # Phần ghép: cộng kết quả hiện tại với phần còn lại.
    if normalized_code == normalized_target:
        return 1 + count_matches(codes, normalized_target, index + 1)

    return count_matches(codes, normalized_target, index + 1)


def search_message(codes, target):
    """Tạo thông báo kết quả tra cứu cho nhân viên tổng đài."""
    normalized_target = normalize(target)

    # Kiểm tra mã tìm kiếm trống.
    if not normalized_target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    # Tìm vị trí xuất hiện đầu tiên.
    index = find_transaction(codes, normalized_target)

    # Không tìm thấy giao dịch.
    if index == -1:
        return f"Không tìm thấy giao dịch {normalized_target}."

    # Kiểm tra số lần xuất hiện để phát hiện mã trùng.
    total_matches = count_matches(codes, normalized_target)

    # Có nhiều hơn một giao dịch cùng mã.
    if total_matches > 1:
        return (
            f"Tìm thấy {normalized_target} ở dòng {index + 1} "
            f"(mã xuất hiện {total_matches} lần, cần kiểm tra trùng)."
        )

    # Chỉ tìm thấy một giao dịch.
    return f"Tìm thấy {normalized_target} ở dòng {index + 1}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))