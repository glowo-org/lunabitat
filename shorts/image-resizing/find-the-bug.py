"""The line of code that shifts a nearest-neighbour resize."""
KIND = "line"
SECONDS = 30
SEED = "pixel-centres/find-the-bug"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 10
BUGS = {
    1: ("pos = i * {a} / {b}", "Without the half pixel the code maps each output pixel's left edge.", "Thiếu nửa điểm ảnh thì đoạn mã đổi toạ độ mép trái của từng điểm ảnh ra."),
    2: ("src = np.ceil(pos).astype(int)", "From the left edge, pixel k covers k to k + 1. For a centre inside a pixel, rounding up takes the next pixel.", "Tính từ mép trái, điểm ảnh k phủ từ k đến k + 1. Với tâm nằm trong một điểm ảnh, làm tròn lên sẽ lấy nhầm điểm ảnh kế sau."),
}


def code(a, b):
    return [f"i = np.arange({b})", f"pos = (i + 0.5) * {a} / {b}", "src = np.floor(pos).astype(int)", "out = row[src]"]


def run(lines, a):
    import numpy as np

    scope = {"np": np, "row": np.arange(a + 1)}  # one spare place, so a step too far shows as a value
    exec("\n".join(lines), scope)
    return scope["out"].tolist()


def make(rng):
    while True:
        a, b = [(9, 3), (12, 4), (10, 5), (15, 5), (8, 4), (12, 3), (20, 5), (7, 3), (11, 4)][int(rng.integers(9))]
        bad = int(rng.choice(list(BUGS)))
        line, en, vi = BUGS[bad]
        lines = [line.format(a=a, b=b) if k == bad else c for k, c in enumerate(code(a, b))]
        if run(lines, a) != run(code(a, b), a):  # rounding up is harmless when every centre is a whole number
            return {"a": a, "b": b, "lines": lines, "bad": bad, "fixed": code(a, b)[bad], "en": en, "vi": vi}


def check(p):
    want = [((2 * i + 1) * p["a"]) // (2 * p["b"]) for i in range(p["b"])]
    assert run(code(p["a"], p["b"]), p["a"]) == want != run(p["lines"], p["a"])


ASK = {
    "en": "Resize `row` from {{ a }} to {{ b }} pixels with half-pixel centres. `pos` measures their positions from the input’s left edge. `src` indexes the containing pixels, choosing the right pixel at a boundary. Which line is wrong?",
    "vi": "Đổi cỡ `row` từ {{ a }} thành {{ b }} điểm ảnh theo quy ước tâm lệch nửa điểm ảnh. `pos` đo vị trí các tâm ra từ mép trái hàng vào. `src` lấy chỉ số ô chứa tâm, lấy ô bên phải tại ranh giới. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`", "`{{ lines[3] }}`"]
BAD = "bad"
WHY = {"en": "{{ en }} It should be `{{ fixed }}`.", "vi": "{{ vi }} Dòng đúng là `{{ fixed }}`."}

HINTS = [
    {"en": "The first output pixel on the input grid.", "vi": "Điểm ảnh ra đầu tiên trên lưới ảnh vào."},
]
