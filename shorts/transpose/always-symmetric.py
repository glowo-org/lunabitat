"""Which matrices equal their own transpose whatever the numbers are."""
KIND = "multi"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "$A$ can be any square matrix. A matrix is symmetric when it equals its own transpose. Which of these are always symmetric? Tick all.",
    "vi": "$A$ là một ma trận vuông bất kỳ. Một ma trận là đối xứng khi nó bằng chuyển vị của chính nó. Những ma trận nào luôn đối xứng? Chọn tất cả.",
}
RIGHT = ["$A A^\\top$", "$A + A^\\top$"]
WRONG = [
    ("$A A$", {"en": "$AA$: its transpose is $A^\\top A^\\top$, in general another matrix.", "vi": "$AA$: chuyển vị của nó là $A^\\top A^\\top$, nói chung là một ma trận khác."}),
    ("$A - A^\\top$", {"en": "$A - A^\\top$: its transpose is $A^\\top - A$, the same numbers with the opposite sign.", "vi": "$A - A^\\top$: chuyển vị của nó là $A^\\top - A$, cùng các số đó nhưng ngược dấu."}),
    ({"en": "$ST$, with $S$ and $T$ symmetric", "vi": "$ST$, với $S$ và $T$ đối xứng"}, {"en": "$ST$: its transpose is $T^\\top S^\\top = TS$. The order is reversed, and that usually gives another matrix.", "vi": "$ST$: chuyển vị của nó là $T^\\top S^\\top = TS$. Thứ tự bị đảo ngược, và thường thì ra một ma trận khác."}),
]
WHY = {
    "en": "Transpose each one and compare. $(A A^\\top)^\\top = (A^\\top)^\\top A^\\top = A A^\\top$, and in $A + A^\\top$ the two terms only change places.",
    "vi": "Chuyển vị từng ma trận rồi so sánh. $(A A^\\top)^\\top = (A^\\top)^\\top A^\\top = A A^\\top$, còn trong $A + A^\\top$, hai số hạng chỉ đổi chỗ cho nhau.",
}
HINTS = [
    {"en": "How can you test one of them? Transpose it, and see whether you get the same expression back.",
     "vi": "Kiểm tra một ma trận bằng cách nào? Chuyển vị nó, rồi xem có ra lại đúng biểu thức cũ không."},
    {"en": "Use $(XY)^\\top = Y^\\top X^\\top$ and $(X^\\top)^\\top = X$. A sum or a difference is transposed term by term.",
     "vi": "Dùng $(XY)^\\top = Y^\\top X^\\top$ và $(X^\\top)^\\top = X$. Tổng hay hiệu thì chuyển vị từng số hạng."},
]
