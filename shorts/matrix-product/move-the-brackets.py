"""What may change in a product of four matrices: the brackets, never the order."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 8

SAME = ["{a}({b}{c}){d}", "(({a}{b}){c}){d}", "{a}({b}({c}{d}))"]


def make(rng):
    a, b, c, d = str(rng.choice(["ABCD", "PQRS", "KLMN"]))
    out = int(rng.integers(3))
    fill = lambda form: form.format(a=a, b=b, c=c, d=d)  # noqa: E731
    return {"names": [a, b, c, d], "given": fill("({a}{b})({c}{d})"), "right": [fill(f) for k, f in enumerate(SAME) if k != out],
            "wrong": [fill("({a}{c})({b}{d})"), fill("({c}{d})({a}{b})"), fill("({b}{a})({d}{c})")]}


def check(p):
    import re

    import numpy as np

    rng = np.random.default_rng(1)
    scope = {n: rng.integers(-4, 5, (3, 3)) for n in p["names"]}
    value = lambda text: eval(re.sub(r"(?<=[A-Z)])(?=[A-Z(])", "@", text), {"__builtins__": {}}, scope)  # noqa: E731
    want = value(p["given"])
    assert [bool((value(t) == want).all()) for t in p["right"] + p["wrong"]] == [True, True, False, False, False]


ASK = {
    "en": "${{ names | join(', ') }}$ are square matrices of the same size. Which products always equal ${{ given }}$? Tick all.",
    "vi": "${{ names | join(', ') }}$ là các ma trận vuông cùng kích thước. Những tích nào luôn bằng ${{ given }}$? Chọn tất cả.",
}
RIGHT = ["${{ right[0] }}$", "${{ right[1] }}$"]
WRONG = [
    ("${{ wrong[0] }}$", {"en": "${{ wrong[0] }}$: ${{ names[1] }}$ and ${{ names[2] }}$ changed places.", "vi": "${{ wrong[0] }}$: ${{ names[1] }}$ và ${{ names[2] }}$ bị đổi chỗ."}),
    ("${{ wrong[1] }}$", {"en": "${{ wrong[1] }}$: the two halves changed places, so other maps act first.", "vi": "${{ wrong[1] }}$: hai nửa bị đổi chỗ, nên các ánh xạ khác tác động trước."}),
    ("${{ wrong[2] }}$", {"en": "${{ wrong[2] }}$: inside each pair, the two factors changed places.", "vi": "${{ wrong[2] }}$: trong mỗi cặp, hai thừa số bị đổi chỗ."}),
]
WHY = {
    "en": "You may move the brackets, but not the factors. Read without its brackets, a product must still say ${{ names | join }}$.",
    "vi": "Bạn được dời dấu ngoặc, nhưng không được đổi chỗ các thừa số. Bỏ hết dấu ngoặc đi, tích vẫn phải đọc là ${{ names | join }}$.",
}
HINTS = [
    {"en": "Matrices do not follow every rule of numbers. What may you move freely: the brackets, the factors, or both?",
     "vi": "Ma trận không theo mọi quy tắc của số. Bạn được dời thoải mái cái gì: dấu ngoặc, thừa số, hay cả hai?"},
    {"en": "Cover the brackets in each product, and compare the order of its letters with the order in ${{ given }}$.",
     "vi": "Che các dấu ngoặc trong mỗi tích đi, rồi so thứ tự các chữ cái với thứ tự trong ${{ given }}$."},
]
