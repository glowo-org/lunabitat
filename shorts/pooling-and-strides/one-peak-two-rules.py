"""Compare how two strides copy a single peak to the output."""
KIND = "choice"
SECONDS = 20
SEED = "pooling/one-peak-two-rules"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    column = int(rng.choice([1, 2, 3, 4]))
    starts = [[start for start in range(0, 4, s) if start <= column < start + 3] for s in (1, 2)]
    return {"peak": int(rng.integers(6, 10)), "column": column, "counts": [len(group) for group in starts], "starts": starts}


def check(p):
    import numpy as np

    image = np.zeros((3, 6))
    image[1, p["column"]] = p["peak"]
    windows = np.lib.stride_tricks.sliding_window_view(image, (3, 3))[0]
    assert [np.count_nonzero(windows[::s].max(axis=(1, 2)) == p["peak"]) for s in (1, 2)] == p["counts"]


ASK = {
    "en": "A 3 × 6 map is zero except for one {{ peak }} in column {{ column }} (counting from 0). Use 3 × 3 max pooling with full windows only. How many output entries are {{ peak }} at stride 1 and at stride 2, respectively?",
    "vi": "Bản đồ 3 × 6 toàn số 0, trừ một ô số {{ peak }} ở cột {{ column }} (đánh số từ 0). Dùng max pooling 3 × 3 và chỉ lấy cửa sổ nằm trọn bên trong. Với bước 1 và bước 2, đầu ra lần lượt có bao nhiêu ô số {{ peak }}?",
}
RIGHT = "$({{ counts[0] }}, {{ counts[1] }})$"
WRONG = [
    ("$({{ counts[1] }}, {{ counts[0] }})$", {
        "en": "These counts are in reverse order: stride 1 uses more starts that reach the peak.",
        "vi": "Hai số bị đảo thứ tự: bước 1 có nhiều vị trí bắt đầu phủ tới ô số {{ peak }} hơn.",
    }),
    ("$(1, 1)$", {
        "en": "A peak can appear in more than one output when the windows overlap.",
        "vi": "Khi các cửa sổ chồng lên nhau, một đỉnh có thể xuất hiện ở nhiều ô đầu ra.",
    }),
    ("$(4, 2)$", {
        "en": "That counts every full window. Only windows covering the peak return {{ peak }}.",
        "vi": "Đó là số cửa sổ nằm trọn bên trong. Chỉ cửa sổ nào phủ ô số {{ peak }} mới cho ra {{ peak }}.",
    }),
]
WHY = {
    "en": "The windows covering the peak start at columns {{ starts[0] | join(', ') }} for stride 1 and {{ starts[1] | join(', ') }} for stride 2.",
    "vi": "Các cửa sổ phủ ô số {{ peak }} bắt đầu ở cột {{ starts[0] | join(', ') }} với bước 1, và ở cột {{ starts[1] | join(', ') }} với bước 2.",
}


HINTS = [
    {"en": "Which windows can see the peak?", "vi": "Cửa sổ nào phủ ô có giá trị lớn nhất?"},
    {"en": "Possible starts at each stride.", "vi": "Các vị trí bắt đầu ứng với từng bước trượt."},
]
