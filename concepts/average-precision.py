"""average-precision: a ranked list of detections as one number, the area under its curve of precision against recall."""
from draw import Graph

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Average precision", "vi": "Average precision (AP)"}
ALSO = ["AP score", "mAP score", "mean average precision", "area under the precision-recall curve", "AUPRC", "PR AUC"]

TEXT = {
    "en": r"""**Average precision (AP)** is one number for a ranked list of detections: the area under their curve of [precision against recall](concept:precision-and-recall). It is 1 when everything is found before the first false alarm.

1. Sort the detections of all pictures together by confidence, highest first.
2. After each one, compute precision and recall so far.
3. At every recall, take the best precision reached there or at a higher recall (0 if none). The AP is the area below.

With 5 objects, where detections 1, 4 and 5 are right:

$$
\begin{array}{r|ccccc} \text{detections so far} & 1 & 2 & 3 & 4 & 5 \\ \hline \text{precision} & 1/1 & 1/2 & 1/3 & 2/4 & 3/5 \\ \text{recall} & 1/5 & 1/5 & 1/5 & 2/5 & 3/5 \end{array}
$$

![The point after each detection, filled where that detection is right. The green area is $0.2 \cdot 1 + 0.4 \cdot 0.6 = 0.44$.](figure:area)

An AP is for one class and one [IoU](concept:intersection-over-union) threshold: a detection that overlaps no object by that much is wrong. The **mAP** is the mean over classes, often over several thresholds too.

**The trap.** Some tools average the heights at 11 or 101 fixed recalls (here 0.49 and 0.45), some take the plain precision in step 3 (0.42).""",
    "vi": r"""**Average precision (AP)** là một con số cho cả một danh sách phát hiện (detection) đã xếp hạng: diện tích dưới đường cong [precision theo recall](concept:precision-and-recall) của chúng. Nó bằng 1 khi mọi vật đều được tìm thấy trước lần báo nhầm đầu tiên.

1. Xếp chung các phát hiện của mọi ảnh theo điểm tin cậy (confidence), cao nhất trước.
2. Sau mỗi phát hiện, tính precision và recall đến lúc đó.
3. Ở mỗi mức recall, lấy precision tốt nhất đạt được ở mức đó hoặc ở mức cao hơn (bằng 0 nếu không có). AP là diện tích bên dưới.

Với 5 vật, trong đó các phát hiện 1, 4 và 5 là đúng:

$$
\begin{array}{r|ccccc} \text{số phát hiện} & 1 & 2 & 3 & 4 & 5 \\ \hline \text{precision} & 1/1 & 1/2 & 1/3 & 2/4 & 3/5 \\ \text{recall} & 1/5 & 1/5 & 1/5 & 2/5 & 3/5 \end{array}
$$

![Mỗi chấm là precision và recall sau một phát hiện, tô đặc nếu phát hiện đó đúng. Diện tích xanh lá là $0.2 \cdot 1 + 0.4 \cdot 0.6 = 0.44$.](figure:area)

Mỗi AP ứng với một lớp và một ngưỡng [IoU](concept:intersection-over-union): phát hiện nào không chồng lên vật nào đến mức đó là sai. **mAP** là trung bình trên các lớp, thường trên cả nhiều ngưỡng.

**Chỗ dễ sai.** Có công cụ lấy trung bình các độ cao ở 11 hoặc 101 mức recall cố định (ở đây là 0.49 và 0.45), có công cụ giữ nguyên precision ở bước 3 (0.42).""",
}

WORDS = {
    "en": {"recall": "recall", "precision": "precision"},
    "vi": {"recall": "recall", "precision": "precision"},
}

OBJECTS, RIGHT = 5, [True, False, False, True, True]


def figures(p, lang):
    """The point after each detection, joined in order, and the area under the best precision from each recall on."""
    w = WORDS[lang]
    points, found = [], 0
    for k, ok in enumerate(RIGHT, 1):
        found += ok
        points.append((found / OBJECTS, found / k))
    ticks = (0, 0.2, 0.4, 0.6, 0.8, 1)
    f = Graph((0, 1), (0, 1.12), (300, 205), names=(w["recall"], w["precision"]), xticks=ticks, yticks=ticks)
    steps, start = [], 0  # (from recall, to recall, height), equal heights joined
    for r in sorted({r for r, _ in points}):
        height = max(q for s, q in points if s >= r)
        if steps and steps[-1][2] == height:
            steps[-1] = (steps[-1][0], r, height)
        else:
            steps.append((start, r, height))
        start = r
    for a, b, h in steps:
        f.polygon([(a, 0), (b, 0), (b, h), (a, h)], "green", opacity=0.16, stroke=False)
        f.label(((a + b) / 2, h / 2 if h < 1 else 0.7), f"{b - a:g} · {h:g}", "green", upright=True)
    path = [q for a, b, h in steps for q in ((a, h), (b, h))] + [(steps[-1][1], 0)]
    for a, b in zip(path, path[1:]):
        f.segment(a, b, "green", width=2.2)
    for a, b in zip(points, points[1:]):
        f.segment(a, b, "gray", width=1.4, dashed=True)
    for k, (q, ok) in enumerate(zip(points, RIGHT), 1):
        f.point(q, color="ink", r=4, hollow=not ok)
        f.note(q, str(k), "ink", offset=(9, -9) if k in (1, 5) else (10, 10) if k == 4 else (-10, 0))
    return {"area": f}
