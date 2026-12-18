"""Which 2D maps leave every length as it was."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "Which of these maps keep the length of every arrow? Tick all.",
    "vi": "Những ánh xạ nào giữ nguyên độ dài của mọi mũi tên? Chọn tất cả.",
}
RIGHT = [
    r"$\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$",
    r"$\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$",
]
WRONG = [
    (r"$\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$", {"en": "The shear keeps areas, but it stretches $(0, 1)$ to $(1, 1)$.", "vi": "Phép trượt giữ diện tích, nhưng nó kéo $(0, 1)$ thành $(1, 1)$."}),
    (r"$\begin{bmatrix} 2 & 0 \\ 0 & \tfrac{1}{2} \end{bmatrix}$", {"en": "Twice as wide and half as tall keeps areas, not lengths.", "vi": "Rộng gấp đôi và cao một nửa thì giữ diện tích, không giữ độ dài."}),
    (r"$\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$", {"en": "The one with columns $(1, 1)$ and $(-1, 1)$ does turn by $45^\\circ$, but those columns have length $\\sqrt{2}$: it also enlarges.", "vi": "Ma trận có hai cột $(1, 1)$ và $(-1, 1)$ có quay $45^\\circ$, nhưng hai cột đó dài $\\sqrt{2}$: nó còn phóng to."}),
]
WHY = {
    "en": "Rotations and reflections do. You can see it in the columns: each has length 1 and they are perpendicular.",
    "vi": "Phép quay và phép đối xứng thì giữ. Bạn thấy điều đó ở các cột: mỗi cột dài 1 và chúng vuông góc với nhau.",
}
HINTS = [
    {"en": "The columns show where the arrows $(1, 0)$ and $(0, 1)$ land. How long are they afterwards?", "vi": "Các cột cho biết hai mũi tên $(1, 0)$ và $(0, 1)$ rơi vào đâu. Sau đó chúng dài bao nhiêu?"},
    {"en": "Both columns need length 1. But that is not enough for every arrow: they must also stay perpendicular.", "vi": "Cả hai cột phải dài 1. Nhưng để đúng với mọi mũi tên thì chưa đủ: chúng còn phải vuông góc với nhau."},
]
