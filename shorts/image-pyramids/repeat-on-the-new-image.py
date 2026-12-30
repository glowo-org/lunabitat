"""Find the line that breaks a loop of full pyramid reductions."""
KIND = "line"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

CODE = ["current = image", "for _ in range(levels):", "    smoothed = blur(current)",
        "    current = smoothed[::2, ::2]", "return current"]
BUGS = [
    (2, "    smoothed = blur(image)", "Blur the previous level on each turn.", "Mỗi lượt phải làm mờ ảnh ở mức vừa tạo."),
    (2, "    smoothed = current", "A reduction blurs the previous level before taking every other pixel.",
     "Mỗi lần giảm phải làm mờ ảnh ở mức trước rồi mới lấy cách điểm."),
    (2, "    smoothed = blur(current)[::2, ::2]", "This already reduces the grid. The next line would halve it again.",
     "Dòng này đã lấy cách điểm trên lưới. Dòng tiếp theo lại giảm nửa lưới một lần nữa."),
    (3, "    current = smoothed[1::2, 1::2]", "Keep even indices in both axes, starting at zero.",
     "Giữ chỉ số chẵn theo cả hai chiều, bắt đầu từ 0."),
    (3, "    current = smoothed[::2, 2::2]", "Column 0 belongs to the reduced grid too.",
     "Lưới sau khi giảm cũng phải giữ cột 0."),
    (3, "    current = smoothed[::2, :]", "Keep every other column as well as every other row.",
     "Giữ lại các cột chẵn cũng như các hàng chẵn."),
]


def make(rng):
    bad, replacement, en, vi = BUGS[int(rng.integers(len(BUGS)))]
    lines = CODE.copy()
    lines[bad] = replacement
    return {"bad": bad, "lines": lines, "fixed": CODE[bad], "en": en, "vi": vi}


def check(p):
    import numpy as np

    image = np.arange(17 * 17, dtype=float).reshape(17, 17)
    weights = np.array([1, 4, 6, 4, 1]) / 16
    kernel = np.outer(weights, weights)

    def blur(a):
        windows = np.lib.stride_tricks.sliding_window_view(np.pad(a, 2, mode="reflect"), (5, 5))
        return (windows * kernel).sum(axis=(-2, -1))

    def run(lines):
        scope = {"image": image, "levels": 2, "blur": blur}
        exec("def pyramid():\n" + "\n".join("    " + line for line in lines), scope)
        return scope["pyramid"]()

    want = image
    for _ in range(2):
        filtered = blur(want)
        h, w = filtered.shape
        want = np.array([[filtered[y, x] for x in range(0, w, 2)] for y in range(0, h, 2)])
    assert [i for i, line in enumerate(CODE) if np.array_equal(run(p["lines"][:i] + [line] + p["lines"][i + 1:]), want)] == [p["bad"]]


ASK = {
    "en": "`image` is the original image. `levels` is the number of Gaussian pyramid reductions (at least two). `blur(a)` smooths image `a` without resizing it. Which line prevents the code from returning the requested level?",
    "vi": "`image` là ảnh gốc. `levels` là số lần giảm theo kim tự tháp Gauss (ít nhất hai). `blur(a)` làm mờ ảnh `a` và giữ nguyên kích thước. Dòng nào khiến mã trả về sai kết quả?",
}
LINES = ["`{{ lines[%d] }}`" % i for i in range(len(CODE))]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. {{ en }}",
    "vi": "Dùng `{{ fixed }}`. {{ vi }}",
}
HINTS = [
    {"en": "What happens to the previous level on each turn?", "vi": "Mỗi lượt xử lý ảnh ở mức trước thế nào?"},
]
