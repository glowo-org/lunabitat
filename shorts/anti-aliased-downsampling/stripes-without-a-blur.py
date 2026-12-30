"""Identify a prefilter from the result of halving fine stripes."""
KIND = "choice"
SECONDS = 20
SEED = "image-pyramid/stripes-without-a-blur"
COMPOSER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    a = int(rng.integers(0, 10))
    step = int(rng.integers(1, 5))
    b = a + 2 * step
    middle = (a + b) // 2
    values = [middle, a, b]
    observed = int(rng.integers(len(values)))
    return {"a": a, "b": b, "mean": middle, "observed": values[observed],
            "right": observed, "wrong": [k for k in range(3) if k != observed], "values": values}


def check(p):
    import numpy as np

    row = np.tile([p["a"], p["b"]], 8)
    blur = np.convolve(row, np.array([1, 2, 1]) / 4, mode="valid")[1::2]
    alternatives = [blur, row[::2], row[1::2]]
    assert [np.all(values == p["observed"]) for values in alternatives] == [k == p["right"] for k in range(3)]


ASK = {
    "en": "A long row repeats {{ a }}, {{ b }}, {{ a }}, {{ b }}, …. It is halved and the interior comes out all {{ observed }}. Which method was used? The blur, if used, has weights $(1, 2, 1)/4$.",
    "vi": "Một hàng dài lặp lại {{ a }}, {{ b }}, {{ a }}, {{ b }}, …. Sau khi giảm một nửa, phần xa hai đầu chỉ còn giá trị {{ observed }}. Cách nào đã được dùng? Nếu có làm mờ, bộ lọc dùng hệ số $(1, 2, 1)/4$.",
}
OPTIONS = {
    "en": "{% set methods = ['blur, then take the even positions', 'take the even positions, then blur', 'take the odd positions, then blur'] %}",
    "vi": "{% set methods = ['làm mờ rồi lấy các vị trí chẵn', 'lấy các vị trí chẵn rồi làm mờ', 'lấy các vị trí lẻ rồi làm mờ'] %}",
}
RIGHT = {lang: text + "{{ methods[right] }}" for lang, text in OPTIONS.items()}
WRONG = [
    ({lang: text + "{{ methods[wrong[%d]] }}" % i for lang, text in OPTIONS.items()},
     {"en": "That order and phase give {{ values[wrong[%d]] }}, which differs from the observed value." % i,
      "vi": "Với thứ tự và vị trí lấy mẫu đó, kết quả là {{ values[wrong[%d]] }}, khác giá trị quan sát được." % i})
    for i in range(2)
]
WHY = {
    "en": "Blurring first mixes the alternating values to {{ mean }}. Sampling first leaves only {{ a }} on even positions or {{ b }} on odd positions, and blurring that constant row keeps the same value.",
    "vi": "Làm mờ trước trộn hai giá trị xen kẽ thành {{ mean }}. Lấy mẫu trước chỉ còn {{ a }} nếu lấy vị trí chẵn hoặc {{ b }} nếu lấy vị trí lẻ. Làm mờ hàng đồng nhất đó vẫn cho cùng giá trị.",
}

HINTS = [
    {"en": "Can a blur change a constant row?", "vi": "Làm mờ có đổi được một hàng đồng nhất không?"},
]
