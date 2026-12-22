"""dot-product: multiply entry by entry and add; its sign as an angle, a . a as a squared length, and cosine similarity."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Dot product", "vi": "Tích vô hướng (dot product)"}
ALSO = ["inner product", "scalar product", "cosine similarity", "angle between vectors", "orthogonal", "norm",
        "np.dot"]

TEXT = {
    "en": r"""The **dot product** of two vectors is one number: multiply them entry by entry, then add.

$$
a \cdot b = a_1 b_1 + a_2 b_2 + \dots + a_n b_n
$$

For example, $(3, 1) \cdot (1, 3) = 3 \cdot 1 + 1 \cdot 3 = 6$. In numpy: `a @ b` (`a * b` only multiplies, giving an array).

For two arrows at an angle $\theta$,

$$
a \cdot b = \lVert a \rVert \, \lVert b \rVert \cos\theta
$$

where $\lVert a \rVert$ is the length (**norm**) of $a$. So the sign of $a \cdot b$ describes the angle:

![Blue: $a = (3, 1)$. Orange: three arrows $b$, all of the same length.](figure:signs)

- **positive**: less than a right angle;
- **0**: a right angle (**orthogonal**, or perpendicular);
- **negative**: more than a right angle.

With $b = a$ the angle is 0, so $a \cdot a = \lVert a \rVert^2$, the squared length: here $3^2 + 1^2 = 10$. So the squared distance is $\lVert a - b \rVert^2 = a \cdot a - 2\, a \cdot b + b \cdot b$.

**The trap.** A large dot product does not mean a small angle: make $b$ twice as long and it doubles, at the same angle. To compare angles, divide by both lengths. This is $\cos\theta$, the **cosine similarity**, from $-1$ to $1$: here $6 / (\sqrt{10} \cdot \sqrt{10}) = 0.6$.""",
    "vi": r"""**Tích vô hướng (dot product)** của hai vectơ là một số: nhân từng cặp phần tử tương ứng, rồi cộng các tích lại.

$$
a \cdot b = a_1 b_1 + a_2 b_2 + \dots + a_n b_n
$$

Ví dụ, $(3, 1) \cdot (1, 3) = 3 \cdot 1 + 1 \cdot 3 = 6$. Trong numpy: `a @ b` (`a * b` chỉ nhân chứ không cộng, và cho ra một mảng).

Với hai mũi tên tạo với nhau một góc $\theta$,

$$
a \cdot b = \lVert a \rVert \, \lVert b \rVert \cos\theta
$$

trong đó $\lVert a \rVert$ là **độ dài (norm)** của $a$. Vì thế dấu của $a \cdot b$ cho biết góc đó lớn hay nhỏ:

![Xanh dương: $a = (3, 1)$. Cam: ba mũi tên $b$, dài bằng nhau.](figure:signs)

- **dương**: góc nhỏ hơn góc vuông;
- **0**: góc vuông, hai mũi tên **vuông góc (orthogonal)** với nhau;
- **âm**: góc lớn hơn góc vuông.

Khi $b = a$, góc bằng 0, nên $a \cdot a = \lVert a \rVert^2$, tức là bình phương độ dài: ở đây là $3^2 + 1^2 = 10$. Vì thế bình phương khoảng cách là $\lVert a - b \rVert^2 = a \cdot a - 2\, a \cdot b + b \cdot b$.

**Chỗ dễ sai.** Tích vô hướng lớn không có nghĩa là góc nhỏ: kéo $b$ dài gấp đôi thì tích cũng gấp đôi, mà góc vẫn thế. Muốn so sánh các góc, hãy chia cho cả hai độ dài. Kết quả là $\cos\theta$, gọi là **độ tương đồng cosin (cosine similarity)**, từ $-1$ đến $1$: ở đây là $6 / (\sqrt{10} \cdot \sqrt{10}) = 0.6$.""",
}

A = (3, 1)
BS = [(1, 3), (-1, 3), (-3, 1)]  # as long as A: only the angle differs


def figures(p, lang):
    """One arrow, and three others at less than, exactly and more than a right angle to it."""
    f = Plane(x=(-4.2, 3.9), y=(-0.5, 3.8), scale=40, pad=6)
    f.grid()
    f.right_angle((0, 0), A, BS[1], size=17)
    for b in BS:
        f.arrow((0, 0), b, "orange", width=2.6)
        f.label(b, rf"a \cdot b = {A[0] * b[0] + A[1] * b[1]}", offset=(0, -15))
    f.arrow((0, 0), A, "blue", width=2.6)
    f.label(A, "a", "blue", offset=(12, 0))
    f.point((0, 0), r=3.2)
    return {"signs": f}
