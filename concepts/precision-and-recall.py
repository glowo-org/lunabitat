"""precision-and-recall: how much of what was reported is right, how much of what is there was found, and the cut-off between them."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Precision and recall", "vi": "Precision và recall"}
ALSO = ["recall", "true positive", "false positive", "false negative", "false alarm", "missed detection",
        "sensitivity", "true positive rate", "hit rate", "positive predictive value"]

TEXT = {
    "en": r"""**Precision** says how much of what was reported is right; **recall** says how much of what is there was found.

Count:

- **true positives** (TP): reported, and right;
- **false positives** (FP): reported, but wrong (false alarms);
- **false negatives** (FN): there, but not reported (misses).

$$
\text{precision} = \frac{\text{TP}}{\text{TP} + \text{FP}} \qquad \text{recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}
$$

TP + FN is all that is there.

Often each candidate has a score, and only those at or above a **cut-off** are reported.

![The same ten candidates, five of them real, with a high and a low cut-off.](figure:cutoff)

Lower the cut-off, and recall rises or stays. Precision usually falls, but it can rise when the next candidate is right.

In a [confusion matrix](concept:confusion-matrix) with the true classes on the rows, the TP of a class are on the diagonal, its FN in the rest of the row, its FP in the rest of the column.

**The trap.** One number alone can mislead: reporting everything gives recall 1, and reporting only the surest candidate often gives precision 1.""",
    "vi": r"""**Precision** cho biết trong những gì được báo cáo, bao nhiêu phần là đúng; **recall** cho biết trong những gì thật sự có, bao nhiêu phần được tìm thấy.

Hãy đếm:

- **dương tính thật (true positive, TP)**: được báo cáo, và đúng;
- **dương tính giả (false positive, FP)**: được báo cáo, nhưng sai (báo nhầm);
- **âm tính giả (false negative, FN)**: có thật, nhưng không được báo cáo (bỏ sót).

$$
\text{precision} = \frac{\text{TP}}{\text{TP} + \text{FP}} \qquad \text{recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}
$$

TP + FN là tất cả những gì thật sự có.

Thường thì mỗi ứng viên có một điểm số, và chỉ những ứng viên có điểm từ **ngưỡng (cut-off)** trở lên mới được báo cáo.

![Cùng mười ứng viên, trong đó năm là thật, với một ngưỡng cao và một ngưỡng thấp.](figure:cutoff)

Khi hạ ngưỡng, recall tăng hoặc giữ nguyên. Precision thường giảm, nhưng có thể tăng nếu ứng viên tiếp theo là đúng.

Trong [ma trận nhầm lẫn](concept:confusion-matrix) có lớp thật ở hàng, TP của một lớp nằm trên đường chéo, FN là phần còn lại của hàng, FP là phần còn lại của cột.

**Chỗ dễ sai.** Chỉ nhìn một trong hai số thì dễ bị đánh lừa: báo cáo tất cả thì recall bằng 1, còn chỉ báo cáo ứng viên chắc chắn nhất thì precision thường bằng 1.""",
}

WORDS = {
    "en": {"real": "real", "not": "not real", "score": "score", "reported": "reported", "cut": "cut-off {c:g}"},
    "vi": {"real": "thật", "not": "không thật", "score": "điểm số", "reported": "báo cáo", "cut": "ngưỡng {c:g}"},
}

#: The candidates as (score, whether it is real), and the two cut-offs.
CANDIDATES = [(0.96, True), (0.88, True), (0.81, False), (0.74, True), (0.62, False),
              (0.54, True), (0.45, False), (0.33, False), (0.22, True), (0.1, False)]
CUTS = [0.7, 0.4]


def figures(p, lang):
    """The candidates on the line of scores, twice: what each cut-off reports, and the two fractions."""
    w, left, width, step = WORDS[lang], 12, 330, 106
    f = canvas(left + width + 12, 30 + len(CUTS) * step + 14)
    at = lambda score: left + score * width
    f.point((left + 6, 10), color="green", r=5)
    f.note((left + 17, 10), w["real"], "ink", anchor="start")
    f.point((left + 86, 10), color="gray", r=5, hollow=True)
    f.note((left + 97, 10), w["not"], "ink", anchor="start")
    real = sum(ok for _, ok in CANDIDATES)
    for k, cut in enumerate(CUTS):
        line = 30 + k * step + 46
        f.polygon([(at(cut), line - 20), (at(1), line - 20), (at(1), line + 18), (at(cut), line + 18)], "blue", opacity=0.12, stroke=False)
        f.segment((at(cut), line - 24), (at(cut), line + 22), "blue", width=1.8)
        f.note((at(cut), line - 33), w["cut"].format(c=cut), "blue")
        f.note((at(1), line - 33), w["reported"], "blue", anchor="end")
        f.segment((at(0), line), (at(1), line), "gray", width=1.2)
        for score, ok in CANDIDATES:
            f.point((at(score), line), color="green" if ok else "gray", r=5, hollow=not ok)
        kept = [ok for score, ok in CANDIDATES if score >= cut]
        f.note((left + width / 2, line + 36), f"precision {sum(kept)}/{len(kept)},  recall {sum(kept)}/{real}", "ink")
    f.arrow((at(0), 30 + len(CUTS) * step + 4), (at(0.16), 30 + len(CUTS) * step + 4), "gray", width=1.2)
    f.note((at(0.18), 30 + len(CUTS) * step + 4), w["score"], "gray", anchor="start")
    return {"cutoff": f}
