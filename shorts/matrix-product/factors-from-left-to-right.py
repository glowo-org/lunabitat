"""The order of the factors in the product that does several steps at once."""
KIND = "order"
SECONDS = 20
COMPOSER = "Opus 5.6"
COUNT = 10

STEPS_OF = {
    "R": ("turned by $R$", "quay bằng $R$"),
    "S": ("stretched by $S$", "kéo giãn bằng $S$"),
    "F": ("mirrored by $F$", "lật bằng $F$"),
    "K": ("sheared by $K$", "làm trượt bằng $K$"),
}


def make(rng):
    acts = [str(s) for s in rng.permutation(list(STEPS_OF))]  # in the order in which they act
    return {"acts": acts, "en": [STEPS_OF[s][0] for s in acts], "vi": [STEPS_OF[s][1] for s in acts], "factors": acts[::-1]}


def check(p):
    from itertools import permutations

    import numpy as np

    maps = {"R": np.array([[3, -4], [4, 3]]), "S": np.array([[2, 0], [0, 1]]), "F": np.array([[0, 1], [1, 0]]), "K": np.array([[1, 1], [0, 1]])}
    x = np.array([[2, 7], [1, -3]])  # two points, moved step by step
    for s in p["acts"]:
        x = maps[s] @ x
    good = [list(w) for w in permutations(maps) if (np.linalg.multi_dot([maps[s] for s in w]) @ [[2, 7], [1, -3]] == x).all()]
    assert good == [p["factors"]]


ASK = {
    "en": "A picture is first {{ en[0] }}, then {{ en[1] }}, then {{ en[2] }}, and last {{ en[3] }}. One matrix $M$ does it all: each point $x$ goes to $Mx$. Order its factors, the leftmost on top.",
    "vi": "Một bức hình được {{ vi[0] }} trước, rồi {{ vi[1] }}, rồi {{ vi[2] }}, và cuối cùng {{ vi[3] }}. Một ma trận $M$ làm tất cả: nó đưa mỗi điểm $x$ tới $Mx$. Xếp các thừa số của $M$, thừa số ngoài cùng bên trái ở trên cùng.",
}
STEPS = ["${{ factors[%d] }}$" % k for k in range(4)]
WHY = {
    "en": "The vector stands on the right, so the matrix next to it acts first: $M = {{ factors | join }}$. Read from right to left, a product gives its steps in order.",
    "vi": "Vectơ đứng bên phải, nên ma trận sát nó tác động trước: $M = {{ factors | join }}$. Đọc một tích từ phải sang trái thì gặp các bước theo đúng thứ tự.",
}
HINTS = [
    {"en": "After the first step, the point $x$ has become a matrix times $x$. Where does the next matrix go?",
     "vi": "Sau bước đầu, điểm $x$ đã thành một ma trận nhân $x$. Ma trận tiếp theo viết vào đâu?"},
    {"en": "Each new step multiplies the result so far from the left: after two steps you have ${{ acts[1] }}({{ acts[0] }}x)$.",
     "vi": "Mỗi bước mới nhân vào bên trái của kết quả đang có: sau hai bước ta được ${{ acts[1] }}({{ acts[0] }}x)$."},
]
