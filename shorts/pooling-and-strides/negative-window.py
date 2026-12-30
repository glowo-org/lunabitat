"""Compare valid pooling with pooling after adding real zero cells."""
KIND = "choice"
SECONDS = 20
SEED = "pooling/negative-window"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    top = int(rng.integers(-8, -2))
    row = rng.permutation([top - 1, top - 2, top]).tolist()
    before = [max(row[:2])]
    return {"row": row, "before": before, "after": before + [max(row[2], 0)]}


def check(p):
    import numpy as np

    image = np.tile(p["row"], (2, 1))
    padded = np.pad(image, ((0, 0), (0, 1)))
    for test, key in [(image, "before"), (padded, "after")]:
        windows = np.lib.stride_tricks.sliding_window_view(test, (2, 2))[0, ::2]
        assert windows.max(axis=(1, 2)).tolist() == p[key]


ASK = {
    "en": "Both rows of a map are $[{{ row | join(', ') }}]$. Use 2 × 2 max pooling, stride 2, with full windows only. What is the output before and after adding a zero column on the right?",
    "vi": "Hai hàng của bản đồ đều là $[{{ row | join(', ') }}]$. Dùng max pooling 2 × 2, bước 2, chỉ lấy cửa sổ nằm trọn trong bản đồ. Kết quả trước và sau khi thêm một cột số 0 bên phải là gì?",
}
RIGHT = r"$[{{ before[0] }}] \to [{{ after | join(', ') }}]$"
WRONG = [
    (r"$[0] \to [0, 0]$", {
        "en": "The first window contains only negative values, even after adding the new column.",
        "vi": "Cửa sổ đầu chỉ chứa số âm, kể cả sau khi thêm cột mới.",
    }),
    (r"$[{{ before[0] }}] \to [{{ before[0] }}, {{ row[2] }}]$", {
        "en": "The added zeros are part of the second window and beat its negative values.",
        "vi": "Các số 0 mới nằm trong cửa sổ thứ hai và lớn hơn các số âm ở đó.",
    }),
    (r"$[{{ before[0] }}, {{ row[2] }}] \to [{{ after | join(', ') }}]$", {
        "en": "Before adding the column, the final column alone cannot fill a window.",
        "vi": "Trước khi thêm cột, riêng cột cuối chưa đủ lấp một cửa sổ.",
    }),
]
WHY = {
    "en": "The first window stays negative. Adding the column lets a second window fit, and that window keeps 0 over {{ row[2] }}.",
    "vi": "Kết quả của cửa sổ đầu vẫn âm. Cột mới giúp cửa sổ thứ hai nằm trọn trong bản đồ, và cửa sổ này giữ 0 vì 0 lớn hơn {{ row[2] }}.",
}


HINTS = [
    {"en": "Which full windows fit each time?", "vi": "Mỗi lần có những cửa sổ nào nằm trọn bên trong?"},
    {"en": "The largest entry in each window.", "vi": "Giá trị lớn nhất trong từng cửa sổ."},
]
