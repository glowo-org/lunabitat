"""homogeneous-least-squares: the unit vector with the smallest |A h|, the last right singular vector, and why no entry is set to 1."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Homogeneous least squares", "vi": "Bình phương tối thiểu thuần nhất (homogeneous least squares)"}
ALSO = ["Ah = 0", "Ax = 0", "total least squares",
        "smallest singular vector", "last singular vector", "unit norm constraint"]

TEXT = {
    "en": r"""**Homogeneous least squares** solves $A h = 0$ as well as possible when there are more equations than unknowns. With noisy data only $h = 0$ solves them all, and that says nothing. So take the **unit vector** that comes closest:

$$
\min_{\lVert h \rVert = 1} \; \lVert A h \rVert
$$

**Why fix the length?** Half of $h$ gives half of $A h$, so without it $h = 0$ always wins. Nothing is lost: $h$ and $2h$ solve the same equations.

**The answer** is the right [singular vector](concept:svd) of the smallest singular value, and $\lVert A h \rVert$ is then that value. It is the last row of $V^\top$: `np.linalg.svd(A)[2][-1]`. Its sign is free. (If $A$ has fewer rows than columns, keep the full $V^\top$, numpy's default.)

![Each row of $A$ is a point, and $A h$ holds the signed distances to the line through 0 with the normal $h$. Green: the best, $h = (1, 0)$, with $\lVert A h \rVert = \sqrt3$. Gray: $h = (0, 1)$, with $\sqrt{26}$.](figure:two_lines)

**The trap.** Setting one entry to 1 leaves ordinary [least squares](concept:least-squares), but fails when that entry should be 0 or nearly 0. Here, with the second entry set to 1, the best is $(0, 1)$: the gray line.""",
    "vi": r"""**Bình phương tối thiểu thuần nhất (homogeneous least squares)** giải $A h = 0$ sát nhất có thể khi số phương trình nhiều hơn số ẩn. Dữ liệu có nhiễu thì chỉ $h = 0$ thoả mãn mọi phương trình, mà nghiệm đó không cho biết gì. Vậy hãy lấy **vectơ đơn vị (unit vector)** đưa $A h$ tới gần 0 nhất:

$$
\min_{\lVert h \rVert = 1} \; \lVert A h \rVert
$$

**Vì sao phải cố định độ dài?** $h$ ngắn đi một nửa thì $A h$ cũng ngắn đi một nửa, nên nếu không cố định thì $h = 0$ luôn thắng. Làm vậy không mất gì: $h$ và $2h$ là nghiệm của cùng các phương trình.

**Đáp án** là [vectơ kỳ dị](concept:svd) phải (right singular vector) ứng với trị kỳ dị nhỏ nhất, và $\lVert A h \rVert$ khi đó bằng chính trị kỳ dị ấy. Nó là hàng cuối của $V^\top$: `np.linalg.svd(A)[2][-1]`. Dấu nào cũng được. (Nếu $A$ có ít hàng hơn cột, hãy giữ $V^\top$ đầy đủ, như mặc định của numpy.)

![Mỗi hàng của $A$ là một điểm, và $A h$ chứa các khoảng cách có dấu tới đường thẳng qua 0 có pháp tuyến $h$. Xanh lá: tốt nhất, $h = (1, 0)$, với $\lVert A h \rVert = \sqrt3$. Xám: $h = (0, 1)$, với $\sqrt{26}$.](figure:two_lines)

**Chỗ dễ sai.** Đặt một phần tử bằng 1 thì chỉ còn bài toán [bình phương tối thiểu](concept:least-squares) thông thường, nhưng cách này hỏng khi phần tử đó đáng lẽ bằng 0 hoặc gần 0. Ở đây, nếu đặt phần tử thứ hai bằng 1 thì tốt nhất là $(0, 1)$: đường màu xám.""",
}

WORDS = {
    "en": {"best": "best", "one": "second entry set to 1"},
    "vi": {"best": "tốt nhất", "one": "đặt phần tử thứ hai = 1"},
}

A = [(1, 4), (-1, 3), (1, -1)]  # the columns are perpendicular, so the best normal is along x


def figures(p, lang):
    """Three points near the y axis with their distances to the best line, and the line of the shortcut."""
    f = Plane(x=(-3.6, 3.6), y=(-1.9, 4.7), scale=44, pad=6)
    f.grid()
    f.note((0, 2), WORDS[lang]["best"], "green", offset=(8, 0), anchor="start")
    f.note((-3.6, 0), WORDS[lang]["one"], offset=(4, -11), anchor="start")
    f.line((0, 0), (1, 0), "gray", width=2.4)
    f.line((0, 0), (0, 1), "green", width=2.4)
    for q in A:
        f.segment(q, (0, q[1]), "purple", width=1.8, dashed=True)
        f.right_angle((0, q[1]), q, (0, q[1] + (1 if q[1] < 0 else -1)), size=7)
    for q in A:
        f.point(q, r=4.2)
        f.label(q, f"({q[0]}, {q[1]})", offset=(10 if q[0] > 0 else -10, 0),
                anchor="start" if q[0] > 0 else "end")
    f.arrow((0, 0), (1, 0), "green", width=2.6)
    f.label((1, 0), "h", "green", offset=(4, -13))
    f.point((0, 0), r=3.4)
    f.label((0, 0), "0", offset=(-11, 13))
    return {"two_lines": f}
