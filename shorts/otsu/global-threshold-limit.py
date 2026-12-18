"""A shared gray level prevents a perfect global threshold."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    top = int(rng.integers(12, 230))
    background = [top - 2, top]
    candidates = [[top, top + 4], [top + 1, top + 4], [top + 2, top + 9]]
    impossible, possible = [], []
    for pair in candidates:
        (impossible if min(pair) <= max(background) else possible).append(pair)
    return {"background": background, "right": impossible[0], "wrong": possible, "shared": top}


def check(p):
    import numpy as np

    pairs = [p["right"], *p["wrong"]]
    for pair, expected in zip(pairs, [False, True, True]):
        pixels = np.array([*p["background"], *pair])
        truth = [False, False, True, True]
        assert any((pixels > t).tolist() == truth for t in range(256)) == expected


ASK = {
    "en": "The only background values are {{ background | join(' and ') }}. Object pixel values must be above the threshold. Which pair of object values makes a perfect split impossible?",
    "vi": "Nền chỉ có hai mức xám {{ background | join(' và ') }}. Điểm ảnh của vật phải lớn hơn ngưỡng. Với cặp giá trị nào của vật thì không thể tách đúng hoàn toàn?",
}
RIGHT = "{{ right | join(', ') }}"
WRONG = [
    ("{{ wrong[0] | join(', ') }}",
     {"en": "A gap of one gray level is enough when the brightest background value can be the threshold.",
      "vi": "Chênh một mức xám là đủ vì có thể chọn giá trị nền sáng nhất làm ngưỡng."}),
    ("{{ wrong[1] | join(', ') }}",
     {"en": "A range of object values is fine when even the darkest object pixel is brighter than the background.",
      "vi": "Vật có thể có nhiều mức xám, miễn là điểm ảnh tối nhất của vật vẫn sáng hơn mọi điểm ảnh nền."}),
]
WHY = {
    "en": "The background and the object both have a pixel of value {{ shared }}. One global threshold puts equal values into the same class.",
    "vi": "Cả nền lẫn vật đều có điểm ảnh mang giá trị {{ shared }}. Một ngưỡng chung sẽ xếp các điểm ảnh có cùng giá trị vào cùng một lớp.",
}
