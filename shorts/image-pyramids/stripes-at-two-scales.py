"""Compare Gaussian reduction with dropping samples without a blur."""
KIND = "choice"
SECONDS = 30
ALSO = ["anti-aliased-downsampling"]
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

WEIGHTS = [1, 4, 6, 4, 1]


def make(rng):
    base = int(rng.integers(8, 13))
    amplitude = int(rng.choice([-8, -4, 4, 8]))
    level = int(rng.choice([1, 2]))
    column = int(rng.choice([2, 3])) if level == 1 else 2
    delta = amplitude if (column * 2**level) % 4 == 0 else -amplitude
    smooth = base + delta // 4 if level == 1 else base
    bare = base + delta
    wrong_smooth = base if level == 1 else base + amplitude // 4
    wrong_bare = base - delta
    return {"pattern": [base + amplitude, base, base - amplitude, base], "base": base,
            "level": level, "column": column, "source_column": column * 2**level,
            "smooth": smooth, "bare": bare, "wrong_smooth": wrong_smooth, "wrong_bare": wrong_bare,
            "first": [base + amplitude // 4, base - amplitude // 4]}


def check(p):
    import numpy as np

    image = np.tile(np.resize(p["pattern"], 17), (9, 1))
    blurred = image
    bare = image
    for _ in range(p["level"]):
        padded = np.pad(blurred, 2, mode="reflect")
        rows = np.lib.stride_tricks.sliding_window_view(padded, 5, axis=1) @ (np.array(WEIGHTS) / 16)
        columns = np.lib.stride_tricks.sliding_window_view(rows, 5, axis=0) @ (np.array(WEIGHTS) / 16)
        blurred = columns[::2, ::2]
        bare = bare[::2, ::2]
    got = (blurred[1, p["column"]], bare[1, p["column"]])
    assert got == (p["smooth"], p["bare"])
    assert got[0] != p["wrong_smooth"] and got[1] != p["wrong_bare"]


ASK = {
    "en": "Nine identical rows repeat `{{ pattern }}` across 17 columns. Use a Gaussian pyramid with `[1,4,6,4,1]/16` and reflect padding. At level {{ level }}, what is the value in column {{ column }}, with blur and without it? Index from 0.",
    "vi": "Ảnh có 9 hàng cùng lặp `{{ pattern }}` qua 17 cột. Dùng kim tự tháp Gauss với kernel `[1,4,6,4,1]/16` và đệm phản chiếu. Ở mức {{ level }}, cột {{ column }} có giá trị nào khi làm mờ và khi bỏ làm mờ? Đếm từ 0.",
}
RIGHT = "({{ smooth }}, {{ bare }})"
WRONG = [
    ("({{ wrong_smooth }}, {{ bare }})",
     {"en": "{% if level == 1 %}The first reduction weakens the stripes but still leaves two alternating values.{% else %}The first level still alternates. Blurring once more gives the two values equal weight.{% endif %}",
      "vi": "{% if level == 1 %}Lần giảm đầu làm sọc nhạt đi, nhưng vẫn còn hai giá trị xen kẽ.{% else %}Mức 1 vẫn có hai giá trị xen kẽ. Lần làm mờ tiếp theo cho hai giá trị tổng trọng số bằng nhau.{% endif %}"}),
    ("({{ smooth }}, {{ wrong_bare }})",
     {"en": "Without blur, the value is copied directly from original column {{ source_column }}.",
      "vi": "Khi bỏ làm mờ, chép giá trị trực tiếp từ cột {{ source_column }} của ảnh gốc."}),
    ("({{ wrong_smooth }}, {{ wrong_bare }})",
     {"en": "Track the retained column back to the original image. With blur, use the values around each retained centre as well.",
      "vi": "Lần ngược cột được giữ về ảnh gốc. Khi làm mờ, tính cả các giá trị quanh mỗi tâm được giữ."}),
]
WHY = {
    "en": "Skipping blur copies column {{ source_column }}, giving {{ bare }}. {% if level == 1 %}The first blur leaves a quarter of the centre's difference from {{ base }}, giving {{ smooth }}.{% else %}The first blurred level alternates {{ first[0] }} and {{ first[1] }}. The next blur gives them equal total weight, yielding {{ smooth }}.{% endif %}",
    "vi": "Bỏ làm mờ thì chép cột {{ source_column }}, được {{ bare }}. {% if level == 1 %}Lượt làm mờ đầu chỉ giữ một phần tư độ chênh giữa tâm và {{ base }}, nên được {{ smooth }}.{% else %}Mức 1 có {{ first[0] }} và {{ first[1] }} xen kẽ. Lượt làm mờ tiếp cho hai giá trị tổng trọng số bằng nhau, nên được {{ smooth }}.{% endif %}",
}
HINTS = [
    {"en": "The centre's original column in both pyramids.",
     "vi": "Cột gốc ứng với tâm trong cả hai kim tự tháp."},
    {"en": "{% if level == 1 %}The five weights around that original centre.{% else %}Which values alternate after the first reduction?{% endif %}",
     "vi": "{% if level == 1 %}Năm trọng số quanh tâm trên lưới gốc.{% else %}Hai giá trị nào xen kẽ sau lần giảm đầu?{% endif %}"},
]
