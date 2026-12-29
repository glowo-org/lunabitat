"""Find the line that breaks a loop of full pyramid reductions."""
KIND = "line"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

CODE = ["current = image", "for i in range(levels):", "    current = reduce(current)", "return current"]
BUGS = [
    (0, "current = reduce(image)"),
    (1, "for i in range(1, levels):"),
    (1, "for i in range(levels + 1):"),
    (2, "    current = reduce(image)"),
    (2, "    current = current[::2, ::2]"),
    (3, "return reduce(current)"),
]
SLIPS = [
    ("The initialization already spends one reduction.", "Bước khởi tạo đã giảm ảnh một lần."),
    ("Starting at 1 skips one turn of the loop.", "Bắt đầu từ 1 bỏ mất một lượt lặp."),
    ("The loop makes one extra reduction.", "Vòng lặp giảm ảnh thừa một lần."),
    ("Each turn must reduce the previous result.", "Mỗi lượt phải giảm ảnh thu được ở lượt trước."),
    ("This slices the grid without applying the blur.", "Dòng này lấy cách điểm trên lưới mà chưa làm mờ."),
    ("The loop has already made every reduction.", "Vòng lặp đã thực hiện đủ số lần giảm."),
]


def make(rng):
    index = int(rng.integers(len(BUGS)))
    bad, replacement = BUGS[index]
    lines = CODE.copy()
    lines[bad] = replacement
    return {"bad": bad, "lines": lines, "fixed": CODE[bad], "en": SLIPS[index][0], "vi": SLIPS[index][1]}


def check(p):
    import numpy as np

    image = np.zeros((17, 17))
    image[8, 8] = 256
    weights = np.array([1, 4, 6, 4, 1]) / 16

    def reduce(a):
        windows = np.lib.stride_tricks.sliding_window_view(np.pad(a, 2, mode="reflect"), (5, 5))
        return (windows[::2, ::2] * np.outer(weights, weights)).sum(axis=(-2, -1))

    def run(lines):
        scope = {"image": image, "levels": 2, "reduce": reduce}
        exec("def pyramid():\n" + "\n".join("    " + s for s in lines), scope)
        return scope["pyramid"]()

    want = reduce(reduce(image))
    assert not np.array_equal(run(p["lines"]), want)
    assert [i for i, line in enumerate(CODE) if np.array_equal(run(p["lines"][:i] + [line] + p["lines"][i + 1:]), want)] == [p["bad"]]


ASK = {
    "en": "`image` is level 0, and `reduce(a)` makes the next Gaussian pyramid level from `a`. The code starts at level 0, advances one level per loop turn and returns `current` at level `levels` ($\\ge2$). Which line breaks that plan?",
    "vi": "`image` là ảnh mức 0. `reduce(a)` tạo mức Gauss tiếp theo từ ảnh `a`. Mã phải bắt đầu ở mức 0, giảm một mức mỗi lượt rồi trả về `current` ở mức `levels` ($\\ge2$). Dòng nào làm sai quy trình này?",
}
LINES = ["`{{ lines[%d] }}`" % i for i in range(4)]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. {{ en }}",
    "vi": "Dùng `{{ fixed }}`. {{ vi }}",
}

HINTS = [
    {"en": "Track the level held in `current`.", "vi": "Theo dõi mức của ảnh đang nằm trong `current`."},
]
