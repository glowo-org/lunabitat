"""Tell when fine repeating stripes become flat in a Gaussian pyramid."""
KIND = "choice"
SECONDS = 30
ALSO = ["anti-aliased-downsampling"]
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

WEIGHTS = [1, 4, 6, 4, 1]


def make(rng):
    base = int(rng.integers(5, 9))
    amplitude = int(rng.choice([2, 4]))
    coarse = bool(rng.integers(2))
    pattern = [base + amplitude, base, base - amplitude, base] if coarse else [base + amplitude, base - amplitude]
    first = [sum(w * pattern[(i + j - 2) % len(pattern)] for j, w in enumerate(WEIGHTS)) / 16
             for i in range(0, len(pattern), 2)]
    first_flat = 1 if len(set(first)) == 1 else 2
    return {"pattern": pattern, "first_flat": first_flat, "other": 3 - first_flat, "base": base,
            "first": first, "coarse": coarse}


def check(p):
    import numpy as np

    row = np.resize(p["pattern"], 17)
    image = np.tile(row, (9, 1))
    kernel = np.outer(WEIGHTS, WEIGHTS) / 256
    flat = []
    for _ in range(2):
        windows = np.lib.stride_tricks.sliding_window_view(np.pad(image, 2, mode="reflect"), (5, 5))
        image = (windows[::2, ::2] * kernel).sum(axis=(-2, -1))
        flat.append(np.all(image == p["base"]))
    assert flat == [p["first_flat"] == 1, True]


ASK = {
    "en": "An image has 9 identical rows, each repeating `{{ pattern }}` across 17 columns. Reduce twice with `[1,4,6,4,1]/16` and reflect padding without repeating the edge. At which Gaussian pyramid level do the columns first match? The input is level 0.",
    "vi": "Ảnh có 9 hàng giống nhau, mỗi hàng lặp `{{ pattern }}` trên 17 cột. Giảm hai mức với `[1,4,6,4,1]/16` và đệm phản chiếu không lặp mép. Ở mức Gauss nào mọi cột lần đầu có cùng giá trị? Ảnh gốc là mức 0.",
}
RIGHT = {"en": "Level {{ first_flat }}", "vi": "Mức {{ first_flat }}"}
WRONG = [
    ({"en": "Level {{ other }}", "vi": "Mức {{ other }}"},
     {"en": "{% if coarse %}The first blur weakens these wider stripes, but the retained columns still alternate.{% else %}The first blur gives the same value everywhere, before a second reduction is needed.{% endif %}",
      "vi": "{% if coarse %}Lần làm mờ đầu làm các sọc rộng này yếu đi, nhưng các cột được giữ vẫn có hai giá trị xen kẽ.{% else %}Lần làm mờ đầu đã cho cùng một giá trị ở mọi nơi, chưa cần đến lần giảm thứ hai.{% endif %}"}),
    ({"en": "Neither level", "vi": "Không mức nào"},
     {"en": "A blur of alternating high and low columns balances the two values, so that fine pattern disappears.", "vi": "Khi các cột cao thấp xen kẽ, phép làm mờ cân bằng hai giá trị và làm mất mẫu sọc mịn đó."}),
]
WHY = {
    "en": "{% if coarse %}Level 1 still alternates between {{ first[0] | num }} and {{ first[1] | num }}. The next blur gives the two values equal total weight, leaving only {{ base }}.{% else %}The first blur gives equal total weight to high and low columns, leaving only {{ base }} right away.{% endif %}",
    "vi": "{% if coarse %}Ở mức 1, các cột vẫn xen kẽ {{ first[0] | num }} và {{ first[1] | num }}. Lần làm mờ sau cho hai giá trị tổng trọng số bằng nhau, nên chỉ còn {{ base }}.{% else %}Lần làm mờ đầu cho các cột cao và thấp tổng trọng số bằng nhau, nên ảnh còn lại chỉ có giá trị {{ base }}.{% endif %}",
}

HINTS = [
    {"en": "{% if coarse %}Compare two consecutive retained columns after the first blur.{% else %}The weight on even and odd columns.{% endif %}", "vi": "{% if coarse %}So hai cột liên tiếp được giữ lại sau lần làm mờ đầu.{% else %}Tổng trọng số ở cột chẵn và cột lẻ.{% endif %}"},
]
