"""Determine which shared-intensity pixel the best Otsu split misses."""
KIND = "choice"
SECONDS = 25
SEED = "otsu/global-threshold-limit"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    shared = int(rng.integers(10, 50))
    left, right = (2, 6) if rng.integers(2) else (6, 2)
    lo, hi = shared - left, shared + right
    # Both splits isolate one pixel. Compare the two distances to the other group's mean.
    gaps = [left + right / 3, right + left / 3]
    best = max(range(2), key=gaps.__getitem__)
    return {"lo": lo, "shared": shared, "hi": hi, "key": best, "other": 1 - best}


def check(p):
    import numpy as np

    data = np.array([p["lo"], p["shared"], p["shared"], p["hi"]])
    truth = np.array([False, False, True, True])
    variance = []
    for t in range(256):
        groups = [data[data <= t], data[data > t]]
        variance.append(sum(len(group) * group.var() for group in groups if len(group)))
    masks = {tuple(data > t) for t, cost in enumerate(variance) if np.isclose(cost, min(variance))}
    predicted, = masks
    errors = np.flatnonzero(truth != predicted).tolist()
    assert errors == [1 if p["key"] == 0 else 2]


ASK = {
    "en": "Background pixels: {{ lo }}, {{ shared }}. Object pixels: {{ shared }}, {{ hi }}. Otsu puts values above its best threshold in the object. Which mistake does it make?",
    "vi": "Điểm ảnh nền: {{ lo }}, {{ shared }}. Điểm ảnh của vật: {{ shared }}, {{ hi }}. Otsu xếp điểm ảnh trên ngưỡng tốt nhất vào vật. Cách này mắc lỗi nào?",
}
RIGHT = {
    "en": "{% if key == 0 %}It takes a background pixel as object.{% else %}It misses an object pixel.{% endif %}",
    "vi": "{% if key == 0 %}Nó nhầm một điểm nền thành điểm của vật.{% else %}Nó bỏ sót một điểm ảnh của vật.{% endif %}",
}
WRONG = [
    ({"en": "{% if other == 0 %}It takes a background pixel as object.{% else %}It misses an object pixel.{% endif %}",
      "vi": "{% if other == 0 %}Nó nhầm một điểm nền thành điểm của vật.{% else %}Nó bỏ sót một điểm ảnh của vật.{% endif %}"},
     {"en": "This error goes with the other split, where the mean gap is smaller even though the class sizes are the same.",
      "vi": "Lỗi này xảy ra ở cách chia kia. Số điểm mỗi lớp vẫn như nhau, nhưng chênh lệch hai trung bình nhỏ hơn."}),
    ({"en": "It gets all four labels right.", "vi": "Nó xếp đúng cả bốn điểm."},
     {"en": "No threshold can assign different labels to two pixels of the same gray value.",
      "vi": "Không ngưỡng nào xếp hai điểm cùng mức xám vào hai lớp khác nhau."}),
]
WHY = {
    "en": "Both cuts split one pixel from three. Isolating {{ lo if key == 0 else hi }} gives the larger gap between means, so both {{ shared }} pixels land in the {{ 'object' if key == 0 else 'background' }} class.",
    "vi": "Cả hai cách chia đều tách một điểm khỏi ba điểm. Tách riêng mức {{ lo if key == 0 else hi }} cho độ chênh giữa hai trung bình lớn hơn, nên cả hai điểm mức {{ shared }} đều vào lớp {{ 'vật' if key == 0 else 'nền' }}.",
}


HINTS = [
    {"en": "Where could the threshold split these values?", "vi": "Ngưỡng có thể chia các mức xám này ở đâu?"},
    {"en": "Class sizes and the gap between means.", "vi": "Số điểm ảnh mỗi lớp và chênh lệch giữa hai mức xám trung bình."},
]
