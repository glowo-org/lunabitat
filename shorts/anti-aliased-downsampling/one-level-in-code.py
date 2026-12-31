"""Trace the value of one sample when a blur and slice change order."""
KIND = "number"
SECONDS = 22
SEED = "image-pyramid/one-level-in-code"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8
def make(rng):
    d = int(rng.choice([2, 4, 6]))
    a = int(rng.integers(0, 8))
    b = a + 4
    blur_first = bool(rng.integers(2))

    def value(step):
        neighbours = [a if i % 2 == 0 else b for i in (d - step, d, d + step)]
        return (neighbours[0] + 2 * neighbours[1] + neighbours[2]) // 4

    before, after = value(1), value(d)
    return {"d": d, "a": a, "b": b, "blur_first": blur_first,
            "answer": before if blur_first else after, "swapped": after if blur_first else before}


def check(p):
    import numpy as np

    row = np.tile([p["a"], p["b"]], 12)
    k = np.array([1, 2, 1]) / 4
    blur_then_slice = np.convolve(row, k, mode="same")[::p["d"]]
    slice_then_blur = np.convolve(row[::p["d"]], k, mode="same")
    actual, other = (blur_then_slice, slice_then_blur) if p["blur_first"] else (slice_then_blur, blur_then_slice)
    assert actual[1] == p["answer"] and other[1] == p["swapped"] != p["answer"]


ASK = {
    "en": "`row` repeats {{ a }}, {{ b }}, {{ a }}, {{ b }}, …. With `d = {{ d }}`, what is `out[1]`? The centred blur has weights (1, 2, 1)/4.\n\n`out = {{ 'blur(row)[::d]' if blur_first else 'blur(row[::d])' }}`",
    "vi": "`row` lặp lại {{ a }}, {{ b }}, {{ a }}, {{ b }}, …. Với `d = {{ d }}`, `out[1]` bằng bao nhiêu? Bộ lọc làm mờ đặt tâm ở giữa, có trọng số (1, 2, 1)/4.\n\n`out = {{ 'blur(row)[::d]' if blur_first else 'blur(row[::d])' }}`",
}
ANSWER = "answer"
SLIPS = [
    ("swapped", {"en": "That would be the value with the slice and blur in the opposite order.",
                 "vi": "Giá trị đó ứng với thứ tự cắt lấy mẫu và làm mờ đảo ngược."}),
]
WHY = {
    "en": "{% if blur_first %}The blur sees both values and mixes them to {{ answer }} before any samples are dropped.{% else %}The slice keeps only the {{ a }} entries. The blur of that constant row stays {{ answer }}.{% endif %}",
    "vi": "{% if blur_first %}Bộ lọc nhận cả hai giá trị và trộn thành {{ answer }} trước khi bỏ mẫu.{% else %}Lát cắt chỉ giữ các giá trị {{ a }}. Làm mờ hàng đồng nhất ấy vẫn cho {{ answer }}.{% endif %}",
}
HINTS = [
    {"en": "Which samples are neighbours when the blur runs?", "vi": "Khi làm mờ, những mẫu nào nằm cạnh nhau?"},
]
