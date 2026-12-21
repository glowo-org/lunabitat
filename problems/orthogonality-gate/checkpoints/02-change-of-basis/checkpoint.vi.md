---
title: "Đổi cơ sở: một ánh xạ cho trên tấm đánh dấu"
label_M: "Ma trận $M$, tác động lên độ dời tính bằng điểm ảnh từ đỉnh $o$, của ánh xạ mà trong toạ độ của tấm đánh dấu có hai cạnh $e_1 = {{ e1 | tex }}$ và $e_2 = {{ e2 | tex }}$ thì đưa $(1, 0)$ tới $({{ map.D[0][0] }}, {{ map.D[1][0] }})$ và $(0, 1)$ tới $({{ map.D[0][1] }}, {{ map.D[1][1] }})$: từng phần tử như khi bạn viết trên giấy"
label_c2: "Toạ độ của vectơ $w = {{ k2.w_recipe }}$ trong cơ sở $f_1 = {{ f1 | tex }}$, $f_2 = {{ f2 | tex }}$: số đứng trước $f_1$ ở ô trên, số đứng trước $f_2$ ở ô dưới"
---
Lại là tấm đánh dấu (marker) của bạn, với hai cạnh của nó viết thành vectơ của ảnh:

$$
e_1 = {{ e1 | tex }} \qquad e_2 = {{ e2 | tex }}
$$

## Một ánh xạ cho trên tấm đánh dấu

Một ứng dụng vẽ một bức tranh đè lên tấm đánh dấu, và nó giữ bức tranh đó trong toạ độ tấm đánh dấu. Bây giờ nó thay đổi bức tranh bằng một ánh xạ tuyến tính (linear map) của các toạ độ đó, và ánh xạ này để đỉnh $o$ ở nguyên chỗ.

{% if map.kind == "turn" -%}
Ánh xạ **xoay** bức tranh một phần tư vòng quanh $o$: điểm $(1, 0)$ của tấm đánh dấu đi tới $({{ map.D[0][0] }}, {{ map.D[1][0] }})$, và $(0, 1)$ đi tới $({{ map.D[0][1] }}, {{ map.D[1][1] }})$.
{%- elif map.kind == "mirror" -%}
Ánh xạ **lật** bức tranh như qua gương, với đường gương là đường thẳng của cạnh {{ "thứ nhất" if map.D[0][0] == 1 else "thứ hai" }}: điểm $(1, 0)$ của tấm đánh dấu {% if map.D[0][0] == 1 %}ở nguyên chỗ, và $(0, 1)$ đi tới $(0, -1)${% else %}đi tới $(-1, 0)$, và $(0, 1)$ ở nguyên chỗ{% endif %}.
{%- elif map.kind == "swap" -%}
Ánh xạ làm hai cạnh **đổi chỗ cho nhau**: điểm $(1, 0)$ của tấm đánh dấu đi tới $(0, 1)$, và $(0, 1)$ đi tới $(1, 0)$.
{%- else -%}
Ánh xạ **kéo giãn** bức tranh dọc theo các cạnh: điểm $(1, 0)$ của tấm đánh dấu {% if map.D[0][0] == 1 %}ở nguyên chỗ{% else %}đi tới $({{ map.D[0][0] }}, 0)${% endif %}, và $(0, 1)$ {% if map.D[1][1] == 1 %}ở nguyên chỗ{% else %}đi tới $(0, {{ map.D[1][1] }})${% endif %}.
{%- endif %}

Chương trình vẽ thì làm việc trong ảnh. Nó viết một điểm của bức tranh là $o + d$, trong đó **độ dời (offset)** $d$ là một vectơ tính bằng điểm ảnh. Nó cần cùng ánh xạ đó dưới dạng một ma trận $M$ tác động lên các độ dời: khi một điểm có độ dời $d$, ánh xạ đưa nó tới điểm có độ dời $M d$.

## Tấm đánh dấu thứ hai

Một tấm đánh dấu thứ hai nằm trong cùng bức ảnh. Hai cạnh của nó là

$$
f_1 = {{ f1 | tex }} \qquad f_2 = {{ f2 | tex }}
$$

![Trái: tấm đánh dấu của bạn, với đỉnh $o$ và hai cạnh $e_1$, $e_2$. Phải: tấm đánh dấu thứ hai, với hai cạnh $f_1$, $f_2$. Mỗi ô vuông nhỏ là một điểm ảnh.](figure:two_markers)

Bức ảnh là một khung hình của một video. Tới khung hình kế tiếp, một điểm của ảnh đã đi một vectơ $w$. Đo bằng các cạnh của tấm đánh dấu của bạn, vectơ đó là

$$
w = {{ k2.w_recipe }}
$$

## Cần nộp

- $M$, từng phần tử như khi bạn viết trên giấy: hai hàng, mỗi hàng hai ô. Phân số thì gõ đúng như nó, ví dụ `9/7`.
- Toạ độ của $w$ trong cơ sở $f_1$, $f_2$: hai số $c'_1$ và $c'_2$ sao cho $w = c'_1\,f_1 + c'_2\,f_2$. Điền $c'_1$ ở ô trên và $c'_2$ ở ô dưới.

Cả hai phải chính xác.
