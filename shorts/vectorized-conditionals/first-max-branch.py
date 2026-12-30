"""Resolve overlapping maximum masks in nested NumPy branches."""
KIND = "choice"
SECONDS = 20
SEED = "vector-branches/first-max-branch"
COMPOSER = "GPT-6.2 Sol"

def make(rng):
    pairs = [(True, True), (True, False), (False, True), (False, False)]
    a, b = zip(*(pairs[i] for i in rng.permutation(len(pairs))))
    labels = [(1 if x else 2 if y else 3) for x, y in zip(a, b)]
    reversed_order = [(2 if y else 1 if x else 3) for x, y in zip(a, b)]
    exclude_ties = [3 if x and y else value for x, y, value in zip(a, b, labels)]
    return {"a": list(a), "b": list(b), "answer": labels, "later": reversed_order,
            "strict": exclude_ties, "tie": list(zip(a, b)).index((True, True))}


def check(p):
    import numpy as np

    a, b = (np.array(p[k]) for k in ("a", "b"))
    assert np.where(a, 1, np.where(b, 2, 3)).tolist() == p["answer"]
    assert np.where(b, 2, np.where(a, 1, 3)).tolist() == p["later"]
    assert np.where(a | b, np.where(a & b, 3, np.where(a, 1, 2)), 3).tolist() == p["strict"]


ASK = {
    "en": "For four RGB pixels, `a = {{ a }}` marks where red equals the maximum, and `b = {{ b }}` does the same for green. What does `np.where(a, 1, np.where(b, 2, 3))` return?",
    "vi": "Với bốn điểm ảnh RGB, `a = {{ a }}` đánh dấu nơi kênh đỏ bằng giá trị lớn nhất. `b = {{ b }}` đánh dấu tương tự cho kênh xanh lục. `np.where(a, 1, np.where(b, 2, 3))` trả về gì?",
}
RIGHT = "`{{ answer }}`"
WRONG = [
    ("`{{ later }}`", {"en": "At the tie, the outer where picks 1, even though the inner where produces 2.",
                      "vi": "Khi cả hai mask cùng đúng, hàm where bên ngoài chọn 1 dù hàm bên trong cho 2."}),
    ("`{{ strict }}`", {"en": "Both masks are true at the tie. The pixel does not fall through to 3.",
                       "vi": "Ở chỗ bằng nhau, cả hai mask đều đúng. Điểm ảnh đó không rơi vào nhánh cho giá trị 3."}),
]
WHY = {
    "en": "At index {{ tie }}, both masks are true. The outer where takes 1 there and uses the inner result only at positions where `a` is false.",
    "vi": "Tại chỉ số {{ tie }}, cả hai mask đều đúng. Hàm where bên ngoài chọn 1 ở đó, và chỉ dùng kết quả bên trong tại những vị trí `a` sai.",
}

HINTS = [
    {"en": "Where do the two masks overlap?", "vi": "Hai mask cùng đúng ở điểm ảnh nào?"},
]
