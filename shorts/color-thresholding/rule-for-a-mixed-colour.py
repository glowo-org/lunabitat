'Choose a contrast score that requires both target channels to stand out.'
KIND = 'choice'
SECONDS = 20
SEED = 'color-segmentation/rule-for-a-mixed-colour'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 10


def make(rng):
    weak = int(rng.integers(2, 7))
    channels = str(rng.choice(["RGB", "RBG", "GBR"]))
    a, b, other = ["RGB".index(c) for c in channels]
    require_both = bool(rng.integers(2))
    def rgb(x, y, z):
        pixel = [0, 0, 0]
        pixel[a], pixel[b], pixel[other] = x, y, z
        return [v / 10 for v in pixel]

    colors = [rgb(10, weak, 1), rgb(10, 0, 2), rgb(0, 10, 2), rgb(10, 10, 10)]
    operators = ["min", "max"] if require_both else ["max", "min"]
    pair = f"{channels[0]},{channels[1]}"
    scores = [rf"$\{op}({pair}) - {channels[2]}$" for op in operators]
    return {"rgb": colors, "pair": [channels[0], channels[1]], "other": channels[2],
            "both": require_both, "key": operators[0], "scores": scores}


def check(p):
    import numpy as np

    colors = np.array(p["rgb"])
    pair = colors[:, ["RGB".index(c) for c in p["pair"]]]
    competing = colors[:, "RGB".index(p["other"])]
    scores = {"min": pair.min(axis=1) - competing, "max": pair.max(axis=1) - competing,
              "sum": pair.sum(axis=1) - competing, "product": pair.prod(axis=1)}
    expected = [True, not p["both"], not p["both"], False]
    assert [name for name, score in scores.items() if (score > 0).tolist() == expected] == [p["key"]]


ASK = {
    'en': 'Keep RGB $({{ rgb[0] | join(", ") }})$. {% if both %}Reject{% else %}Also keep{% endif %} $({{ rgb[1] | join(", ") }})$ and $({{ rgb[2] | join(", ") }})$. Reject white $(1,1,1)$. Which score gives these decisions when you keep positive scores?',
    'vi': 'Giữ điểm ảnh RGB $({{ rgb[0] | join(", ") }})$. {% if both %}Loại{% else %}Giữ thêm{% endif %} $({{ rgb[1] | join(", ") }})$ và $({{ rgb[2] | join(", ") }})$. Loại trắng $(1,1,1)$. Nếu giữ điểm ảnh có điểm số dương, dùng công thức nào?',
}
RIGHT = "{{ scores[0] }}"
WRONG = [
    ("{{ scores[1] }}",
     {"en": "{% if both %}One strong channel would get through on its own.{% else %}One strong channel alone would be dropped.{% endif %}",
      "vi": "{% if both %}Một kênh cao đứng riêng cũng lọt qua.{% else %}Điểm ảnh chỉ có một kênh cao sẽ bị loại.{% endif %}"}),
    ("${{ pair[0] }} + {{ pair[1] }} - {{ other }}$",
     {"en": "The sum exceeds the third channel even in white.",
      "vi": "Tổng vẫn vượt kênh thứ ba ngay cả ở màu trắng."}),
    (r"${{ pair[0] }} \cdot {{ pair[1] }}$",
     {"en": "The product is positive in white, so white gets through.",
      "vi": "Tích dương ở điểm ảnh trắng nên màu trắng cũng lọt qua."}),
]
WHY = {
    'en': 'Subtract ${{ other }}$ from the {% if both %}smaller{% else %}larger{% endif %} of ${{ pair[0] }}$ and ${{ pair[1] }}$. {% if both %}Both channels must beat ${{ other }}$.{% else %}One winning channel is enough.{% endif %} White gives zero.',
    'vi': 'Lấy giá trị {% if both %}nhỏ hơn{% else %}lớn hơn{% endif %} trong ${{ pair[0] }}$ và ${{ pair[1] }}$, rồi trừ ${{ other }}$. {% if both %}Cả hai kênh cần vượt ${{ other }}$.{% else %}Chỉ cần một kênh vượt ${{ other }}$.{% endif %} Màu trắng cho điểm 0.',
}

HINTS = [
    {'en': 'Check a pixel with one channel missing, then white.', 'vi': 'Xét điểm ảnh có một kênh bằng 0, rồi xét màu trắng.'},
]
