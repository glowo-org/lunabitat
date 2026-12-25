"""Count slices by the offsets within one window."""
KIND = "number"
SECONDS = 15
SEED = "sliding-windows/each-offset-once"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    k = int(rng.integers(2, 6))
    h, w = rng.choice([2, 3, 4, 5, 6, 7], 2, replace=False).tolist()
    return {"k": k, "h": h, "w": w, "answer": k ** 2, "outputs": h * w}


def check(p):
    from itertools import product

    offsets = list(product(range(p["k"]), repeat=2))
    assert len(offsets) == p["answer"] != p["outputs"]


ASK = {
    "en": "Each slice gathers one fixed position inside every {{ k }} × {{ k }} window. The pooled output will have {{ h }} rows and {{ w }} columns. How many slices do you stack?",
    "vi": "Mỗi lát cắt lấy cùng một vị trí trong tất cả các cửa sổ {{ k }} × {{ k }}. Kết quả pooling có {{ h }} hàng và {{ w }} cột. Cần xếp bao nhiêu lát cắt?",
}
ANSWER = "answer"
SLIPS = [
    ("outputs", {"en": "That counts output positions. One slice already contains a value for every output position.", "vi": "Đó là số vị trí đầu ra. Mỗi lát cắt đã có một giá trị cho từng vị trí đầu ra."}),
    ("k", {"en": "That counts one row of offsets. Each window has {{ k }} such rows.", "vi": "Đó là số vị trí trong một hàng. Mỗi cửa sổ có {{ k }} hàng như vậy."}),
]
WHY = {
    "en": "A window has {{ k }} rows of {{ k }} positions, so you stack {{ k }} × {{ k }} = {{ answer }} slices. Each slice has shape `({{ h }}, {{ w }})`.",
    "vi": "Cửa sổ có {{ k }} hàng, mỗi hàng {{ k }} vị trí, nên bạn xếp {{ k }} × {{ k }} = {{ answer }} lát cắt. Mỗi lát cắt có kích thước `({{ h }}, {{ w }})`.",
}
HINTS = [
    {"en": "Look inside a single window.", "vi": "Nhìn vào bên trong một cửa sổ."},
]
