"""Choose safe initial values for per-label column extrema."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["region-stats"]


def make(rng):
    width = int(rng.integers(3, 10))
    columns = range(width)
    return {"width": width, "last": width - 1,
            "low": max(columns) + 1, "high": min(columns) - 1}


def check(p):
    import numpy as np

    for col in range(p["width"]):
        lo = np.array([p["low"]])
        hi = np.array([p["high"]])
        np.minimum.at(lo, [0], [col])
        np.maximum.at(hi, [0], [col])
        assert lo[0] == hi[0] == col
    assert np.minimum(0, p["last"]) != p["last"]
    assert np.maximum(p["last"], 0) != 0


ASK = {
    "en": "An image has {{ width }} columns, numbered from 0, and every label occurs in it. `minimum.at` and `maximum.at` collect the smallest and the largest column of each label. Which starting values work for every label? Tick all.",
    "vi": "Ảnh rộng {{ width }} cột, đánh số từ 0. Nhãn nào cũng xuất hiện. Trước khi dùng `minimum.at` và `maximum.at`, có thể khởi tạo giá trị cột nhỏ nhất và lớn nhất của từng nhãn theo cách nào? Chọn tất cả.",
}
RIGHT = [
    {"en":"Start each minimum at {{ low }}.","vi":"Khởi tạo mỗi giá trị nhỏ nhất bằng {{ low }}."},
    {"en":"Start each maximum at {{ high }}.","vi":"Khởi tạo mỗi giá trị lớn nhất bằng {{ high }}."},
]
WRONG = [
    ({"en":"Start each minimum at 0.","vi":"Khởi tạo mỗi giá trị nhỏ nhất bằng 0."}, {"en":"A minimum starting at zero cannot increase for a label that misses column zero.","vi":"Giá trị nhỏ nhất khởi tạo bằng 0 sẽ không tăng được khi nhãn không có ở cột 0."}),
    ({"en":"Start each maximum at {{ last }}.","vi":"Khởi tạo mỗi giá trị lớn nhất bằng {{ last }}."}, {"en":"A maximum starting at the last column cannot decrease for a label that misses that column.","vi":"Giá trị lớn nhất khởi tạo bằng cột cuối sẽ không giảm được khi nhãn không có ở cột đó."}),
]
WHY = {
    "en": "The initial minimum can be above every real column, and the initial maximum can be below every real column. Then a real pixel always replaces each initial value.",
    "vi": "Giá trị nhỏ nhất ban đầu có thể lớn hơn mọi chỉ số cột, còn giá trị lớn nhất ban đầu có thể nhỏ hơn mọi chỉ số cột. Khi đó điểm ảnh thật luôn thay thế được giá trị khởi tạo.",
}
HINTS = [
    {"en": "`minimum.at` replaces a value only by a smaller one. So should a minimum start small or large? And a maximum?", "vi": "`minimum.at` chỉ thay một giá trị bằng giá trị nhỏ hơn. Vậy giá trị nhỏ nhất nên khởi tạo nhỏ hay lớn? Còn giá trị lớn nhất thì sao?"},
    {"en": "Test each option with a label that occurs only in column 1. Its minimum and its maximum should both end up as 1.", "vi": "Thử từng cách với một nhãn chỉ có ở cột 1. Giá trị nhỏ nhất và lớn nhất của nó cuối cùng đều phải bằng 1."},
]
