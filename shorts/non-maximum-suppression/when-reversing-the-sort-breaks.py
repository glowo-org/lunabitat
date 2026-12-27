"""Find when reversing an ascending score sort keeps the wrong box."""
KIND = "choice"
SECONDS = 26
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

CODE = 'i, j = np.argsort(scores, kind="stable")[::-1]\nkeep = [i] if iou > t else [i, j]'


def make(rng):
    t = int(rng.integers(3, 7)) / 10
    low = int(rng.integers(4, 7)) / 10
    high = round(low + 0.2, 1)
    apart = round(t - 0.1, 1)
    close = round(t + 0.1, 1)
    cases = [{"scores": [high, high], "iou": close}, {"scores": [high, high], "iou": apart},
             {"scores": [high, low] if rng.integers(2) else [low, high], "iou": close}]
    right, = [v for v in cases if v["scores"][0] == v["scores"][1] and v["iou"] > t]
    return {"code": CODE, "t": t, "right": right, "wrong": [v for v in cases if v != right]}


def check(p):
    import numpy as np

    for v, fails in [(p["right"], True), *((v, False) for v in p["wrong"])]:
        scores, iou, t = np.array(v["scores"]), v["iou"], p["t"]
        scope = {"np": np, "scores": scores, "iou": iou, "t": t}
        exec(p["code"], scope)
        best, other = sorted(range(2), key=lambda k: (-scores[k], k))
        want = {best}
        if iou <= t:
            want.add(other)
        assert (set(scope["keep"]) != want) == fails
        if fails:
            assert want == {0} and set(scope["keep"]) == {1}


ASK = {
    "en": "Two boxes, NMS at `t={{ t }}`. Ties go to box 0. Stable sorting keeps ties in index order. Which `scores` and IoU keep the wrong boxes? Ignore output order.\n\n```python\n{{ code }}\n```",
    "vi": "NMS trên hai hộp, ngưỡng `t={{ t }}`. Khi bằng điểm, ưu tiên hộp 0. Phép xếp ổn định giữ các hộp bằng điểm theo thứ tự chỉ số. Với `scores` và IoU nào thì đoạn mã giữ sai hộp? Bỏ qua thứ tự kết quả.\n\n```python\n{{ code }}\n```",
}
RIGHT = "`{{ right.scores }}`, IoU {{ right.iou }}"
WRONG = [
    ("`{{ wrong[0].scores }}`, IoU {{ wrong[0].iou }}",
     {"en": "The tie is reversed, but the IoU is low enough that both boxes stay.",
      "vi": "Hai hộp bằng điểm bị đảo thứ tự, nhưng IoU đủ thấp để cả hai cùng được giữ."}),
    ("`{{ wrong[1].scores }}`, IoU {{ wrong[1].iou }}",
     {"en": "These scores differ, so reversing the ascending order puts the higher score first.",
      "vi": "Hai điểm số khác nhau, nên đảo thứ tự tăng dần sẽ đưa điểm cao hơn lên đầu."}),
]
WHY = {
    "en": "Reversing the sort puts index 1 first on the tie at {{ right.scores[0] }}. IoU {{ right.iou }} exceeds {{ t }}, so the code keeps box 1 when it should keep box 0.",
    "vi": "Đảo thứ tự xếp đưa hộp 1 lên trước khi cả hai cùng được {{ right.scores[0] }} điểm. IoU {{ right.iou }} vượt {{ t }}, nên đoạn mã giữ hộp 1 trong khi phải giữ hộp 0.",
}
HINTS = [
    {"en": "Reversed order: what happens to equal scores?", "vi": "Đảo thứ tự thì hai hộp bằng điểm ra sao?"},
    {"en": "When does it matter which box comes first?", "vi": "Khi nào việc hộp nào đứng trước mới ảnh hưởng đến kết quả?"},
]
