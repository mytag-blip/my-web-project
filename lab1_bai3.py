# ============================================================
#  Lab 1 – Bài 3: Tối ưu thuật toán từ O(n²) xuống O(n)
#  Bài toán: Two Sum – Tìm 2 chỉ số i,j sao cho arr[i]+arr[j]==target
#  Trường: FPT Polytechnic
# ============================================================

import time
import random


# ----------------------------------------------------------
# Bước 1 – Phiên bản O(n²) — ban đầu
# ----------------------------------------------------------
def two_sum_quadratic(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):   # vòng trong chạy ~n lần với mỗi i
            if arr[i] + arr[j] == target:
                return (i, j)
    return None

# Độ phức tạp: O(n^2)
# Giải thích: có 2 vòng for lồng nhau, vòng ngoài chạy n lần,
#             vòng trong chạy trung bình n/2 lần → tổng ≈ n²/2 → O(n²).


# ----------------------------------------------------------
# Bước 2 – Phiên bản O(n) — dùng dict
# ----------------------------------------------------------
def two_sum_linear(arr, target):
    seen = {}   # key: giá trị đã duyệt qua, value: chỉ số của nó
    for i in range(len(arr)):
        complement = target - arr[i]   # số còn thiếu để đủ target
        if complement in seen:         # tra cứu dict → O(1)
            return (seen[complement], i)
        seen[arr[i]] = i               # lưu lại giá trị và chỉ số
    return None

# Độ phức tạp: O(n)
# Giải thích: chỉ dùng 1 vòng for duyệt n lần, mỗi lần tra cứu dict O(1),
#             nên tổng thời gian tỉ lệ tuyến tính với n.


# ----------------------------------------------------------
# Bước 3 – So sánh thời gian chạy
# ----------------------------------------------------------
def so_sanh_thoi_gian():
    print("=" * 50)
    print("  So sánh O(n²) vs O(n) — Bài toán Two Sum")
    print("=" * 50)

    # --- Test nhỏ: kiểm tra kết quả đúng không ---
    arr_test = [2, 7, 11, 15, 1, 8]
    target_test = 9
    kq1 = two_sum_quadratic(arr_test, target_test)
    kq2 = two_sum_linear(arr_test, target_test)
    print(f"\n[Kiểm tra] arr={arr_test}, target={target_test}")
    print(f"  O(n²) tìm được: chỉ số {kq1} → {arr_test[kq1[0]]}+{arr_test[kq1[1]]}={target_test}")
    print(f"  O(n)  tìm được: chỉ số {kq2} → {arr_test[kq2[0]]}+{arr_test[kq2[1]]}={target_test}")

    # --- Test lớn: đo thời gian ---
    print("\n[Đo thời gian với dữ liệu lớn]")

    # O(n) với n = 100,000
    n_lon = 100_000
    arr_lon = list(range(n_lon))
    random.shuffle(arr_lon)
    target_lon = arr_lon[123] + arr_lon[9876]

    t0 = time.perf_counter()
    two_sum_linear(arr_lon, target_lon)
    t1 = time.perf_counter()
    thoi_gian_on = t1 - t0
    print(f"  O(n)  — n={n_lon:,}:  {thoi_gian_on:.6f} giây ✅")

    # O(n²) với n = 5,000 (dùng n nhỏ hơn để tránh đợi quá lâu)
    n_nho = 5_000
    arr_nho = list(range(n_nho))
    random.shuffle(arr_nho)
    target_nho = arr_nho[100] + arr_nho[999]

    t0 = time.perf_counter()
    two_sum_quadratic(arr_nho, target_nho)
    t1 = time.perf_counter()
    thoi_gian_on2 = t1 - t0
    print(f"  O(n²) — n={n_nho:,}:   {thoi_gian_on2:.6f} giây ⚠️")

    print(f"\n  → O(n²) với n={n_nho:,} chậm hơn O(n) với n={n_lon:,}")
    print(f"  → Nếu cùng n={n_lon:,}: O(n²) ước tính chậm hơn ~{int((n_lon/n_nho)**2)}x!")
    print("=" * 50)

    return {
        'thoi_gian_on': round(thoi_gian_on * 1000, 4),   # đổi sang ms
        'thoi_gian_on2': round(thoi_gian_on2 * 1000, 4),
        'n_lon': n_lon,
        'n_nho': n_nho,
    }


if __name__ == '__main__':
    so_sanh_thoi_gian()