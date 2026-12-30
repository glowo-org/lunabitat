"""Locate a peak lost beyond the last full window."""
KIND = "choice"
SECONDS = 20
SEED = "sliding-windows/starts-on-a-side"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    k = int(rng.integers(2, 6))
    n = k * int(rng.integers(2, 4)) + 1
    last_start = ((n - k) // k) * k
    options = [n - 2, n - 1, 0]
    dropped = [column for column in options if column >= last_start + k]
    return {"k": k, "n": n, "last_start": last_start, "answer": dropped[0],
            "wrong": [column for column in options if column not in dropped]}


def check(p):
    import numpy as np

    options = [p["answer"], *p["wrong"]]
    impulse = np.eye(p["n"])[options]
    pooled = np.lib.stride_tricks.sliding_window_view(impulse, p["k"], axis=1)[:, ::p["k"]].max(axis=2)
    assert [col for col, line in zip(options, pooled) if line.max() == 0] == [p["answer"]]


ASK = {
    "en": "A {{ k }} × {{ n }} map is zero except for one 9. Max pool with {{ k }} × {{ k }} windows, stride {{ k }}, and no padding. The output is all zero. Where was the 9? Count columns from 0.",
    "vi": "Bản đồ {{ k }} × {{ n }} toàn số 0, trừ một ô số 9. Dùng max pooling {{ k }} × {{ k }}, bước {{ k }}, không đệm biên. Đầu ra toàn số 0. Ô số 9 ở cột nào? Đánh số cột từ 0.",
}
RIGHT = "{{ answer }}"
WRONG = [
    ("{{ wrong[0] }}", {"en": "The last full window still covers this column.",
                       "vi": "Cửa sổ cuối nằm trọn bên trong vẫn phủ cột này."}),
    ("{{ wrong[1] }}", {"en": "The first window starts at this column and would keep the 9.",
                       "vi": "Cửa sổ đầu bắt đầu ở cột này và sẽ giữ số 9."}),
]
WHY = {
    "en": "The last full window starts at {{ last_start }} and ends at {{ n - 2 }}. The next start is {{ answer }}, where there are too few columns for a window.",
    "vi": "Cửa sổ cuối nằm trọn bên trong bắt đầu ở cột {{ last_start }} và kết thúc ở cột {{ n - 2 }}. Vị trí bắt đầu tiếp theo là cột {{ answer }}, nơi không còn đủ cột cho một cửa sổ.",
}


HINTS = [
    {"en": "Where can a full window start?", "vi": "Cửa sổ nằm trọn bên trong có thể bắt đầu ở đâu?"},
]
