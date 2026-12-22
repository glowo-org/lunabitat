"""Choose safe initial values for per-label column extrema."""
KIND = "multi"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["region-stats"]


def make(rng):
    width = int(rng.integers(3, 10))
    last = width - 1
    # just outside the image or the column at its edge: both work, or both fail
    return {"width": width, "last": last,
            "low": int(rng.choice([last, width])), "high": int(rng.choice([-1, 0])),
            "low_bad": int(rng.choice([-1, 0])), "high_bad": int(rng.choice([last, width]))}


def check(p):
    import numpy as np

    def works(ufunc, start, best):
        for a in range(p["width"]):
            for b in range(p["width"]):  # a label that occurs in columns a and b
                out = np.array([start])
                ufunc.at(out, [0, 0], [a, b])
                if out[0] != best(a, b):
                    return False
        return True

    assert works(np.minimum, p["low"], min) and works(np.maximum, p["high"], max)
    assert not works(np.minimum, p["low_bad"], min) and not works(np.maximum, p["high_bad"], max)


ASK = {
    "en": "An image has {{ width }} columns, numbered from 0, and every label occurs in it. `minimum.at` and `maximum.at` collect the smallest and the largest column of each label. Which starting values work for every label? Tick all.",
    "vi": "Ảnh có {{ width }} cột, đánh số từ 0, và nhãn nào cũng xuất hiện trong ảnh. `minimum.at` và `maximum.at` tìm cột nhỏ nhất và cột lớn nhất của từng nhãn. Giá trị khởi tạo nào cho kết quả đúng với mọi nhãn? Chọn tất cả.",
}
RIGHT = [
    {"en": "Start each minimum at {{ low }}.", "vi": "Khởi tạo mỗi giá trị nhỏ nhất bằng {{ low }}."},
    {"en": "Start each maximum at {{ high }}.", "vi": "Khởi tạo mỗi giá trị lớn nhất bằng {{ high }}."},
]
WRONG = [
    ({"en": "Start each minimum at {{ low_bad }}.", "vi": "Khởi tạo mỗi giá trị nhỏ nhất bằng {{ low_bad }}."}, {"en": "No column is smaller than {{ low_bad }}, so this minimum stays {{ low_bad }} for every label.", "vi": "Không cột nào nhỏ hơn {{ low_bad }}, nên giá trị nhỏ nhất của mọi nhãn vẫn là {{ low_bad }}."}),
    ({"en": "Start each maximum at {{ high_bad }}.", "vi": "Khởi tạo mỗi giá trị lớn nhất bằng {{ high_bad }}."}, {"en": "No column is larger than {{ high_bad }}, so this maximum stays {{ high_bad }} for every label.", "vi": "Không cột nào lớn hơn {{ high_bad }}, nên giá trị lớn nhất của mọi nhãn vẫn là {{ high_bad }}."}),
]
WHY = {
    "en": "A minimum can only go down, so it must not start below the last column, {{ last }}. A maximum can only go up, so it must not start above column 0.",
    "vi": "Giá trị nhỏ nhất chỉ có thể giảm, nên không được khởi tạo nhỏ hơn cột cuối, {{ last }}. Giá trị lớn nhất chỉ có thể tăng, nên không được khởi tạo lớn hơn cột 0.",
}
HINTS = [
    {"en": "`minimum.at` replaces a value only by a smaller one. So should a minimum start small or large? And a maximum?", "vi": "`minimum.at` chỉ thay một giá trị bằng giá trị nhỏ hơn. Vậy giá trị nhỏ nhất nên khởi tạo nhỏ hay lớn? Còn giá trị lớn nhất thì sao?"},
    {"en": "Test each option with a label that occurs only in column 1. Its minimum and its maximum should both end up as 1.", "vi": "Thử từng cách với một nhãn chỉ có ở cột 1. Giá trị nhỏ nhất và lớn nhất của nó cuối cùng đều phải bằng 1."},
]
