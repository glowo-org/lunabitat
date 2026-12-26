## Mỗi bên của 1 là một luỹ thừa

Gọi diện tích của hộp (box) là $A$. Mỗi cạnh của vật (object) dài gấp $s$ lần, nên vật có diện tích $s^2 A$.

Vật nhỏ hơn thì nằm trong hộp. Khi đó phần giao là cả vật, còn phần hợp là cả hộp. Vật lớn hơn thì chứa hộp bên trong, và hai diện tích đổi chỗ cho nhau:

$$
s < 1: \ \frac{s^2 A}{A} = s^2 \qquad\qquad s > 1: \ \frac{A}{s^2 A} = \frac{1}{s^2} = s^{-2}
$$

Vậy bạn cần dùng quy tắc hai lần, với $n = 2$ và với $n = -2$:

$$
2s = 2 \cdot {{ s0 }} = {{ show.shrunk }} \qquad\qquad {-2}\,s^{-3} = -\frac{2}{ {{- g -}} ^3} {{ show.grown }}
$$

Với câu hỏi cuối, hãy đi ngược lại. Độ dốc (slope) $-\frac{2}{s^3}$ bằng $-{{ show.k }}$ khi $s^3 = {{ show.cube }}$, và như vậy $s = {{ show.s1 }}$.

![IoU tại mọi kích thước $s$, và độ dốc của nó tại ba kích thước của bạn. Nó giảm nhanh nhất ngay sau $s = 1$.](figure:both_sides_of_one)

## Quy tắc này từ đâu mà có

Lấy $s^3$ và một bước $h$. Khi đó $(s + h)^3$ là ba dấu ngoặc nhân với nhau. Lấy $s$ từ cả ba, bạn được $s^3$, giá trị cũ. Lấy $h$ từ một dấu ngoặc và $s$ từ hai dấu ngoặc còn lại: có ba cách làm như vậy, nên bạn được $3\,s^2 h$. Mọi số hạng khác đều có ít nhất hai thừa số $h$. Chia cho $h$, cho nó nhỏ dần, và chỉ còn lại $3\,s^2$.

Với $n$ dấu ngoặc thì được $n\,s^{n-1}$. Quy tắc này cũng đúng khi $n$ âm, và khi $n$ là phân số. Hãy kiểm tra trường hợp âm của bạn bằng một bước nhỏ: từ $s = {{ g }}$ đến ${{ show.g_next }}$, IoU giảm ${{ show.fall }}$. Chia cho $0.001$, ta được độ dốc khoảng ${{ show.check }}$, gần với ${{ show.grown_short }}$ của bạn.

## Bớt 1 từ $-2$

Lỗi hay gặp là viết $-2\,s^{-1}$. Nhưng $-2$ bớt đi 1 là $-3$.

## Tiếp theo

Ở đây mọi cạnh cùng dài ra, theo cùng một số $s$. Khi vật trượt đi, hai cạnh của phần giao ngắn lại, mỗi cạnh theo tốc độ riêng của nó.
