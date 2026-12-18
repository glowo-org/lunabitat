"""Class IoU from two tiny label maps."""
from draw import canvas

KIND = "number"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


def make(rng):
    common, only_pred, only_true = [(1, 1, 2), (2, 1, 1), (3, 1, 2), (2, 2, 1), (3, 1, 1)][int(rng.integers(5))]
    pairs = [(1, 1)] * common + [(1, 0)] * only_pred + [(0, 1)] * only_true
    union = len(pairs)
    pairs += [(0, 0)] * (8 - union)
    pred, truth = zip(*(pairs[i] for i in rng.permutation(8)))
    return {"pred": pred, "truth": truth, "common": common, "union": union,
            "iou": common / union, "accuracy": (common + 8 - union) / 8,
            "double_count": common / (common + union)}


def check(p):
    import numpy as np

    pred = np.flatnonzero(p["pred"])
    truth = np.flatnonzero(p["truth"])
    assert len(np.intersect1d(pred, truth)) / len(np.union1d(pred, truth)) == p["iou"]
    assert p["iou"] not in (p["accuracy"], p["double_count"])


def figures(p, lang):
    names = ("Prediction", "Ground truth") if lang == "en" else ("Dự đoán", "Nhãn thật")
    figure = canvas(264, 86)
    for x, label, mask in zip((10, 142), names, (p["pred"], p["truth"])):
        figure.label((x + 52, 14), label, upright=True)
        fills = {(i // 4, i % 4): "blue" for i, value in enumerate(mask) if value}
        figure.matrix([mask[:4], mask[4:]], at=(x, 28), cell=26, brackets=False, fills=fills)
    return {"maps": figure}


ASK = {
    "en": "![In row order: prediction {{ pred | join(' ') }}, ground truth {{ truth | join(' ') }}.](figure:maps)\n\nWhat is the IoU for class 1?",
    "vi": "![Đọc theo từng hàng: dự đoán {{ pred | join(' ') }}, nhãn thật {{ truth | join(' ') }}.](figure:maps)\n\nIoU của lớp 1 là bao nhiêu?",
}
ANSWER = "iou"
SLIPS = [
    ("accuracy", {"en": "Pixel accuracy counts the matching zeros, too.", "vi": "Độ chính xác theo điểm ảnh tính cả các điểm ảnh cùng mang nhãn 0."}),
    ("double_count", {"en": "Adding the two class sizes counts the overlap twice.", "vi": "Cộng số điểm ảnh lớp 1 của hai bản đồ thì phần giao bị tính hai lần."}),
]
WHY = {
    "en": "Both maps say 1 at {{ common }} pixel{% if common != 1 %}s{% endif %}, and at least one says 1 at {{ union }} pixels. Divide {{ common }} by {{ union }}.",
    "vi": "Có {{ common }} điểm ảnh mang nhãn 1 ở cả hai bản đồ và {{ union }} điểm ảnh mang nhãn 1 ở ít nhất một bản đồ. Lấy {{ common }} chia cho {{ union }}.",
}
HINTS = [
    {"en": "Only the 1s matter. At how many places do both maps have a 1?", "vi": "Chỉ các số 1 là quan trọng. Có bao nhiêu chỗ mà cả hai bản đồ đều là 1?"},
    {"en": "Now count the places where at least one map has a 1, each place once. Divide the first count by this one.", "vi": "Giờ đếm những chỗ mà ít nhất một bản đồ là 1, mỗi chỗ một lần. Lấy số đếm trước chia cho số này."},
]
