"""The IoU of two boxes side by side, as the threshold at which the weaker one survives."""
ALSO = ["iou"]
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8
# widths and shifts whose IoU (w - s) / (w + s) is a short decimal
PAIRS = [(9, 1), (6, 2), (7, 3), (3, 1), (4, 1), (9, 6), (8, 2), (10, 6), (5, 3), (12, 4), (15, 5), (12, 3)]


def make(rng):
    w, s = PAIRS[int(rng.integers(len(PAIRS)))]
    return {"w": w, "s": s, "shared": w - s, "answer": (w - s) / (w + s), "one": round((w - s) / w, 4), "both": round((w - s) / (2 * w), 4)}


def check(p):
    a, b = set(range(p["w"])), set(range(p["s"], p["s"] + p["w"]))
    assert abs(len(a & b) / len(a | b) - p["answer"]) < 1e-9


ASK = {
    "en": "A box is {{ w }} wide. A second box, with a lower score, is the same box moved {{ s }} to the right. NMS removes the second when the threshold is below which value?",
    "vi": "Một hộp rộng {{ w }}. Hộp thứ hai, điểm thấp hơn, chính là hộp đó dịch sang phải {{ s }}. NMS loại hộp thứ hai khi ngưỡng nhỏ hơn giá trị nào?",
}
ANSWER = "answer"
SLIPS = [
    ("one", {"en": "That is the overlap over one box. IoU divides by the union.", "vi": "Đó là phần chung chia cho một hộp. IoU chia cho phần hợp."}),
    ("both", {"en": "The union is less than the two areas together: the overlap counts once.", "vi": "Phần hợp nhỏ hơn tổng hai diện tích: phần chung chỉ tính một lần."}),
]
WHY = {
    "en": r"They share {{ shared }} of the width and together cover ${{ w }} + {{ s }}$. So the IoU is $\tfrac{ {{ shared }} }{ {{ w + s }} } = {{ answer | num }}$, and it goes when that is above the threshold.",
    "vi": r"Chúng chung nhau {{ shared }} bề rộng và cùng phủ ${{ w }} + {{ s }}$. Nên IoU là $\tfrac{ {{ shared }} }{ {{ w + s }} } = {{ answer | num }}$, và nó bị loại khi số đó vượt ngưỡng.",
}
HINTS = [
    {"en": "NMS compares the IoU of the two boxes with the threshold. What do the boxes share, and what do they cover together?", "vi": "NMS so IoU của hai hộp với ngưỡng. Hai hộp có chung phần nào, và cùng nhau phủ phần nào?"},
    {"en": "They are equally high, so only widths count. They share ${{ w }} - {{ s }}$, and together they cover ${{ w }} + {{ s }}$.", "vi": "Hai hộp cao bằng nhau nên chỉ cần xét bề rộng. Chúng chung nhau ${{ w }} - {{ s }}$, và cùng nhau phủ ${{ w }} + {{ s }}$."},
]
