"""The second weight of a combination, found with the help of a zero."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        a1 = [int(rng.choice([1, 2])), int(rng.integers(1, 4))]
        a2 = [0, int(rng.choice([1, 2, -1]))]
        c1, c2 = int(rng.choice([2, 3, -1, -2])), int(rng.choice([1, 2, 3, -1, -2]))
        b = [c1 * a1[0], c1 * a1[1] + c2 * a2[1]]
        if b[1] == 0 or b[1] % a2[1]:
            continue
        share = b[1] // a2[1]  # forgetting what a_1 already adds to the second entry
        if len({c2, c1, -c2, share}) == 4:
            return {"a1": a1, "a2": a2, "b": b, "c1": c1, "c2": c2, "flipped": -c2, "share": share, "part": c1 * a1[1]}


def check(p):
    import numpy as np

    weights = np.linalg.solve(np.array([p["a1"], p["a2"]], float).T, p["b"])
    assert np.allclose(weights, [p["c1"], p["c2"]])


ASK = {
    "en": r"$a_1 = {{ a1 | tex }}$, $a_2 = {{ a2 | tex }}$ and $c_1 a_1 + c_2 a_2 = {{ b | tex }}$. What is $c_2$?",
    "vi": r"$a_1 = {{ a1 | tex }}$, $a_2 = {{ a2 | tex }}$ và $c_1 a_1 + c_2 a_2 = {{ b | tex }}$. $c_2$ bằng bao nhiêu?",
}
ANSWER = "c2"
SLIPS = [
    ("c1", {"en": "That is $c_1$.", "vi": "Đó là $c_1$."}),
    ("share", {"en": "$a_1$ already adds to the second entry; subtract that part first.", "vi": "$a_1$ đã góp vào phần tử thứ hai rồi; trừ phần đó ra trước."}),
    ("flipped", {"en": "Check the sign.", "vi": "Xem lại dấu."}),
]
WHY = {
    "en": r"$a_2$ starts with 0, so the first entry is all $a_1$: $c_1 = {{ c1 }}$. That puts ${{ part }}$ into the second entry, and $a_2$ makes up the rest.",
    "vi": r"$a_2$ bắt đầu bằng 0, nên phần tử thứ nhất hoàn toàn do $a_1$: $c_1 = {{ c1 }}$. Nó góp ${{ part }}$ vào phần tử thứ hai, và $a_2$ bù phần còn lại.",
}
HINTS = [
    {"en": "Look only at the first entries. Which of the two vectors adds nothing there?", "vi": "Chỉ nhìn các phần tử thứ nhất. Vectơ nào trong hai vectơ không góp gì ở đó?"},
    {"en": "So the first entries alone give $c_1$. Then see how much $c_1 a_1$ leaves missing in the second entry.", "vi": "Vậy chỉ riêng các phần tử thứ nhất đã cho $c_1$. Rồi xem $c_1 a_1$ còn để thiếu bao nhiêu ở phần tử thứ hai."},
]
