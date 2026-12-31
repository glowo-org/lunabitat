"""Tell when a single extra pass can finish a square erosion."""
KIND = "choice"
SECONDS = 23
SEED = "separable-filter/half-an-erosion"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    k = int(rng.choice([5, 7, 9, 11, 13, 15]))
    first = k - 2 * int(rng.integers(2))
    # A second single-axis pass must supply the full vertical extent.
    footprints = [(first, k), (first + k - 1, 1)]
    matches = [i for i, shape in enumerate(footprints) if shape == (k, k)]
    return {"k": k, "first": first, "right": matches[0] if matches else 2}


def check(p):
    import numpy as np

    k, first = p["k"], p["first"]
    mask = np.zeros((3 * k, 4 * k), dtype=bool)
    mask[k:2 * k, k:3 * k] = True

    def erode(m, height, width):
        from numpy.lib.stride_tricks import sliding_window_view

        r, c = height // 2, width // 2
        padded = np.pad(m, ((r, r), (c, c)), constant_values=True)
        return sliding_window_view(padded, (height, width)).all(axis=(-2, -1))

    want = erode(mask, k, k)
    partial = erode(mask, 1, first)
    candidates = [erode(partial, k, 1), erode(partial, 1, k)]
    found = [i for i, result in enumerate(candidates) if np.array_equal(result, want)]
    assert p["right"] == (found[0] if found else 2)


ASK = {
    "en": "Erosion takes the minimum in its window. For a {{ k }} × {{ k }} square erosion, the first pass used horizontal windows of length {{ first }}. Which next step works for every mask? Centre the windows. Ignore borders.",
    "vi": "Phép co lấy giá trị nhỏ nhất trong cửa sổ. Cần co với cửa sổ vuông {{ k }} × {{ k }}. Lượt đầu co theo hàng bằng cửa sổ dài {{ first }}. Bước tiếp theo nào đúng với mọi mask? Cửa sổ đặt tâm ở giữa. Bỏ qua biên.",
}
OPTIONS = {
    "en": "{% set options = ['along each column, ' ~ k ~ ' pixels', 'along each row, ' ~ k ~ ' pixels', 'no single 1D pass can do it'] %}",
    "vi": "{% set options = ['theo từng cột, cửa sổ ' ~ k ~ ' điểm ảnh', 'theo từng hàng, cửa sổ ' ~ k ~ ' điểm ảnh', 'không thể làm bằng một lượt 1D nữa'] %}",
}
RIGHT = {lang: text + "{{ options[right] }}" for lang, text in OPTIONS.items()}
WRONG = [
    ({lang: text + "{{ options[1] }}" for lang, text in OPTIONS.items()},
     {"en": "Another row pass changes only the horizontal reach. It never combines different rows.",
      "vi": "Thêm một lượt theo hàng chỉ đổi tầm theo chiều ngang. Các hàng vẫn không được gộp với nhau."}),
    ({lang: text + "{{ options[2 if right == 0 else 0] }}" for lang, text in OPTIONS.items()},
     {"en": "{% if right == 0 %}A column pass gives the missing vertical reach without changing the width.{% else %}That gives the right height but keeps the window too narrow.{% endif %}",
      "vi": "{% if right == 0 %}Một lượt theo cột bổ sung đúng chiều cao mà không đổi chiều rộng.{% else %}Cách đó cho đúng chiều cao nhưng cửa sổ vẫn quá hẹp.{% endif %}"}),
]
WHY = {
    "en": "The square needs {{ k }} samples along each axis. {% if right == 0 %}The width is ready, so a column pass supplies the height.{% else %}The first pass left the width too short. One more pass can fix the width or supply the height, but cannot do both.{% endif %}",
    "vi": "Cửa sổ vuông cần {{ k }} điểm ảnh theo mỗi trục. {% if right == 0 %}Chiều rộng đã đủ, nên chỉ cần một lượt theo cột để có chiều cao.{% else %}Lượt đầu cho chiều rộng quá nhỏ. Một lượt nữa chỉ có thể sửa chiều rộng hoặc bổ sung chiều cao.{% endif %}",
}

HINTS = [
    {"en": "The width and height already covered.", "vi": "Chiều rộng và chiều cao cửa sổ đã phủ."},
]
