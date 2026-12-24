"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""


def count_overtakes_v1(arrivals):
    """Giải pháp 1: Vét cạn duyệt mọi cặp (i < j) và đếm số cặp có arrivals[i] > arrivals[j].

    Ý tưởng: với mỗi chuyến i xuất bến trước, so sánh giờ đến với mọi chuyến j xuất bến sau;
    nếu chuyến i đến muộn hơn hẳn chuyến j (arrivals[i] > arrivals[j]) thì tăng bộ đếm.
    Không sửa `arrivals`.
    Độ phức tạp: thời gian O(n^2) trong mọi trường hợp, bộ nhớ phụ O(1).
    """
    n = len(arrivals)
    overtakes = 0
    for i in range(n - 1):
        arrival_i = arrivals[i]
        for j in range(i + 1, n):
            if arrival_i > arrivals[j]:
                overtakes += 1
    return overtakes


def _merge_sort_and_count(items):
    """Hàm phụ đệ quy: sắp xếp tăng dần `items` bằng Merge Sort và trả về (list_da_xep, so_cap_vuot)."""
    n = len(items)
    if n <= 1:
        return list(items), 0

    mid = n // 2
    left_sorted, left_count = _merge_sort_and_count(items[:mid])
    right_sorted, right_count = _merge_sort_and_count(items[mid:])

    merged = []
    cross_count = 0
    i = 0
    j = 0
    left_len = len(left_sorted)
    right_len = len(right_sorted)

    while i < left_len and j < right_len:
        if left_sorted[i] <= right_sorted[j]:
            merged.append(left_sorted[i])
            i += 1
        else:
            # Mọi phần tử từ left_sorted[i] trở về cuối đều lớn hơn hẳn right_sorted[j]
            merged.append(right_sorted[j])
            cross_count += left_len - i
            j += 1

    if i < left_len:
        merged.extend(left_sorted[i:])
    if j < right_len:
        merged.extend(right_sorted[j:])

    return merged, left_count + right_count + cross_count


def count_overtakes_v2(arrivals):
    """Giải pháp 2: Chia để trị dựa trên Merge Sort (đếm nghịch thế trong bước trộn).

    Ý tưởng: chia danh sách thành hai nửa, đệ quy sắp xếp và đếm trong từng nửa; khi trộn
    hai nửa đã tăng dần, mỗi lần phần tử bên phải nhỏ hơn hẳn phần tử hiện tại bên trái thì
    tất cả các phần tử còn lại bên trái đều tạo thành cặp vượt nhau với nó.
    Không sửa `arrivals`.
    Độ phức tạp: thời gian O(n log n) trong mọi trường hợp, bộ nhớ phụ O(n).
    """
    _, overtakes = _merge_sort_and_count(arrivals)
    return overtakes


def overtake_report(arrivals):
    """Dòng báo cáo cho list giờ đến theo thứ tự xuất bến, dùng giải pháp 2 (Merge Sort).

    Kiểm tra theo thứ tự: danh sách rỗng -> không có cặp vượt nhau -> thống kê số cặp vượt.
    Độ phức tạp: thời gian O(n log n), bộ nhớ phụ O(n).
    """
    if not arrivals:
        return "Không có chuyến"

    overtakes = count_overtakes_v2(arrivals)
    if overtakes == 0:
        return "Không có cặp chuyến nào vượt nhau"

    n = len(arrivals)
    total_pairs = n * (n - 1) // 2
    return f"Số cặp chuyến vượt nhau: {overtakes} trên {total_pairs} cặp"


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
