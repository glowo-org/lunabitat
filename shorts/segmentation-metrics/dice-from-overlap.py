"""Dice from the sizes and overlap of two foreground masks."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    total = int(rng.choice([8, 10, 16, 20]))
    common = int(rng.integers(1, total // 2 - 1))
    pred = int(rng.integers(common + 1, total - common))
    return {"pred": pred, "truth": total - pred, "common": common,
            "dice": 2 * common / total, "iou": common / (total - common),
            "half": common / total}


def check(p):
    import numpy as np

    pred = np.arange(p["pred"])
    truth = np.arange(p["pred"] - p["common"], p["pred"] - p["common"] + p["truth"])
    # Dice is the harmonic mean of precision and recall for a nonempty overlap.
    precision = np.isin(pred, truth).mean()
    recall = np.isin(truth, pred).mean()
    assert np.isclose(2 / (1 / precision + 1 / recall), p["dice"])
    assert p["dice"] not in (p["iou"], p["half"])


ASK = {
    "en": "The predicted mask has {{ pred }} foreground pixels and the true mask has {{ truth }}. They share {{ common }}. What is their Dice score?",
    "vi": "Mặt nạ dự đoán có {{ pred }} điểm ảnh tiền cảnh, mặt nạ thật có {{ truth }}. Hai mặt nạ trùng nhau ở {{ common }} điểm ảnh tiền cảnh. Điểm Dice là bao nhiêu?",
}
ANSWER = "dice"
SLIPS = [
    ("iou", {"en": "Dividing the overlap by the union gives IoU.", "vi": "Chia phần giao cho phần hợp thì ra IoU."}),
    ("half", {"en": "Dice counts each overlapping pixel twice in the numerator.", "vi": "Tử số của Dice tính mỗi điểm ảnh thuộc phần giao hai lần."}),
]
WHY = {
    "en": "Dice doubles the overlap and divides by the sum of the two mask sizes: $2 \\times {{ common }}/({{ pred }} + {{ truth }}) = {{ dice }}$.",
    "vi": "Điểm Dice bằng hai lần số điểm ảnh chung chia cho tổng số điểm ảnh tiền cảnh của hai mặt nạ: $2 \\times {{ common }}/({{ pred }} + {{ truth }}) = {{ dice }}$.",
}
