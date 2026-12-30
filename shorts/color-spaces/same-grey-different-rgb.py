"""Trade intensity between pure channels to nearly preserve luma."""
KIND = "choice"
SECONDS = 25
SEED = "luma/same-grey-different-rgb"
COMPOSER = "GPT-6.2 Sol"

NAMES = {"en": ["red", "green", "blue"], "vi": ["đỏ", "xanh lá", "xanh dương"]}


def make(rng):
    source, target, ratio = [(0, 1, 0.5), (1, 0, 2), (1, 2, 5), (2, 1, 0.2)][int(rng.integers(4))]
    level = int(rng.choice([30, 40, 50]))
    choices = [int(level * k) for k in [1, 2, 0.5, 5, 0.2]]
    weight = [299, 587, 114]
    answer = min(choices, key=lambda value: abs(weight[target] * value - weight[source] * level))
    opposite = int(level / ratio)
    wrong = [level, opposite if opposite <= 255 else level // 2]
    return {"level": level, "answer": answer, "wrong": wrong, "source": source, "target": target,
            "names": {lang: [names[source], names[target]] for lang, names in NAMES.items()}}


def check(p):
    import numpy as np

    choices = np.array([p["answer"], *p["wrong"]])
    colors = np.eye(3)[[p["source"], p["target"]]]
    luma = colors @ [0.299, 0.587, 0.114]
    errors = abs(luma[1] * choices - luma[0] * p["level"])
    assert 0 == int(errors.argmin()) and np.count_nonzero(errors == errors.min()) == 1


ASK = {
    "en": "A pure {{ names.en[0] }} pixel has its active channel at {{ level }} on a 0–255 scale. Which active-channel value makes a pure {{ names.en[1] }} pixel closest in BT.601 luma?",
    "vi": "Một điểm ảnh màu {{ names.vi[0] }} thuần có kênh duy nhất khác 0 bằng {{ level }} trên thang 0–255. Với màu {{ names.vi[1] }} thuần, giá trị nào của kênh khác 0 cho luma BT.601 gần nhất?",
}
RIGHT = "{{ answer }}"
WRONG = [
    ("{{ wrong[0] }}", {"en": "Equal channel values would tie under a mean, but these channels have different luma weights.",
                       "vi": "Hai giá trị bằng nhau thì cùng mức xám nếu lấy trung bình, nhưng các kênh này có trọng số luma khác nhau."}),
    ("{{ wrong[1] }}", {"en": "That changes the channel value in the opposite direction from what the new weight needs.",
                       "vi": "Cách này đổi giá trị kênh theo chiều ngược với chiều cần để bù trọng số mới."}),
]
WHY = {
    "en": "The new channel needs {% if answer > level %}a larger{% else %}a smaller{% endif %} value to compensate for its {% if answer > level %}smaller{% else %}larger{% endif %} luma weight. Of these choices, {{ answer }} comes closest.",
    "vi": "Kênh mới cần giá trị {% if answer > level %}lớn hơn{% else %}nhỏ hơn{% endif %} để bù cho trọng số luma {% if answer > level %}nhỏ hơn{% else %}lớn hơn{% endif %}. Trong các lựa chọn, {{ answer }} cho luma gần nhất.",
}


HINTS = [
    {"en": "Luma per unit of each channel.", "vi": "Mỗi đơn vị của từng kênh góp bao nhiêu vào luma?"},
]
