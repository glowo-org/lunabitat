"""Mean IoU when two classes appear in neither label map."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"
COUNT = 9


def make(rng):
    # Right pixels of the two classes; 12 more are confused between them: IoU 0.2, 0.4, 0.6, 0.8.
    diagonal = [int(n) for n in rng.choice([3, 8, 18, 48], size=2, replace=False)]
    a, b = [n / (n + 12) for n in diagonal]
    return {"a": a, "b": b, "diagonal": diagonal, "mean": round((a + b + 2) / 4, 4),
            "omit": round((a + b) / 2, 4), "zero": round((a + b) / 4, 4)}


def check(p):
    from math import isclose
    from statistics import mean

    a, b = p["diagonal"]
    gt = [0] * a + [1] * b + [0, 1] * 6
    pred = [0] * a + [1] * b + [1, 0] * 6
    scores = []
    for c in range(4):
        g = {i for i, label in enumerate(gt) if label == c}
        s = {i for i, label in enumerate(pred) if label == c}
        scores.append(len(g & s) / len(g | s) if g or s else 1)
    assert scores[:2] == [p["a"], p["b"]]
    assert isclose(mean(scores), p["mean"]) and p["mean"] not in (p["omit"], p["zero"])


ASK = {
    "en": "Two classes have IoUs of {{ a }} and {{ b }}. Two more classes appear in neither map, so there is nothing to get wrong there. What is the mean IoU over all four classes?",
    "vi": "Hai lớp có IoU lần lượt là {{ a }} và {{ b }}. Hai lớp còn lại không xuất hiện ở bản đồ nào, nên ở đó không có gì để sai. IoU trung bình của cả bốn lớp là bao nhiêu?",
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
HINTS = [
    {"en": "An IoU runs from 0, nothing right, to 1, nothing wrong. Which one suits a class where there is nothing to get wrong?", "vi": "IoU đi từ 0, không đúng chỗ nào, đến 1, không sai chỗ nào. Lớp không có gì để sai thì hợp với số nào?"},
    {"en": "The absent classes count in the mean like the others. Add four IoUs, then divide by 4.", "vi": "Các lớp vắng mặt cũng được tính vào trung bình như các lớp khác. Cộng bốn IoU rồi chia cho 4."},
]
