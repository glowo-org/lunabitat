"""Find the row or column slice that misses a fixed position in each window."""
KIND = "line"
SECONDS = 25
SEED = "sliding-windows/fix-the-strided-slice"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    s = int(rng.integers(2, 5))
    dy, dx = rng.choice(3, 2, replace=False).tolist()
    oh, ow = rng.choice([2, 3, 4, 5], 2, replace=False).tolist()
    bad = int(rng.integers(2))
    correct = ["rows = slice(dy, dy + s * oh, s)", "cols = slice(dx, dx + s * ow, s)"]
    lines = correct.copy()
    if bad == 0:
        lines[0] = "rows = slice(dy, dy + oh, s)"
    else:
        lines[1] = "cols = slice(dx, dx + ow, s)"
    lines.append("values = image[rows, cols]")
    return {"s": s, "dy": dy, "dx": dx, "oh": oh, "ow": ow, "lines": lines,
            "bad": bad, "fixed": correct[bad], "step_span": s * (oh, ow)[bad]}


def check(p):
    import numpy as np

    s, oh, ow = p["s"], p["oh"], p["ow"]
    image = np.arange(((oh - 1) * s + 3) * ((ow - 1) * s + 3)).reshape((oh - 1) * s + 3, -1)

    def run(lines):
        scope = {**p, "image": image}
        exec("\n".join(lines), scope)
        return scope["values"]

    expected = [[image[y * s + p["dy"], x * s + p["dx"]] for x in range(ow)] for y in range(oh)]
    assert not np.array_equal(run(p["lines"]), expected)
    fixed = p["lines"].copy()
    fixed[p["bad"]] = p["fixed"]
    assert np.array_equal(run(fixed), expected)


ASK = {
    "en": "Windows start every `s={{ s }}` pixels. The output has shape `(oh, ow)=({{ oh }}, {{ ow }})`. The code should take the pixel at offset `(dy, dx)=({{ dy }}, {{ dx }})` of each window. Which line is wrong? `slice(start, stop, step)` sets the slice bounds and step.",
    "vi": "Cửa sổ trượt với bước `s={{ s }}`. Kết quả có kích thước `(oh, ow)=({{ oh }}, {{ ow }})`. Đoạn mã cần lấy điểm ảnh ở vị trí lệch `(dy, dx)=({{ dy }}, {{ dx }})` trong từng cửa sổ. Dòng nào sai? `slice(start, stop, step)` đặt điểm đầu, điểm dừng và bước lấy mẫu.",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. The slice takes {% if bad == 0 %}{{ oh }} row{% else %}{{ ow }} column{% endif %} indices spaced {{ s }} apart, so use {{ step_span }} as the span from start to stop.",
    "vi": "Dùng `{{ fixed }}`. Lát cắt lấy {% if bad == 0 %}{{ oh }} chỉ số hàng{% else %}{{ ow }} chỉ số cột{% endif %}, cách nhau {{ s }}. Vì vậy điểm dừng cách điểm đầu {{ step_span }}.",
}
HINTS = [
    {"en": "Where must each slice stop?", "vi": "Mỗi lát cắt phải dừng ở đâu?"},
    {"en": "With step `s`, how many indices come out?", "vi": "Với bước `s`, lấy được mấy chỉ số?"},
]
