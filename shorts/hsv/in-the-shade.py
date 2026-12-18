"""What a shadow does to hue, saturation and value."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "A shadow multiplies $R$, $G$ and $B$ of a coloured pixel by the same factor, 0.5. What changes in HSV?",
    "vi": "Một bóng râm nhân $R$, $G$ và $B$ của một điểm ảnh màu với cùng hệ số 0.5. Trong HSV, cái gì thay đổi?",
}
RIGHT = {"en": "only $V$", "vi": "chỉ $V$"}
WRONG = [
    ({"en": "$S$ and $V$", "vi": "$S$ và $V$"}, {"en": "$S$ is a ratio, $(\\max - \\min) / \\max$. The factor cancels.", "vi": "$S$ là một tỉ số, $(\\max - \\min) / \\max$. Hệ số bị triệt tiêu."}),
    ({"en": "all three", "vi": "cả ba"}, {"en": "The hue is made of ratios too, so a common factor cancels.", "vi": "Sắc độ cũng dựng từ các tỉ số, nên hệ số chung bị triệt tiêu."}),
    ({"en": "nothing", "vi": "không gì cả"}, {"en": "The pixel does get darker: its maximum is halved.", "vi": "Điểm ảnh có tối đi: giá trị lớn nhất giảm một nửa."}),
]
WHY = {
    "en": "The maximum is halved, but $H$ and $S$ are ratios, so the factor cancels. That is why a threshold on hue survives changing light.",
    "vi": "Giá trị lớn nhất giảm một nửa, còn $H$ và $S$ là các tỉ số nên hệ số bị triệt tiêu. Vì vậy ngưỡng đặt trên sắc độ chịu được ánh sáng thay đổi.",
}
HINTS = [
    {"en": "$V$ is the largest channel, and $S = (\\max - \\min) / \\max$. Put half of every channel into both.", "vi": "$V$ là kênh lớn nhất, còn $S = (\\max - \\min) / \\max$. Hãy thay mỗi kênh bằng một nửa của nó vào cả hai."},
    {"en": "The hue is a ratio as well: a difference of two channels, divided by $\\max - \\min$. What does a common factor do to a ratio?", "vi": "Sắc độ cũng là một tỉ số: hiệu của hai kênh chia cho $\\max - \\min$. Một hệ số chung làm gì với một tỉ số?"},
]
