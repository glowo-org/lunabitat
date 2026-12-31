"""Choose a stack layout for the median at each window position."""
KIND = "choice"
SECONDS = 30
SEED = "sliding-windows/median-across-slices"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    reduce_axis = int(rng.integers(3))
    axis = 2 - reduce_axis
    k = int(rng.choice([3, 5]))
    return {"k": k, "n": k * k, "reduce_axis": reduce_axis, "axis": axis,
            "wrong": [i for i in range(3) if i != axis]}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    k, n = p["k"], p["n"]
    size = n + k - 1
    image = np.random.default_rng(3).permutation(size ** 2).reshape(size, size)
    parts = [image[y:y + n, x:x + n] for y, x in np.ndindex(k, k)]
    expected = np.median(sliding_window_view(image, (k, k)), axis=(2, 3))
    for axis in range(3):
        stack = np.stack(parts, axis=axis)
        assert stack.shape == (n, n, n)
        result = np.median(stack.swapaxes(0, 2), axis=p["reduce_axis"]).T
        assert np.array_equal(result, expected) == (axis == p["axis"])


ASK = {
    "en": "For a {{ k }} × {{ k }} median filter, `parts` contains {{ n }} slices of shape {{ n }} × {{ n }}, one per window offset. The last line is `med = np.median(v.swapaxes(0, 2), axis={{ reduce_axis }}).T`. Which line makes `v` so `med` takes a median for each window?",
    "vi": "Để lọc trung vị {{ k }} × {{ k }}, `parts` chứa {{ n }} lát cắt kích thước {{ n }} × {{ n }}, mỗi lát ứng với một vị trí trong cửa sổ. Dòng cuối là `med = np.median(v.swapaxes(0, 2), axis={{ reduce_axis }}).T`. Dòng nào tạo `v` để `med` chứa trung vị của từng cửa sổ?",
}
RIGHT = "`v = np.stack(parts, axis={{ axis }})`"
WRONG = [
    ("`v = np.stack(parts, axis={{ wrong[0] }})`", {"en": "After `swapaxes`, the median runs along a spatial axis and mixes windows.", "vi": "Sau `swapaxes`, phép lấy trung vị chạy theo trục vị trí và trộn các cửa sổ."}),
    ("`v = np.stack(parts, axis={{ wrong[1] }})`", {"en": "This puts the slice axis where the median leaves it untouched.", "vi": "Cách này đặt trục lát cắt ở vị trí mà phép lấy trung vị không gộp."}),
]
WHY = {
    "en": "The swap exchanges axes 0 and 2 before the median. The slice axis must be {{ axis }} in `v` so it lands at axis {{ reduce_axis }} after the swap.",
    "vi": "`swapaxes` đổi chỗ trục 0 và trục 2 trước khi lấy trung vị. Trục lát cắt phải là trục {{ axis }} trong `v` để sang trục {{ reduce_axis }} sau khi đổi trục.",
}


HINTS = [
    {"en": "Which entries belong to the same window?", "vi": "Những phần tử nào thuộc cùng một cửa sổ?"},
    {"en": "The slice axis before and after `swapaxes`.", "vi": "Trục lát cắt trước và sau `swapaxes`."},
]
