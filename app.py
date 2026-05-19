# ============================================================
#  app.py – Web Flask tích hợp Lab 1 (Bài 1 + 2 + 3)
#  Chạy: python app.py
#  Mở trình duyệt: http://localhost:5000
# ============================================================

from flask import Flask, render_template, jsonify
import time, random, sys, os

# Import 3 file bài lab
sys.path.insert(0, os.path.dirname(__file__))
from lab1_bai1 import snippet_1, snippet_2, snippet_3, snippet_4
from lab1_bai2 import snippet_5, snippet_6, snippet_7, snippet_8
from lab1_bai3 import two_sum_quadratic, two_sum_linear

app = Flask(__name__)


# ----------------------------------------------------------
# Trang chủ
# ----------------------------------------------------------
@app.route('/')
def trang_chu():
    return render_template('index.html')


# ----------------------------------------------------------
# API: Dữ liệu Bài 1 & 2 — đếm số bước theo n
# ----------------------------------------------------------
@app.route('/api/bai12')
def api_bai12():
    """Trả về số bước thực tế của từng snippet theo các giá trị n"""
    n_values = [1, 2, 4, 8, 16, 32, 64, 128, 256]
    
    data = {
        'labels': [str(n) for n in n_values],
        'snippet1': [snippet_1(n) for n in n_values],        # O(n)
        'snippet2': [snippet_2(n) for n in n_values],        # O(n²)
        'snippet3': [snippet_3(n) for n in n_values],        # O(log n)
        'snippet5': [snippet_5(n) for n in n_values],        # O(n²)
        'snippet6': [snippet_6(n) for n in n_values],        # O(n log n)
    }
    return jsonify(data)


# ----------------------------------------------------------
# API: Dữ liệu Bài 3 — so sánh thời gian chạy
# ----------------------------------------------------------
@app.route('/api/bai3')
def api_bai3():
    """Đo thời gian O(n) vs O(n²) với nhiều kích thước n"""
    ket_qua = []

    n_list_on2 = [100, 500, 1000, 2000, 3000]     # n nhỏ cho O(n²)
    n_list_on  = [100, 500, 1000, 2000, 3000]

    for n in n_list_on2:
        arr = list(range(n))
        random.shuffle(arr)
        target = arr[0] + arr[-1]

        # Đo O(n²)
        t0 = time.perf_counter()
        two_sum_quadratic(arr, target)
        t_on2 = (time.perf_counter() - t0) * 1000   # ms

        # Đo O(n)
        t0 = time.perf_counter()
        two_sum_linear(arr, target)
        t_on = (time.perf_counter() - t0) * 1000    # ms

        ket_qua.append({
            'n': n,
            'on2_ms': round(t_on2, 4),
            'on_ms':  round(t_on,  4),
        })

    return jsonify(ket_qua)


# ----------------------------------------------------------
# API: Kết quả test đúng/sai Two Sum
# ----------------------------------------------------------
@app.route('/api/twosum_test')
def api_twosum_test():
    test_cases = [
        {'arr': [2, 7, 11, 15], 'target': 9},
        {'arr': [3, 2, 4],      'target': 6},
        {'arr': [1, 5, 3, 7],   'target': 8},
        {'arr': [10, 20, 30],   'target': 50},
    ]
    ket_qua = []
    for tc in test_cases:
        arr, target = tc['arr'], tc['target']
        kq = two_sum_linear(arr, target)
        ket_qua.append({
            'arr': arr,
            'target': target,
            'result': list(kq) if kq else None,
            'values': [arr[kq[0]], arr[kq[1]]] if kq else None,
        })
    return jsonify(ket_qua)


if __name__ == '__main__':
    print('🚀 Mở trình duyệt vào: http://localhost:5000')
    app.run(debug=True)