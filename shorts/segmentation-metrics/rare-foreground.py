"""High pixel accuracy despite missing the entire foreground class."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"
COUNT = 8


def make(rng):
    total, foreground = [(10, 1), (20, 1), (20, 2), (20, 3), (25, 1), (25, 2), (50, 1), (50, 2)][int(rng.integers(8))]
    overlap = 0  # The model predicts only background.
    return {"total": total, "foreground": foreground,
            "accuracy": 100 * (total - foreground) // total,
            "iou": 100 * overlap // foreground}


def check(p):
    import numpy as np

    gt = np.arange(p["total"]) < p["foreground"]
    pred = np.zeros_like(gt)
    accuracy = 100 * np.mean(pred == gt)
    iou = 100 * np.count_nonzero(pred & gt) / np.count_nonzero(pred | gt)
    assert np.isclose(accuracy, p["accuracy"]) and iou == p["iou"]
    assert accuracy != 0 and iou != p["accuracy"]


ASK = {
    "en": "An image has {{ total }} pixels, and only {{ foreground }} of them {{ 'is' if foreground == 1 else 'are' }} foreground. The model predicts background everywhere. Which statements are true? Tick all.",
    "vi": "Trong {{ total }} điểm ảnh có {{ foreground }} điểm ảnh tiền cảnh. Mô hình đoán tất cả là nền. Những câu nào đúng? Chọn tất cả.",
}
RIGHT = [
    {"en": "Pixel accuracy is {{ accuracy }}%.", "vi": "Độ chính xác theo điểm ảnh là {{ accuracy }}%."},
    {"en": "Foreground IoU is {{ iou }}%.", "vi": "IoU của lớp tiền cảnh là {{ iou }}%."},
]
WRONG = [
    ({"en": "Pixel accuracy is 0%.", "vi": "Độ chính xác theo điểm ảnh là 0%."},
     {"en": "Pixel accuracy counts correct background pixels as well.",
      "vi": "Độ chính xác theo điểm ảnh tính cả các điểm ảnh nền được đoán đúng."}),
    ({"en": "Foreground IoU is {{ accuracy }}%.", "vi": "IoU của lớp tiền cảnh là {{ accuracy }}%."},
     {"en": "Correct background predictions add nothing to the foreground overlap.",
      "vi": "Các điểm ảnh nền được đoán đúng không làm tăng phần giao của lớp tiền cảnh."}),
]
WHY = {
    "en": "All background pixels are right, so accuracy is high. The model misses every foreground pixel, so the foreground IoU is zero.",
    "vi": "Mô hình đoán đúng mọi điểm ảnh nền nên độ chính xác cao. Nó bỏ sót toàn bộ tiền cảnh nên IoU của lớp này bằng 0.",
}
HINTS = [
    {"en": "Pixel accuracy counts the correct pixels of both classes. Foreground IoU counts only the foreground. What did the model get right in each case?", "vi": "Độ chính xác theo điểm ảnh đếm các điểm đúng của cả hai lớp. IoU của tiền cảnh chỉ xét tiền cảnh. Mỗi trường hợp mô hình đoán đúng được gì?"},
    {"en": "All {{ total - foreground }} background pixels are right, out of {{ total }}. And how many pixels are foreground in both maps?", "vi": "Cả {{ total - foreground }} điểm ảnh nền đều đúng, trên tổng số {{ total }}. Còn bao nhiêu điểm ảnh là tiền cảnh ở cả hai bản đồ?"},
]
