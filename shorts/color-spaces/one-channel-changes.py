"""Choose the equal-size edit that creates the weakest luma contrast."""
KIND = "choice"
SECONDS = 15
SEED = "luma/one-channel-changes"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    level = int(rng.choice([40, 60, 80, 100, 120, 140]))
    step = int(rng.choice([20, 30, 40]))
    weights = [299, 587, 114]
    answer = min(range(3), key=lambda i: step * weights[i])
    return {"level": level, "step": step, "answer": "RGB"[answer]}


def check(p):
    import numpy as np

    old = np.full(3, p["level"])
    edited = old + np.eye(3) * p["step"]
    values = (edited @ [299, 587, 114] + 500) // 1000
    diffs = values - p["level"]
    assert len(set(diffs)) == 3 and "RGB"[int(diffs.argmin())] == p["answer"]


ASK = {
    "en": "Two neighbouring RGB pixels both start at $({{ level }}, {{ level }}, {{ level }})$. Increase one channel of just one pixel by {{ step }}. Which channel creates the weakest edge in BT.601 grayscale?",
    "vi": "Hai điểm ảnh RGB cạnh nhau đều có giá trị $({{ level }}, {{ level }}, {{ level }})$. Tăng một kênh của riêng một điểm thêm {{ step }}. Tăng kênh nào tạo ra chênh lệch mức xám BT.601 nhỏ nhất?",
}
RIGHT = "{{ answer }}"
WRONG = [
    ("R", {"en": "Red has a larger luma weight than blue, so it changes the gray value more.",
           "vi": "Trọng số luma của đỏ lớn hơn của xanh dương, nên đỏ làm mức xám đổi nhiều hơn."}),
    ("G", {"en": "Green has the strongest effect on BT.601 luma, so this gives the biggest edge.",
           "vi": "Xanh lá ảnh hưởng mạnh nhất đến luma BT.601, nên tạo ra chênh lệch lớn nhất."}),
    ({"en": "All three tie.", "vi": "Cả ba như nhau."},
     {"en": "A plain mean would tie. BT.601 gives the channels different weights.",
      "vi": "Lấy trung bình thì cả ba như nhau. BT.601 cho các kênh trọng số khác nhau."}),
]
WHY = {
    "en": "Blue has the smallest luma weight. The same {{ step }}-unit edit in blue therefore changes the gray value least.",
    "vi": "Xanh dương có trọng số luma nhỏ nhất, nên tăng kênh này thêm {{ step }} làm mức xám đổi ít nhất.",
}


HINTS = [
    {"en": "Same change, different BT.601 weights.", "vi": "Cùng mức tăng, khác trọng số BT.601."},
]
