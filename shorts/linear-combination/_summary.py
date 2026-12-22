"""linear-combination, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "Linear combination", "vi": "Tổ hợp tuyến tính"}
ALSO = ["weighted sum of vectors"]

TEXT = {
    "en": r"""A combination $c_1 a_1 + c_2 a_2$ is a walk: $c_1$ steps along $a_1$, then $c_2$ along $a_2$. A negative number walks backwards.

- Two arrows on different lines reach every point of the plane, each in one way. With a third arrow there are infinitely many ways.
- Two arrows on one line reach only that line.
- With weights that are not negative and add up to 1, you stay on the segment between the two points. Blending two photos is this.

![](figure:try)""",
    "vi": r"""Tổ hợp $c_1 a_1 + c_2 a_2$ là một đường đi: $c_1$ bước dọc theo $a_1$, rồi $c_2$ bước dọc theo $a_2$. Số âm là đi lùi.

- Hai mũi tên không cùng đường thẳng tới được mọi điểm của mặt phẳng, mỗi điểm theo đúng một cách. Thêm mũi tên thứ ba thì có vô số cách.
- Hai mũi tên cùng đường thẳng chỉ tới được đường thẳng đó.
- Khi các hệ số không âm và cộng lại bằng 1, bạn ở trên đoạn thẳng nối hai điểm. Trộn hai ảnh chính là như vậy.

![](figure:try)""",
}

LABELS = {
    "en": {"hint": "Move the weights, or drag the arrows. Put both arrows on one line and see where you can still get."},
    "vi": {"hint": "Kéo hai hệ số, hoặc kéo hai mũi tên. Thử đặt hai mũi tên trên cùng một đường thẳng rồi xem còn đi được tới đâu."},
}


def figures(p, lang):
    return {"try": Widget("mix", {"a": [2, 1], "b": [-1, 2], "c": [1.5, 1], "names": ["a₁", "a₂"], "weights": ["c₁", "c₂"], "end": "c₁a₁ + c₂a₂", "labels": LABELS[lang]})}
