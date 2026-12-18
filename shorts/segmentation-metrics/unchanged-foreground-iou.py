"""Edits that preserve the IoU of a foreground class."""
KIND = "multi"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    common, wrong, extra = [int(v) for v in rng.integers(1, 4, size=3)]
    union = common + 2 * wrong
    edits = [(common, union), (common, union), (common + extra, union + extra), (common, union + extra)]
    stays = [i for i, (a, b) in enumerate(edits) if a * union == b * common]
    changes = [i for i in range(len(edits)) if i not in stays]
    pixels = "pixel" if extra == 1 else "pixels"
    predictions = "prediction" if extra == 1 else "predictions"
    edits_text = [
        {"en": "Swap the two maps.", "vi": "Đổi chỗ hai bản đồ."},
        {"en": f"Add {extra} background {pixels} to both maps.", "vi": f"Thêm {extra} điểm ảnh nền vào cả hai bản đồ."},
        {"en": f"Add {extra} matching foreground {pixels} to both maps.", "vi": f"Thêm {extra} điểm ảnh tiền cảnh ở cùng vị trí trên hai bản đồ."},
        {"en": f"Change {extra} correct background {predictions} to foreground.", "vi": f"Đổi dự đoán của {extra} điểm ảnh nền đang đúng thành tiền cảnh."},
    ]
    return {"common": common, "wrong": wrong, "extra": extra, "edits": edits_text,
            "stays": stays, "changes": changes}


def check(p):
    from fractions import Fraction

    common, wrong, extra = p["common"], p["wrong"], p["extra"]
    pred = set(range(common + wrong))
    gt = set(range(wrong, common + 2 * wrong))
    added = set(range(common + 2 * wrong, common + 2 * wrong + extra))

    def iou(a, b):
        return Fraction(len(a & b), len(a | b))

    edits = [(gt, pred), (pred, gt), (pred | added, gt | added), (pred | added, gt)]
    assert [i for i, masks in enumerate(edits) if iou(*masks) == iou(pred, gt)] == p["stays"]
    assert [i for i, masks in enumerate(edits) if iou(*masks) != iou(pred, gt)] == p["changes"] == [2, 3]


ASK = {
    "en": "For foreground pixels, the model gets {{ common }} right and misses {{ wrong }}. It has {{ wrong }} false positive{% if wrong != 1 %}s{% endif %} and plenty of correct background pixels. Which edits leave foreground IoU unchanged? Tick all.",
    "vi": "Mô hình đoán đúng {{ common }} điểm tiền cảnh và bỏ sót {{ wrong }} điểm. Nó đoán nhầm {{ wrong }} điểm nền thành tiền cảnh, còn nhiều điểm nền đoán đúng. Thay đổi nào giữ nguyên IoU tiền cảnh? Chọn tất cả.",
}
RIGHT = [{"en": "{{ edits[stays[%d]].en }}" % i, "vi": "{{ edits[stays[%d]].vi }}" % i} for i in range(2)]
WRONG = [
    ({"en": "{{ edits[changes[0]].en }}", "vi": "{{ edits[changes[0]].vi }}"},
     {"en": "Adding the same positive count to the intersection and the larger union raises this IoU.",
      "vi": "Cộng cùng một số vào phần giao và phần hợp lớn hơn sẽ làm IoU này tăng."}),
    ({"en": "{{ edits[changes[1]].en }}", "vi": "{{ edits[changes[1]].vi }}"},
     {"en": "A false positive grows only the union, so IoU falls.",
      "vi": "Một điểm ảnh nền bị đoán nhầm chỉ làm phần hợp lớn thêm, nên IoU giảm."}),
]
WHY = {
    "en": "Swapping the maps preserves both the overlap and the union. Extra pixels that are background in both maps enter neither.",
    "vi": "Đổi chỗ hai bản đồ giữ nguyên cả phần giao lẫn phần hợp. Những điểm ảnh thêm vào mà cả hai bản đồ đều đánh dấu là nền không thuộc phần nào.",
}
