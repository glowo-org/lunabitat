"""What two arrows can reach: a line when they are parallel, the plane when not."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"
COUNT = 10


def make(rng):
    while True:
        a1 = [int(v) for v in rng.choice([-3, -2, -1, 1, 2, 3], 2)]
        flat = bool(rng.integers(2))
        k = int(rng.choice([-2, 2, 3, -1]))
        a2 = [k * a1[0], k * a1[1]] if flat else [k * a1[0], -k * a1[1]]
        if max(map(abs, a2)) <= 9:
            return {"a1": a1, "a2": a2, "flat": flat, "k": k}


def check(p):
    (a, b), (c, d) = p["a1"], p["a2"]
    assert (a * d - b * c == 0) == p["flat"]


ASK = {
    "en": r"$a_1 = {{ a1 | tex }}$ and $a_2 = {{ a2 | tex }}$. All the combinations $c_1 a_1 + c_2 a_2$ together fill…",
    "vi": r"$a_1 = {{ a1 | tex }}$ và $a_2 = {{ a2 | tex }}$. Tất cả các tổ hợp $c_1 a_1 + c_2 a_2$ gộp lại lấp đầy…",
}
PLANE = {"en": "the whole plane", "vi": "cả mặt phẳng"}
LINE = {"en": "a line through the origin", "vi": "một đường thẳng qua gốc toạ độ"}
RIGHT = {lang: "{% if flat %}" + LINE[lang] + "{% else %}" + PLANE[lang] + "{% endif %}" for lang in LINE}
WRONG = [
    ({lang: "{% if flat %}" + PLANE[lang] + "{% else %}" + LINE[lang] + "{% endif %}" for lang in LINE},
     {"en": "{% if flat %}Look again: one is a multiple of the other.{% else %}Look again: neither is a multiple of the other.{% endif %}",
      "vi": "{% if flat %}Nhìn lại: vectơ này là bội của vectơ kia.{% else %}Nhìn lại: không vectơ nào là bội của vectơ kia.{% endif %}"}),
    ({"en": "only the part between the two arrows", "vi": "chỉ phần nằm giữa hai mũi tên"},
     {"en": "The weights may be negative or large, so nothing stops at the arrow tips.", "vi": "Hệ số có thể âm hoặc rất lớn, nên không có gì dừng lại ở đầu mũi tên."}),
]
WHY = {
    "en": r"{% if flat %}$a_2 = {{ '-' if k == -1 else k }}\,a_1$, so every step along $a_2$ is also a step along $a_1$: you never leave that line.{% else %}The two point along different lines, so together they reach every point.{% endif %}",
    "vi": r"{% if flat %}$a_2 = {{ '-' if k == -1 else k }}\,a_1$, nên mỗi bước dọc theo $a_2$ cũng là một bước dọc theo $a_1$: bạn không bao giờ rời khỏi đường thẳng đó.{% else %}Hai vectơ nằm trên hai đường thẳng khác nhau, nên cùng nhau chúng tới được mọi điểm.{% endif %}",
}
HINTS = [
    {"en": "Can you get $a_2$ by multiplying $a_1$ by one number?", "vi": "Có thể nhân $a_1$ với một số để được $a_2$ không?"},
    {"en": "The weights may be negative or very large. Where can you get if both arrows lie on one line, and where if they do not?", "vi": "Các hệ số có thể âm hoặc rất lớn. Bạn tới được đâu nếu hai mũi tên cùng nằm trên một đường thẳng, và tới đâu nếu không?"},
]
