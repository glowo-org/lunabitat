"""The weights of a combination, read off a vector with a zero in it."""
from shorts import mix

KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"


def make(rng):
    while True:
        a1 = [int(rng.choice([1, 2])), int(rng.integers(1, 4))]
        a2 = [0, int(rng.choice([1, 2, -1]))]
        c1, c2 = int(rng.choice([2, 3, -1, -2])), int(rng.choice([1, 2, 3, -1, -2]))
        b = [c1 * a1[0], c1 * a1[1] + c2 * a2[1]]
        options = [(c1, c2), (c2, c1), (c1, -c2), (c1, b[1])]
        if len(set(options)) == 4 and b[1] % a2[1] == 0 and b[1] != 0:
            return {"a1": a1, "a2": a2, "b": b, "weights": [list(o) for o in options],
                    "texts": [mix((x, "a_1"), (y, "a_2")) if y else mix((x, "a_1")) for x, y in options]}


def check(p):
    hits = [[c * u + d * v for u, v in zip(p["a1"], p["a2"])] == p["b"] for c, d in p["weights"]]
    assert hits == [True, False, False, False]


ASK = {
    "en": r"$a_1 = {{ a1 | tex }}$, $a_2 = {{ a2 | tex }}$. Which combination gives $b = {{ b | tex }}$?",
    "vi": r"$a_1 = {{ a1 | tex }}$, $a_2 = {{ a2 | tex }}$. Tổ hợp nào cho $b = {{ b | tex }}$?",
}
RIGHT = "${{ texts[0] }}$"
WRONG = [
    ("${{ texts[1] }}$", {"en": "The weights changed places.", "vi": "Hai hệ số bị đổi chỗ."}),
    ("${{ texts[2] }}$", {"en": "Check the sign of the second weight.", "vi": "Xem lại dấu của hệ số thứ hai."}),
    ("${{ texts[3] }}$", {"en": "$a_1$ already adds to the second entry; subtract that part first.", "vi": "$a_1$ đã góp vào phần tử thứ hai rồi; trừ phần đó ra trước."}),
]
WHY = {
    "en": r"$a_2$ starts with 0, so only $a_1$ can make the first entry: that fixes its weight, ${{ weights[0][0] }}$. What is missing in the second entry comes from $a_2$.",
    "vi": r"$a_2$ bắt đầu bằng 0, nên chỉ $a_1$ tạo ra được phần tử thứ nhất: hệ số của nó phải là ${{ weights[0][0] }}$. Phần còn thiếu ở phần tử thứ hai là của $a_2$.",
}
