"""Mean IoU when two classes appear in neither label map."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
COUNT = 9


def make(rng):
    diagonal = [int(rng.choice([2, 6, 18])) for _ in range(2)]
    a, b = [n / (n + 6) for n in diagonal]
    return {"a": a, "b": b, "diagonal": diagonal, "mean": (a + b + 2) / 4,
            "omit": (a + b) / 2, "zero": (a + b) / 4}


def check(p):
    from statistics import mean

    a, b = p["diagonal"]
    gt = [0] * a + [1] * b + [0, 1] * 3
    pred = [0] * a + [1] * b + [1, 0] * 3
    scores = []
    for c in range(4):
        g = {i for i, label in enumerate(gt) if label == c}
        s = {i for i, label in enumerate(pred) if label == c}
        scores.append(len(g & s) / len(g | s) if g or s else 1)
    assert scores[:2] == [p["a"], p["b"]]
    assert mean(scores) == p["mean"] and p["mean"] not in (p["omit"], p["zero"])


ASK = {
    "en": "Two classes have IoUs of {{ a }} and {{ b }}. Two more classes appear in neither map. What is the mean IoU over all four classes?",
    "vi": "Hai lớp có IoU lần lượt là {{ a }} và {{ b }}. Hai lớp còn lại không xuất hiện ở bản đồ nào. IoU trung bình của cả bốn lớp là bao nhiêu?",
}
ANSWER = "mean"
SLIPS = [
    ("omit", {"en": "The question includes the two absent classes in the mean.", "vi": "Đề bài tính trung bình trên cả hai lớp vắng mặt."}),
    ("zero", {"en": "A class missing from both maps has IoU 1.", "vi": "Lớp vắng mặt ở cả hai bản đồ có IoU bằng 1."}),
]
WHY = {
    "en": "Each absent class has IoU 1, giving $({{ a }} + {{ b }} + 1 + 1)/4 = {{ mean }}$.",
    "vi": "Mỗi lớp vắng mặt có IoU bằng 1, nên trung bình là $({{ a }} + {{ b }} + 1 + 1)/4 = {{ mean }}$.",
}
