---
title: "Đổi cơ sở: một ánh xạ mô tả trên tấm đánh dấu"
label_M: "Ma trận $M$, tác động lên độ dời tính bằng điểm ảnh từ đỉnh $o$, của ánh xạ mà trong toạ độ của tấm đánh dấu có hai cạnh $e_1 = {{ e1 | tex }}$ và $e_2 = {{ e2 | tex }}$ thì đưa $(1, 0)$ tới $({{ map.D[0][0] }}, {{ map.D[1][0] }})$ và $(0, 1)$ tới $({{ map.D[0][1] }}, {{ map.D[1][1] }})$: từng phần tử như khi bạn viết trên giấy"
label_c2: "Toạ độ của vectơ $w = {{ k2.w_recipe }}$ trong cơ sở $f_1 = {{ f1 | tex }}$, $f_2 = {{ f2 | tex }}$: số đứng trước $f_1$ ở ô trên, số đứng trước $f_2$ ở ô dưới"
---
Vẫn tấm đánh dấu (marker) của bạn, với hai cạnh viết thành vectơ trong ảnh:

$$
e_1 = {{ e1 | tex }} \qquad e_2 = {{ e2 | tex }}
$$

## Một ánh xạ mô tả trên tấm đánh dấu

Một ứng dụng vẽ một bức tranh đè lên tấm đánh dấu, và lưu nó theo toạ độ tấm đánh dấu. Bây giờ ứng dụng thay đổi bức tranh bằng một ánh xạ tuyến tính (linear map) của các toạ độ đó. Đỉnh $o$ đứng yên.

{% if map.kind == "turn" -%}
Ánh xạ **xoay** bức tranh một phần tư vòng quanh $o$: điểm $(1, 0)$ của tấm đánh dấu đi tới $({{ map.D[0][0] }}, {{ map.D[1][0] }})$, và $(0, 1)$ đi tới $({{ map.D[0][1] }}, {{ map.D[1][1] }})$.
{%- elif map.kind == "mirror" -%}
Ánh xạ **lật** bức tranh như soi gương, với gương đặt dọc theo cạnh {{ "thứ nhất" if map.D[0][0] == 1 else "thứ hai" }}: điểm $(1, 0)$ của tấm đánh dấu {% if map.D[0][0] == 1 %}đứng yên, và $(0, 1)$ đi tới $(0, -1)${% else %}đi tới $(-1, 0)$, và $(0, 1)$ đứng yên{% endif %}.
{%- elif map.kind == "swap" -%}
Ánh xạ làm hai cạnh **đổi chỗ cho nhau**: điểm $(1, 0)$ của tấm đánh dấu đi tới $(0, 1)$, và $(0, 1)$ đi tới $(1, 0)$.
{%- else -%}
Ánh xạ **kéo giãn** bức tranh dọc theo các cạnh: điểm $(1, 0)$ của tấm đánh dấu {% if map.D[0][0] == 1 %}đứng yên{% else %}đi tới $({{ map.D[0][0] }}, 0)${% endif %}, và $(0, 1)$ {% if map.D[1][1] == 1 %}đứng yên{% else %}đi tới $(0, {{ map.D[1][1] }})${% endif %}.
{%- endif %}

Chương trình vẽ thì làm việc với điểm ảnh. Nó viết mỗi điểm thành $o + d$, trong đó $d$ là **độ dời** (offset) tính từ đỉnh $o$, và nó cần chính ánh xạ đó dưới dạng một ma trận $M$ tác động lên độ dời: ánh xạ đưa điểm có độ dời $d$ tới điểm có độ dời $M d$.

## Tấm đánh dấu thứ hai

Trong cùng bức ảnh còn có một tấm đánh dấu thứ hai. Hai cạnh của nó là

$$
f_1 = {{ f1 | tex }} \qquad f_2 = {{ f2 | tex }}
$$

![Trái: tấm đánh dấu của bạn. Phải: tấm đánh dấu thứ hai. Mỗi ô vuông nhỏ là một điểm ảnh.](figure:two_markers)

Một vectơ $w$ trong ảnh được đo bằng hai cạnh của tấm đánh dấu của bạn:

$$
w = {{ k2.w_recipe }}
$$

## Cần nộp

- $M$, từng phần tử như khi bạn viết trên giấy.
- Toạ độ của $w$ trong cơ sở $f_1$, $f_2$: hai số $c'_1$ và $c'_2$ sao cho $w = c'_1\,f_1 + c'_2\,f_2$. Điền $c'_1$ vào ô trên và $c'_2$ vào ô dưới.
