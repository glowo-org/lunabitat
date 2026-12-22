---
title: Hai quy trình
label_M1: "Ma trận $M_1$ của quy trình 1 (trước tiên {% if two.first == 'stretch' %}phép kéo giãn $S$, sau đó phép quay $R${% else %}phép quay $R$, sau đó phép kéo giãn $S${% endif %}), với $S = {{ two.S | tex }}$ và $R = {{ two.R | tex }}$: điền từng phần tử như khi bạn viết ra giấy"
label_M2: "Ma trận $M_2$ của quy trình 2 (trước tiên {% if two.first == 'stretch' %}phép quay $R$, sau đó phép kéo giãn $S${% else %}phép kéo giãn $S$, sau đó phép quay $R${% endif %}), với cùng $S$ và $R$"
label_k1: "Nơi quy trình 1 đưa điểm $K = ({{ two.K | join(', ') }})$ tới: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
label_k2: "Nơi quy trình 2 đưa cùng điểm $K$ tới"
---
Một bức ảnh đi qua một quy trình (pipeline): một bước kéo giãn nó, một bước khác quay nó, và mỗi bước là một ma trận. Tích của hai ma trận chạy hai bước như một:

$$
(AB)\,x = A\,(Bx) \qquad \text{với mọi vectơ } x
$$

Đọc vế phải từ trong ra ngoài: $B$ tác động lên $x$ trước, rồi $A$ tác động lên kết quả.

## Hai bước

Làm việc trên giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng lên. Một bước là **phép kéo giãn** (stretch) dọc theo các trục. Nó {% if two.a == 1 %}giữ nguyên mọi toạ độ $x$ và nhân mọi toạ độ $y$ với {{ two.b }}{% elif two.b == 1 %}nhân mọi toạ độ $x$ với {{ two.a }} và giữ nguyên mọi toạ độ $y${% else %}nhân mọi toạ độ $x$ với {{ two.a }} và mọi toạ độ $y$ với {{ two.b }}{% endif %}. Bước kia là **phép quay** (rotation) quanh gốc toạ độ, {% if two.kind == "quarter" %}một phần tư vòng{% else %}khoảng ${{ two.deg }}^\circ${% endif %}:

$$
S = {{ two.S | tex }} \qquad R = {{ two.R | tex }}
$$

![Từng bước riêng lẻ, trên hình vuông đơn vị và chữ F (nét đứt: trước bước đó). Mũi tên xanh dương và mũi tên cam là các cột của ma trận. Bên phải: điểm mốc $K$.](figure:two_steps)

Hai quy trình dùng hai bước này, theo hai thứ tự khác nhau:

{% if two.first == "stretch" -%}
- **Quy trình 1**: trước tiên phép kéo giãn $S$, sau đó phép quay $R$.
- **Quy trình 2**: trước tiên phép quay $R$, sau đó phép kéo giãn $S$.
{%- else -%}
- **Quy trình 1**: trước tiên phép quay $R$, sau đó phép kéo giãn $S$.
- **Quy trình 2**: trước tiên phép kéo giãn $S$, sau đó phép quay $R$.
{%- endif %}

## Yêu cầu

1. Viết ma trận $M_1$ của quy trình 1: ma trận duy nhất sao cho $M_1 x$ là nơi quy trình đưa điểm $x$ tới, với mọi $x$.
2. Viết ma trận $M_2$ của quy trình 2 theo cùng cách.
3. Một điểm mốc (keypoint) được đánh dấu tại $K = ({{ two.K | join(", ") }})$. Mỗi quy trình đưa nó tới đâu?

## Cần nộp

- $M_1$ và $M_2$, mỗi ma trận điền từng phần tử như khi bạn viết ra giấy.
- Nơi quy trình 1 đưa $K$ tới, và nơi quy trình 2 đưa nó tới: mỗi điểm có toạ độ $x$ ở ô trên và toạ độ $y$ ở ô dưới.
