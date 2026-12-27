"""Infer which padding rules fit a constant-image result at the top edge."""
KIND = "choice"
SECONDS = 23
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["boundary-handling"]

OPTIONS = {
    "zero": {"en": "Zero padding only.", "vi": "Chỉ đệm 0."},
    "copy": {"en": "Copying the border only.", "vi": "Chỉ chép điểm ảnh biên."},
    "both": {"en": "Both padding rules fit.", "vi": "Cả hai cách đệm đều khớp."},
}
SLIPS = {
    "zero": {"en": "{% if right == 'copy' %}With zeros outside, the result would be {{ zero }}, not {{ seen }}.{% else %}Copying the border gives {{ seen }} too, so the result does not rule it out.{% endif %}",
             "vi": "{% if right == 'copy' %}Nếu ngoài ảnh toàn 0 thì kết quả là {{ zero }}, không phải {{ seen }}.{% else %}Chép điểm ảnh biên cũng ra {{ seen }}, nên kết quả này không loại được cách đó.{% endif %}"},
    "copy": {"en": "{% if right == 'zero' %}With copied border pixels, the result would be {{ copy }}, not {{ seen }}.{% else %}Zeros outside give {{ seen }} too, so the result does not rule them out.{% endif %}",
             "vi": "{% if right == 'zero' %}Nếu chép điểm ảnh biên thì kết quả là {{ copy }}, không phải {{ seen }}.{% else %}Đệm 0 cũng ra {{ seen }}, nên kết quả này không loại được cách đó.{% endif %}"},
    "both": {"en": "The two rules give different values here, {{ zero }} and {{ copy }}, and only one was observed.",
             "vi": "Ở đây hai cách cho hai giá trị khác nhau là {{ zero }} và {{ copy }}, mà chỉ thấy một giá trị."},
}


def make(rng):
    level = int(rng.integers(1, 4))
    top, centre, bottom = rng.integers(-1, 3, size=3).tolist()
    zero = level * (centre + bottom)
    copy = zero + level * top
    seen = int(rng.choice([zero, copy]))
    fits = [name for name, value in [("zero", zero), ("copy", copy)] if value == seen]
    right = "both" if len(fits) == 2 else fits[0]
    wrong = [name for name in OPTIONS if name != right]
    return {"level": level, "sums": [top, centre, bottom], "seen": seen, "zero": zero, "copy": copy,
            "right": right, "wrong": wrong, "options": OPTIONS}


def check(p):
    import numpy as np

    image = np.full((3, 3), p["level"])
    kernel = np.column_stack([np.zeros(3, int), p["sums"], np.zeros(3, int)])
    # At (0, 1), the first kernel row reads 0 or the stated brightness outside the image.
    results = {}
    for name, mode in [("zero", "constant"), ("copy", "edge")]:
        window = np.pad(image, 1, mode=mode)[:3, 1:4]
        results[name] = int((window * kernel).sum())
        assert results[name] == p[name]
    fits = {name: value == p["seen"] for name, value in results.items()}
    # Both fits only if both numerical predictions equal the logged value.
    correct = {"zero": fits["zero"] and not fits["copy"], "copy": fits["copy"] and not fits["zero"],
               "both": fits["zero"] and fits["copy"]}
    assert correct[p["right"]] and not any(correct[name] for name in p["wrong"])


ASK = {
    "en": "Every image pixel is {{ level }}. Kernel row sums, top first: `{{ sums }}`. At the top edge, away from the corners, cross-correlation gives {{ seen }}. Somebody concludes: “It must copy border pixels.” Which padding fits?",
    "vi": "Mọi điểm ảnh đều bằng {{ level }}. Tổng từng hàng của kernel, từ trên xuống: `{{ sums }}`. Tương quan chéo (cross-correlation) cho {{ seen }} ở biên trên, xa góc ảnh. Có người kết luận: “Chắc chắn là chép điểm ảnh biên.” Cách đệm nào khớp?",
}
RIGHT = {"en": "{{ options[right].en }}", "vi": "{{ options[right].vi }}"}
WRONG = [
    ({"en": "{{ options[wrong[%d]].en }}" % i, "vi": "{{ options[wrong[%d]].vi }}" % i},
     {lang: "{% if wrong[" + str(i) + "] == 'zero' %}" + SLIPS["zero"][lang]
      + "{% elif wrong[" + str(i) + "] == 'copy' %}" + SLIPS["copy"][lang]
      + "{% else %}" + SLIPS["both"][lang] + "{% endif %}" for lang in ("en", "vi")})
    for i in range(2)
]
WHY = {
    "en": "The two rows inside the image give {{ zero }}. The row outside adds nothing with zero padding, and {{ level }} × {{ '(%d)' % sums[0] if sums[0] < 0 else sums[0] }} = {{ level * sums[0] }} with copied pixels. So the two rules give {{ zero }} and {{ copy }}.",
    "vi": "Hai hàng nằm trong ảnh cho {{ zero }}. Hàng nằm ngoài không góp gì nếu đệm 0, và góp {{ level }} × {{ '(%d)' % sums[0] if sums[0] < 0 else sums[0] }} = {{ level * sums[0] }} nếu chép điểm ảnh biên. Vậy hai cách cho {{ zero }} và {{ copy }}.",
}
HINTS = [
    {"en": "Which kernel row reads outside the image?", "vi": "Hàng nào của kernel đọc ra ngoài ảnh?"},
    {"en": "Under each rule, what does that row add?", "vi": "Với mỗi cách đệm, hàng đó góp thêm bao nhiêu?"},
]
