---
title: Hai quy trình
label_M1: "Ma trận $M_1$ của quy trình 1 (trước tiên {% if two.first == 'stretch' %}phép kéo giãn $S$, sau đó phép quay $R${% else %}phép quay $R$, sau đó phép kéo giãn $S${% endif %}), với $S = {{ two.S | tex }}$ và $R = {{ two.R | tex }}$: điền từng phần tử như khi bạn viết ra giấy"
label_M2: "Ma trận $M_2$ của quy trình 2 (trước tiên {% if two.first == 'stretch' %}phép quay $R$, sau đó phép kéo giãn $S${% else %}phép kéo giãn $S$, sau đó phép quay $R${% endif %}), với cùng $S$ và $R$"
label_k1: "Nơi quy trình 1 đưa điểm $K = ({{ two.K | join(', ') }})$ tới: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
label_k2: "Nơi quy trình 2 đưa cùng điểm $K$ tới"
---
Hãy nghĩ tới một bức ảnh đi qua một quy trình huấn luyện (training pipeline). Một bước kéo giãn nó, bước sau xoay nó, và mỗi bước là một ma trận. *Points as Rows* đã cho bạn công cụ để chạy hai bước như một, đó là tích:

$$
(AB)\,x = A\,(Bx) \qquad \text{với mọi vectơ } x
$$

Đọc vế phải từ trong ra ngoài: $B$ tác động lên $x$ trước, rồi $A$ tác động lên kết quả. Một ma trận $AB$ làm công việc của cả hai bước. Ví dụ, nếu $B$ nhân mọi toạ độ $x$ với 5 và $A$ là phép quay một phần tư vòng ngược chiều kim đồng hồ, thì điểm $(1, 0)$ đi tới $(5, 0)$, rồi tới $(0, 5)$: đó là $(AB)$ nhân với $(1, 0)$.

Cũng trang đó đã cho thấy $AB$ và $BA$ thường là hai ma trận khác nhau. Ở đây bạn sẽ thấy sự khác nhau đó làm gì với một bức hình.

## Hai bước

Làm việc trên giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng lên.

Bước thứ nhất là một **phép kéo giãn** (stretch) dọc theo các trục. Nó {% if two.a == 1 %}giữ nguyên mọi toạ độ $x$ và nhân mọi toạ độ $y$ với {{ two.b }}{% elif two.b == 1 %}nhân mọi toạ độ $x$ với {{ two.a }} và giữ nguyên mọi toạ độ $y${% else %}nhân mọi toạ độ $x$ với {{ two.a }} và mọi toạ độ $y$ với {{ two.b }}{% endif %}:

$$
S = {{ two.S | tex }}
$$

Bước thứ hai là một **phép quay** (rotation) quanh gốc toạ độ, {% if two.kind == "quarter" %}một phần tư vòng{% else %}khoảng ${{ two.deg }}^\circ${% endif %}:

$$
R = {{ two.R | tex }}
$$

![Từng bước riêng lẻ, trên hình vuông đơn vị và chữ F (nét đứt: trước bước đó). Mũi tên xanh dương và mũi tên cam là nơi $e_1$ và $e_2$ rơi tới: các cột của ma trận. Bên phải: điểm mốc $K$.](figure:two_steps)

Như trong *Rotation, Scale, Shear, Mirror*, các cột của một ma trận là nơi nó đưa $e_1$ và $e_2$ tới. Bạn không cần biết $R$ quay theo chiều nào: ma trận của nó là đủ.

## Hai quy trình

Cả hai quy trình dùng hai bước này, theo hai thứ tự khác nhau.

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

- $M_1$ và $M_2$, mỗi ma trận điền từng phần tử như khi bạn viết ra giấy: biểu mẫu hiện hai hàng, mỗi hàng hai ô, cho mỗi ma trận.
- Nơi quy trình 1 đưa $K$ tới, và nơi quy trình 2 đưa nó tới: mỗi điểm có toạ độ $x$ ở ô trên và toạ độ $y$ ở ô dưới.
