"""Edits that preserve the IoU of a foreground class."""
KIND = "multi"
SECONDS = 30
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


# What each edit does to (intersection, union), its text and, for those that change the IoU, its slip.
SAME = {
    "swap": ({"en": "Swap the prediction and the ground truth.", "vi": "Đổi chỗ dự đoán và nhãn thật."}, None),
    "background": ({"en": "Add {n} pixel{s} that {are} background in both maps.", "vi": "Thêm {n} điểm ảnh là nền ở cả hai bản đồ."}, None),
    "copies": ({"en": "Replace every pixel by two copies in both maps.", "vi": "Thay mỗi điểm ảnh bằng hai bản sao ở cả hai bản đồ."}, None),
}
CHANGED = {
    "match": ({"en": "Add {n} pixel{s} that {are} foreground in both maps.", "vi": "Thêm {n} điểm ảnh là tiền cảnh ở cả hai bản đồ."},
              {"en": "The overlap and the union grow by the same number, not by the same factor, so IoU rises.",
               "vi": "Phần giao và phần hợp cùng tăng một số điểm ảnh, không phải cùng tăng một số lần, nên IoU tăng."}),
    "false": ({"en": "Predict foreground at {n} more background pixel{s}.", "vi": "Đoán thêm {n} điểm ảnh nền thành tiền cảnh."},
              {"en": "New false positives grow only the union, so IoU falls.",
               "vi": "Điểm ảnh nền bị đoán nhầm chỉ làm phần hợp lớn thêm, nên IoU giảm."}),
    "found": ({"en": "Predict foreground at one of the missed pixels.", "vi": "Đoán đúng thêm một điểm ảnh từng bị bỏ sót."},
              {"en": "A missed pixel is already in the union. Finding it grows the overlap, so IoU rises.",
               "vi": "Điểm ảnh bị bỏ sót vốn đã nằm trong phần hợp. Đoán đúng nó làm phần giao lớn thêm, nên IoU tăng."}),
}


def make(rng):
    common, missed, wrong, n = [int(v) for v in rng.integers(1, 4, size=4)]

    def drawn(pool):
        out = []
        for k in sorted(rng.permutation(list(pool))[:2]):
            text, slip = pool[str(k)]
            words = {lang: t.format(n=n, s="" if n == 1 else "s", are="is" if n == 1 else "are") for lang, t in text.items()}
            out.append({"edit": str(k), **words, "slip": slip or {}})
        return out

    return {"common": common, "missed": missed, "wrong": wrong, "n": n, "same": drawn(SAME), "changed": drawn(CHANGED)}


def check(p):
    from fractions import Fraction

    both, miss, false, none = (1, 1), (0, 1), (1, 0), (0, 0)
    pixels = [both] * p["common"] + [miss] * p["missed"] + [false] * p["wrong"] + [none] * 9  # (prediction, truth)

    def iou(pairs):
        return Fraction(sum(a and b for a, b in pairs), sum(a or b for a, b in pairs))

    def edited(edit):
        out = list(pixels)
        if edit == "swap":
            return [(b, a) for a, b in out]
        if edit == "copies":
            return [x for x in out for _ in range(2)]
        if edit in ("background", "match"):
            return out + [none if edit == "background" else both] * p["n"]
        for _ in range(p["n"] if edit == "false" else 1):
            out[out.index(none if edit == "false" else miss)] = false if edit == "false" else both
        return out

    assert all(iou(edited(e["edit"])) == iou(pixels) for e in p["same"])
    assert all(iou(edited(e["edit"])) != iou(pixels) for e in p["changed"])


ASK = {
    "en": "A model finds {{ common }} foreground pixel{{ '' if common == 1 else 's' }}, misses {{ missed }}, and wrongly marks {{ wrong }} background pixel{{ '' if wrong == 1 else 's' }} as foreground. It gets many background pixels right. Which changes keep the foreground IoU the same? Tick all.",
    "vi": "Mô hình đoán đúng {{ common }} điểm ảnh tiền cảnh, bỏ sót {{ missed }}, và đoán nhầm {{ wrong }} điểm ảnh nền thành tiền cảnh. Nhiều điểm ảnh nền khác được đoán đúng. Thay đổi nào giữ nguyên IoU của tiền cảnh? Chọn tất cả.",
}
RIGHT = [{"en": "{{ same[%d].en }}" % i, "vi": "{{ same[%d].vi }}" % i} for i in range(2)]
WRONG = [({"en": "{{ changed[%d].en }}" % i, "vi": "{{ changed[%d].vi }}" % i},
          {"en": "{{ changed[%d].slip.en }}" % i, "vi": "{{ changed[%d].slip.vi }}" % i}) for i in range(2)]
WHY = {
    "en": "IoU is the overlap divided by the union. It stays the same when neither of them changes, or when both grow by the same factor.",
    "vi": "IoU là phần giao chia cho phần hợp. Nó giữ nguyên khi cả hai không đổi, hoặc khi cả hai cùng tăng một số lần như nhau.",
}
HINTS = [
    {"en": "IoU is the overlap divided by the union. For each change, ask what happens to the overlap, and what to the union.", "vi": "IoU là phần giao chia cho phần hợp. Với mỗi thay đổi, hãy hỏi phần giao thế nào và phần hợp thế nào."},
    {"en": "Now the overlap is {{ common }} and the union is ${{ common }} + {{ missed }} + {{ wrong }}$. Write down the new fraction after each change.", "vi": "Hiện giờ phần giao là {{ common }} và phần hợp là ${{ common }} + {{ missed }} + {{ wrong }}$. Hãy viết phân số mới sau mỗi thay đổi."},
]
