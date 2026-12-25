"""basis: vectors that reach everything in exactly one way, and the coordinates that this way gives."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Basis", "vi": "Cơ sở (basis)"}
ALSO = ["basis vectors", "coordinates in a basis", "standard basis", "linear independence", "linearly independent"]

TEXT = {
    "en": r"""A **basis** of a space is a set of vectors with which every vector of the space can be written as a [linear combination](concept:linear-combinations) in exactly one way. It has

- **enough** vectors: together they reach everything (they **span** the space);
- **none to spare**: none is a combination of the others (they are **linearly independent**), or there would be many ways.

![Blue and orange: a basis of the plane. Two steps along $b_1$ and one along $b_2$ lead to $v$.](figure:grid)

The numbers of that way are the **coordinates** of $v$ in this basis, here $c = (2, 1)$. To find them, solve a system ([elimination](concept:gaussian-elimination)), with the basis vectors as columns:

$$
\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} c_1 \\ c_2 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix}
$$

The usual $(3, 3)$ counts steps along $(1, 0)$ and $(0, 1)$, the **standard basis**.

Every basis of the plane has 2 vectors, of space 3: the **dimension**.

**The trap.** The number alone is not enough: two arrows on one line are no basis of the plane, nor three arrows in one plane a basis of space.""",
    "vi": r"""**Cơ sở (basis)** của một không gian là một bộ vectơ mà mọi vectơ của không gian đều viết được thành [tổ hợp tuyến tính](concept:linear-combinations) của chúng, theo đúng một cách. Bộ đó phải:

- **đủ**: các vectơ cùng nhau tới được mọi nơi, tức là chúng **sinh ra (span)** cả không gian;
- **không thừa**: không vectơ nào là tổ hợp của các vectơ còn lại, tức là chúng **độc lập tuyến tính (linearly independent)**. Nếu thừa thì có nhiều cách viết.

![Xanh dương và cam: một cơ sở của mặt phẳng. Đi hai bước theo $b_1$ và một bước theo $b_2$ thì tới $v$.](figure:grid)

Các hệ số trong cách viết đó là **toạ độ (coordinates)** của $v$ trong cơ sở này, ở đây là $c = (2, 1)$. Muốn tìm toạ độ, hãy giải một hệ phương trình (bằng [phép khử](concept:gaussian-elimination)), với các vectơ cơ sở làm cột:

$$
\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} c_1 \\ c_2 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix}
$$

Cặp số $(3, 3)$ quen thuộc đếm số bước theo $(1, 0)$ và $(0, 1)$, tức **cơ sở chính tắc (standard basis)**.

Mọi cơ sở của mặt phẳng đều có 2 vectơ, của không gian ba chiều có 3: đó là **số chiều (dimension)**.

**Chỗ dễ sai.** Đủ số lượng chưa chắc đã là cơ sở: hai mũi tên trên một đường thẳng không phải cơ sở của mặt phẳng, ba mũi tên trong một mặt phẳng cũng không phải cơ sở của không gian.""",
}


def figures(p, lang):
    """The slanted grid of the two basis vectors, and the walk to v along it."""
    b1, b2, v, turn = (2, 1), (-1, 1), (3, 3), (4, 2)
    f = Plane(x=(-2.4, 5.2), y=(-0.9, 3.9), scale=44, pad=4)
    f.sheet(b1, b2, "blue", opacity=0.25)
    f.arrow(b1, turn, "blue", width=1.8, dashed=True)
    f.arrow(turn, v, "orange", width=1.8, dashed=True)
    f.arrow((0, 0), v, "green", width=2.4)
    f.arrow((0, 0), b1, "blue", width=2.8)
    f.arrow((0, 0), b2, "orange", width=2.8)
    f.point((0, 0), r=3.4)
    f.label(b1, "b_1", "blue", offset=(-14, 20))
    f.label(b2, "b_2", "orange", offset=(-17, 0))
    f.label(v, r"v = 2\,b_1 + b_2", "green", offset=(0, -16))
    return {"grid": f}
