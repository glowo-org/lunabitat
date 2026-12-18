"""The line of code that shifts a nearest-neighbour resize."""
ALSO = ["nearest-interpolation"]
KIND = "line"
SECONDS = 30
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 10
BUGS = {
    1: ("src = i * {a} / {b}", "Without the half pixel the corners line up instead of the centres.", "Thiếu nửa điểm ảnh thì các góc được căn thẳng, không phải các tâm."),
    2: ("src = np.ceil(src).astype(int)", "From the left edge, pixel k covers k to k + 1. Rounding up takes the pixel after the right one.", "Tính từ mép trái, điểm ảnh k phủ từ k đến k + 1. Làm tròn lên thì lấy nhầm điểm ảnh kế sau."),
}


def code(a, b):
    return [f"i = np.arange({b})", f"src = (i + 0.5) * {a} / {b}", "src = np.floor(src).astype(int)", "out = row[src]"]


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
    "en": "This should resize `row` from {{ a }} to {{ b }} pixels, each output pixel copying the input pixel its centre falls into. Which line has the bug?",
    "vi": "Đoạn này phải đổi cỡ `row` từ {{ a }} thành {{ b }} điểm ảnh, mỗi điểm ảnh ra chép điểm ảnh vào mà tâm của nó rơi vào. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`", "`{{ lines[3] }}`"]
BAD = "bad"
WHY = {"en": "{{ en }} It should be `{{ fixed }}`.", "vi": "{{ vi }} Dòng đúng là `{{ fixed }}`."}
HINTS = [
    {"en": "Follow output pixel 0 through the code. Where should its centre fall on the input, and which input pixel is that?", "vi": "Theo dõi điểm ảnh ra số 0 qua từng dòng. Tâm của nó phải rơi vào đâu trên ảnh vào, và đó là điểm ảnh vào nào?"},
    {"en": "Its centre is $0.5 \\cdot \\tfrac{ {{ a }} }{ {{ b }} }$ from the left edge. Measured from there, input pixel $k$ covers $k$ to $k + 1$.", "vi": "Tâm của nó cách mép trái $0.5 \\cdot \\tfrac{ {{ a }} }{ {{ b }} }$. Tính từ mép đó, điểm ảnh vào số $k$ phủ từ $k$ đến $k + 1$."},
]
