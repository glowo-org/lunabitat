"""The length of a Gaussian kernel from its sigma."""
KIND = "number"
SECONDS = 12
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 9


def make(rng):
    sigma = float(rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5]))
    tenths = round(sigma * 30)  # 3 sigma in tenths, so that 3 * 1.2 does not round up on its own
    r = -(-tenths // 10)
    return {"sigma": f"{sigma:g}", "r": r, "answer": 2 * r + 1, "even": 2 * r}


def check(p):
    import math
    from fractions import Fraction

    assert p["r"] == math.ceil(3 * Fraction(p["sigma"])) and p["answer"] == len(range(-p["r"], p["r"] + 1))


ASK = {
    "en": r"You cut a Gaussian with $\sigma = {{ sigma }}$ at radius $r = \lceil 3\sigma \rceil$. How many taps does the 1D kernel have?",
    "vi": r"Bạn cắt một Gauss có $\sigma = {{ sigma }}$ tại bán kính $r = \lceil 3\sigma \rceil$. Kernel 1D có bao nhiêu hệ số?",
}
ANSWER = "answer"
SLIPS = [
    ("even", {"en": "The centre tap is missing: $2r + 1$.", "vi": "Thiếu hệ số ở tâm: $2r + 1$."}),
    ("r", {"en": "That is the radius. The kernel reaches that far on both sides.", "vi": "Đó là bán kính. Kernel trải ra chừng đó về cả hai phía."}),
]
WHY = {
    "en": r"$r = \lceil 3 \cdot {{ sigma }} \rceil = {{ r }}$, and the kernel runs from $-r$ to $r$: $2 \cdot {{ r }} + 1 = {{ answer }}$ taps.",
    "vi": r"$r = \lceil 3 \cdot {{ sigma }} \rceil = {{ r }}$, và kernel chạy từ $-r$ tới $r$: $2 \cdot {{ r }} + 1 = {{ answer }}$ hệ số.",
}
HINTS = [
    {"en": "The radius only says how far the kernel reaches on one side of the centre. What else belongs to it?", "vi": "Bán kính chỉ cho biết kernel trải ra bao xa về một phía của tâm. Kernel còn gồm những gì nữa?"},
    {"en": "Here $r = {{ r }}$. Count all the whole positions from $-{{ r }}$ to ${{ r }}$.", "vi": "Ở đây $r = {{ r }}$. Hãy đếm mọi vị trí nguyên từ $-{{ r }}$ tới ${{ r }}$."},
]
