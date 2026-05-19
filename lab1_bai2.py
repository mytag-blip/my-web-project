# ============================================================
#  Lab 1 – Bài 2: Phân tích độ phức tạp (Snippet 5 → 8)
#  Trường: FPT Polytechnic
# ============================================================

# ----------------------------------------------------------
# Snippet 5 – Vòng for với range(i)
# ----------------------------------------------------------
def snippet_5(n):
    total = 0
    for i in range(n):
        for j in range(i):   # vòng trong chạy 0,1,2,...,n-1 lần
            total += 1
    return total

# Độ phức tạp: O(n^2)
# Giải thích: tổng số lần lặp = 0+1+2+...+(n-1) = n*(n-1)/2 ≈ n²/2,
#             bỏ hằng số → O(n²).


# ----------------------------------------------------------
# Snippet 6 – Vòng while + for
# ----------------------------------------------------------
def snippet_6(n):
    k = 1
    total = 0
    while k < n:             # while lặp log2(n) lần (k nhân đôi mỗi lần)
        for i in range(n):   # for chạy n lần mỗi vòng while
            total += 1
        k = k * 2
    return total

# Độ phức tạp: O(n log n)
# Giải thích: vòng while lặp log2(n) lần vì k nhân đôi mỗi bước,
#             mỗi lần while vòng for bên trong chạy n lần → tổng n × log2(n).


# ----------------------------------------------------------
# Snippet 7 – Duyệt list + toán tử in (list)  ← CHẬM
# ----------------------------------------------------------
def snippet_7(arr):
    count = 0
    for x in arr:
        if x in arr:   # x in list → duyệt toàn bộ list → O(n)
            count += 1
    return count

# Độ phức tạp: O(n^2)
# Giải thích: vòng for chạy n lần, mỗi lần phép "x in arr" phải duyệt
#             cả list tốn O(n) → tổng n × n = n² bước.


# ----------------------------------------------------------
# Snippet 8 – Dùng set để tối ưu phép in  ← NHANH HƠN
# ----------------------------------------------------------
def snippet_8(arr):
    s = set(arr)       # tạo set tốn O(n), tra cứu trong set là O(1)
    count = 0
    for x in arr:
        if x in s:     # x in set → O(1) trung bình
            count += 1
    return count

# Độ phức tạp: O(n)
# Giải thích: tạo set tốn O(n), vòng for chạy n lần nhưng mỗi lần
#             kiểm tra "x in s" chỉ tốn O(1) → tổng O(n) + n×O(1) = O(n).


# ----------------------------------------------------------
# Test chạy thử
# ----------------------------------------------------------
if __name__ == '__main__':
    import time

    print("=" * 45)
    print("  Kết quả chạy thử Bài 2")
    print("=" * 45)

    print(f"Snippet 5(6)   = {snippet_5(6)}  (0+1+2+3+4+5) → O(n²)")
    print(f"Snippet 6(8)   = {snippet_6(8)}  (while×for)   → O(n log n)")

    arr_nho = list(range(100))
    print(f"Snippet 7(100) = {snippet_7(arr_nho)} → O(n²)")
    print(f"Snippet 8(100) = {snippet_8(arr_nho)} → O(n)")

    # So sánh tốc độ snippet 7 vs 8
    arr_lon = list(range(5000))
    print("\n--- So sánh tốc độ Snippet 7 vs 8 (n=5000) ---")

    t0 = time.perf_counter()
    snippet_7(arr_lon)
    t1 = time.perf_counter()
    print(f"Snippet 7 (O(n²)): {t1 - t0:.4f} giây")

    t0 = time.perf_counter()
    snippet_8(arr_lon)
    t1 = time.perf_counter()
    print(f"Snippet 8 (O(n)) : {t1 - t0:.4f} giây  ← Nhanh hơn nhiều!")
    print("=" * 45)