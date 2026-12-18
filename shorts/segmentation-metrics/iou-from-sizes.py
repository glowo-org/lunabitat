"""IoU from the sizes and the overlap of two foreground masks."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


def make(rng):
    union = int(rng.choice([4, 5, 8, 10, 20]))
    common = int(rng.integers(1, union - 1))
    only_pred = int(rng.integers(1, union - common))
    pred, truth = common + only_pred, union - only_pred
    return {"pred": pred, "truth": truth, "common": common, "union": union, "iou": common / union,
            "dice": 2 * common / (pred + truth), "twice": common / (pred + truth)}


def check(p):
    import numpy as np

    pred = np.arange(p["pred"])
    truth = np.arange(p["pred"] - p["common"], p["pred"] - p["common"] + p["truth"])
    assert len(np.intersect1d(pred, truth)) == p["common"]
    assert len(np.intersect1d(pred, truth)) / len(np.union1d(pred, truth)) == p["iou"]


ASK = {
    "en": "The predicted mask has {{ pred }} foreground pixels, the true mask has {{ truth }}, and they share {{ common }}. What is the foreground IoU?",
    "vi": "Mask dự đoán có {{ pred }} điểm ảnh tiền cảnh, mask thật có {{ truth }}, và hai mask có chung {{ common }}. IoU của tiền cảnh bằng bao nhiêu?",
}
ANSWER = "iou"
SLIPS = [
    ("twice", {"en": "Adding the two sizes counts the shared pixels twice. Take them off once.", "vi": "Cộng hai kích thước thì các điểm ảnh chung bị tính hai lần. Trừ chúng đi một lần."}),
    ("dice", {"en": "That is Dice, another score: twice the overlap over the sum of the two sizes.", "vi": "Đó là Dice, một thang điểm khác: hai lần phần giao chia cho tổng hai kích thước."}),
]
WHY = {
    "en": "The union is ${{ pred }} + {{ truth }} - {{ common }} = {{ union }}$, so the IoU is ${{ common }} / {{ union }} = {{ iou | num }}$.",
    "vi": "Phần hợp là ${{ pred }} + {{ truth }} - {{ common }} = {{ union }}$, nên IoU là ${{ common }} / {{ union }} = {{ iou | num }}$.",
}
HINTS = [
    {"en": "IoU divides the shared pixels by all the pixels that are in at least one of the masks. How many are those?", "vi": "IoU lấy số điểm ảnh chung chia cho số điểm ảnh có ở ít nhất một mask. Có bao nhiêu điểm ảnh như vậy?"},
    {"en": "${{ pred }} + {{ truth }}$ counts the {{ common }} shared pixel{{ 's' if common > 1 }} twice. Correct that, then divide.", "vi": "${{ pred }} + {{ truth }}$ đếm {{ common }} điểm ảnh chung tới hai lần. Sửa lại chỗ đó rồi chia."},
]
