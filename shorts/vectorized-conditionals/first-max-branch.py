"""Apply the RGB-to-HSV branch priority when channels tie."""
KIND = "choice"
SECONDS = 20
SEED = "vector-branches/first-max-branch"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["color-spaces"]


def make(rng):
    ties = [(0, 1), (0, 2), (1, 2)]
    first, second = rng.choice(len(ties), size=2, replace=False).tolist()
    pairs = [ties[first], ties[second]]
    high = rng.choice([0.5, 0.75, 1], size=2).tolist()
    pixels = [[h if i in tied else 0 for i in range(3)] for tied, h in zip(pairs, high)]
    answer = ["RGB"[min(tied)] for tied in pairs]
    last = ["RGB"[max(tied)] for tied in pairs]
    one_branch = last == ["B", "B"]
    mistaken = [answer[0]] * 2 if one_branch else ["B", "B"]
    return {"pixels": pixels, "high": high,
            "ties": [" = ".join("RGB"[i] for i in tied) for tied in pairs],
            "answer": answer, "last": last, "mistaken": mistaken, "one_branch": one_branch}


def check(p):
    import numpy as np

    rgb = np.array(p["pixels"])
    r, g, b = rgb.T
    maximum = np.maximum(np.maximum(r, g), b)
    chosen = np.where(r == maximum, "R", np.where(g == maximum, "G", "B"))
    assert chosen.tolist() == p["answer"]
    assert len({tuple(p[k]) for k in ("answer", "last", "mistaken")}) == 3


ASK = {
    "en": "HSV hue uses the first channel in R, G, B order that equals the largest value. For RGB pixels $({{ pixels[0] | map('num') | join(', ') }})$ and $({{ pixels[1] | map('num') | join(', ') }})$, which channel decides the hue of each?",
    "vi": "Khi tính sắc độ HSV, lấy kênh đầu tiên theo thứ tự R, G, B có giá trị lớn nhất. Với hai điểm ảnh RGB $({{ pixels[0] | map('num') | join(', ') }})$ và $({{ pixels[1] | map('num') | join(', ') }})$, sắc độ của mỗi điểm tính theo kênh nào?",
}
RIGHT = "{{ answer | join(', ') }}"
WRONG = [
    ("{{ last | join(', ') }}", {"en": "That uses the last channel in each tie, instead of the first.",
                                 "vi": "Bạn đã lấy kênh cuối trong mỗi cặp bằng nhau, thay vì kênh đầu."}),
    ("{{ mistaken | join(', ') }}",
     {"en": "{% if one_branch %}The second pixel needs its own channel comparison.{% else %}That is what strict `>` tests give: in a tie neither channel is larger, so the pixel falls through to B. Equality with the maximum is enough here.{% endif %}",
      "vi": "{% if one_branch %}Điểm ảnh thứ hai cần được so các kênh riêng.{% else %}Đó là kết quả khi so bằng dấu `>`: hai kênh bằng nhau thì không kênh nào lớn hơn, nên điểm ảnh rơi xuống nhánh cuối, B. Ở đây chỉ cần bằng giá trị lớn nhất.{% endif %}"}),
]
WHY = {
    "en": "The first pixel ties at ${{ ties[0] }} = {{ high[0] | num }}$, so take {{ answer[0] }}. The second ties at ${{ ties[1] }} = {{ high[1] | num }}$, so take {{ answer[1] }}.",
    "vi": "Ở điểm đầu, ${{ ties[0] }} = {{ high[0] | num }}$ nên lấy {{ answer[0] }}. Ở điểm sau, ${{ ties[1] }} = {{ high[1] | num }}$ nên lấy {{ answer[1] }}.",
}
HINTS = [
    {"en": "Which channels share the maximum in each pixel?", "vi": "Ở mỗi điểm ảnh, những kênh nào cùng lớn nhất?"},
]
