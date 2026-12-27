"""Infer which padding rules fit a constant-image result at the top edge."""
KIND = "choice"
SECONDS = 23
COMPOSER = "GPT-6.2 Sol"
ALSO = ["boundary-handling"]

OPTIONS = {
    "zero": {"en": "Zero padding only.", "vi": "Chỉ đệm 0."},
    "copy": {"en": "Copying the border only.", "vi": "Chỉ chép điểm ảnh biên."},
    "both": {"en": "Both padding rules fit.", "vi": "Cả hai cách đệm đều khớp."},
}
SLIPS = {
    "zero": {"en": "Copying the border gives the observed value {{ seen }}, so zero padding is not required.",
             "vi": "Chép điểm ảnh biên cũng giải thích được kết quả {{ seen }}, nên không nhất thiết phải đệm 0."},
    "copy": {"en": "A zero outside row gives {{ zero }}, which fits the observed value.",
             "vi": "Nếu hàng ngoài ảnh toàn 0 thì ra {{ zero }}, khớp với kết quả đã thấy."},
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
    "en": "Image pixels are all {{ level }}. Kernel row sums, top first: `{{ sums }}`. At the top edge away from corners, cross-correlation gives {{ seen }}. “It must copy border pixels.” Which padding fits?",
    "vi": "Mọi điểm ảnh đều bằng {{ level }}. Tổng từng hàng của kernel, từ trên xuống: `{{ sums }}`. Tương quan chéo cho {{ seen }} ở biên trên, xa góc ảnh. “Chắc chắn là chép điểm ảnh biên.” Cách đệm nào khớp?",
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
    "en": "Zero padding gives {{ zero }} from the two inside rows. Copying the border gives {{ copy }} because the top kernel row also meets {{ level }}.",
    "vi": "Đệm 0 cho {{ zero }} từ hai hàng trong ảnh. Chép điểm ảnh biên cho {{ copy }} vì hàng trên của kernel cũng gặp giá trị {{ level }}.",
}
HINTS = [
    {"en": "Which kernel row reads outside the image?", "vi": "Hàng nào của kernel đọc ra ngoài ảnh?"},
    {"en": "Under each rule, what does that row add?", "vi": "Với mỗi cách đệm, hàng đó góp thêm bao nhiêu?"},
]
