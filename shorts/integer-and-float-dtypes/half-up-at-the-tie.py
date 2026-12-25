"""Find what to add before an integer division so that it rounds an exact half up."""
KIND = "number"
SECONDS = 15
SEED = "dtype-care/half-up-at-the-tie"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 10


def make(rng):
    d = int(rng.choice([8, 10, 16, 20, 32, 64, 100, 128, 200, 1000]))
    return {"d": d, "answer": d // 2, "full": d, "ceil": d - 1, "under": d // 2 - 1}


def check(p):
    from fractions import Fraction
    from math import floor

    d = p["d"]
    want = [floor(Fraction(w, d) + Fraction(1, 2)) for w in range(3 * d)]
    good = [c for c in range(2 * d) if [(w + c) // d for w in range(3 * d)] == want]
    assert good == [p["answer"]]
    assert len({p["answer"], p["full"], p["ceil"], p["under"]}) == 4


ASK = {
    "en": "For any integer `w`, `(w + c) // {{ d }}` should give `w` divided by {{ d }}, rounded to the nearest integer, an exact half going up. Which integer must `c` be?",
    "vi": "Với mọi số nguyên `w`, `(w + c) // {{ d }}` cần cho kết quả của `w` chia cho {{ d }}, làm tròn đến số nguyên gần nhất, đúng nửa thì làm tròn lên. `c` phải là số nguyên nào?",
}
ANSWER = "answer"
SLIPS = [
    ("full", {"en": "That adds 1 to every result, even when nothing is left over.", "vi": "Như vậy kết quả nào cũng tăng thêm 1, kể cả khi chia hết."}),
    ("ceil", {"en": "That rounds up as soon as anything is left over, not only from a half on.", "vi": "Như vậy cứ có số dư là làm tròn lên, không chỉ từ nửa trở lên."}),
    ("under", {"en": "Then an exact half still goes down: the remainder only reaches {{ d - 1 }}.", "vi": "Như vậy đúng nửa vẫn bị làm tròn xuống: số dư chỉ lên tới {{ d - 1 }}."}),
]
WHY = {
    "en": "`//` rounds down. A remainder of {{ answer }} is exactly half of {{ d }}, and adding {{ answer }} brings it to {{ d }}, the next integer. A smaller remainder does not get there.",
    "vi": "`//` làm tròn xuống. Số dư {{ answer }} đúng bằng nửa của {{ d }}, cộng thêm {{ answer }} thì đủ {{ d }}, tức là lên số nguyên kế tiếp. Số dư nhỏ hơn thì không đủ.",
}
HINTS = [
    {"en": "Which remainder should just reach the next integer?", "vi": "Số dư nào phải vừa đủ để lên số nguyên kế tiếp?"},
]
