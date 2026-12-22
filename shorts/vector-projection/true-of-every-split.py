"""What always holds for the two parts of a vector, along a direction and away from it."""
KIND = "multi"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "$p$ is the projection of $v$ onto $d$, and $r = v - p$ is the rest. Neither is zero. Which are always true? Tick all.",
    "vi": "$p$ là hình chiếu của $v$ lên $d$, và $r = v - p$ là phần còn lại. Cả hai đều khác 0. Những câu nào luôn đúng? Chọn tất cả.",
}
RIGHT = ["$r \\cdot d = 0$", "$p \\cdot d = v \\cdot d$"]
WRONG = [
    ("$r \\cdot v = 0$", {"en": "$r \\cdot v = 0$: the rest is at a right angle to $d$, not to $v$. In fact $r \\cdot v = r \\cdot r$.", "vi": "$r \\cdot v = 0$: phần còn lại vuông góc với $d$, không phải với $v$. Thật ra $r \\cdot v = r \\cdot r$."}),
    ({"en": "$p$ points the same way as $d$", "vi": "$p$ cùng hướng với $d$"}, {"en": "$p$ points the same way as $d$: not always. When $v \\cdot d$ is negative, the shadow falls on the other side of the origin.", "vi": "$p$ cùng hướng với $d$: không phải lúc nào cũng vậy. Khi $v \\cdot d$ âm, cái bóng rơi về phía bên kia gốc toạ độ."}),
    ("$\\lVert p \\rVert + \\lVert r \\rVert = \\lVert v \\rVert$", {"en": "$\\lVert p \\rVert + \\lVert r \\rVert = \\lVert v \\rVert$: the lengths do not add up like that. The two parts are at a right angle, so their squares do.", "vi": "$\\lVert p \\rVert + \\lVert r \\rVert = \\lVert v \\rVert$: các độ dài không cộng như vậy. Hai phần vuông góc với nhau, nên phải cộng các bình phương."}),
]
WHY = {
    "en": "The right angle decides it: $r \\cdot d = 0$. So $r$ adds nothing to $v \\cdot d = p \\cdot d + r \\cdot d$, and all of $v \\cdot d$ comes from $p$.",
    "vi": "Góc vuông quyết định tất cả: $r \\cdot d = 0$. Vì vậy $r$ không góp gì vào $v \\cdot d = p \\cdot d + r \\cdot d$, và toàn bộ $v \\cdot d$ đến từ $p$.",
}
HINTS = [
    {"en": "Draw $v$, its shadow $p$ on the line of $d$, and the rest $r$. Where is the right angle?",
     "vi": "Vẽ $v$, cái bóng $p$ của nó trên đường thẳng chứa $d$, và phần còn lại $r$. Góc vuông nằm ở đâu?"},
    {"en": "Test each one on a simple case: $d = (1, 0)$ and $v = (-3, 4)$. Find $p$ and $r$ first.",
     "vi": "Thử từng câu trên một trường hợp đơn giản: $d = (1, 0)$ và $v = (-3, 4)$. Tìm $p$ và $r$ trước."},
]
