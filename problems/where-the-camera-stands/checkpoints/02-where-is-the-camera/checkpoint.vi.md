---
title: Máy ảnh ở đâu?
label_origin: "{% if pose.mode == 'w2c' %}Vị trí $C$ của máy ảnh trong toạ độ thế giới, với tư thế $X_{\text{cam}} = R\,X_{\text{world}} + t$ có $R = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ và $t = ({{ pose.v | join(', ') }})$: ba phần tử của nó từ trên xuống dưới{% else %}Gốc toạ độ thế giới trong toạ độ máy ảnh ($t$ của $X_{\text{cam}} = R\,X_{\text{world}} + t$), với tư thế $X_{\text{world}} = Q\,X_{\text{cam}} + C$ có $Q = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ và $C = ({{ pose.v | join(', ') }})$: ba phần tử của nó từ trên xuống dưới{% endif %}"
label_ray: "{% if pose.mode == 'w2c' %}Hướng mà trong toạ độ máy ảnh là $d = ({{ pose.d | join(', ') }})$, viết trong toạ độ thế giới{% else %}Hướng mà trong toạ độ thế giới là $d = ({{ pose.d | join(', ') }})$, viết trong toạ độ máy ảnh{% endif %}: ba phần tử của nó từ trên xuống dưới"
---
**Tư thế (pose)** của một máy ảnh dẫn từ thế giới vào máy ảnh, bằng một phép quay $R$ và một phép tịnh tiến (translation) $t$:

$$
X_{\text{cam}} = R\,X_{\text{world}} + t
$$

Bạn đưa vào toạ độ thế giới của một điểm, và nhận về toạ độ máy ảnh của chính điểm đó: nó nằm bên phải máy ảnh bao xa, bên dưới bao xa, và phía trước bao xa.

Rất dễ tưởng rằng $t$ là vị trí của máy ảnh. Nhưng hãy thử đưa gốc toạ độ thế giới vào: $X_{\text{world}} = 0$ cho $X_{\text{cam}} = t$. Vậy $t$ là **gốc toạ độ thế giới, theo cách máy ảnh nhìn thấy nó**. Còn chính máy ảnh là điểm $C$ duy nhất có mọi toạ độ máy ảnh bằng 0:

$$
R\,C + t = 0
$$

![Một máy ảnh trên bản vẽ mặt bằng, đứng ở $C = (5, 0)$, với $t = (-4, 3)$. Từ máy ảnh, đường nét đứt đi $-4$ dọc theo $x_c$ và $+3$ dọc theo $y_c$ thì tới gốc toạ độ thế giới. Vòng tròn đỏ là $-t$ đếm dọc theo các trục của thế giới: máy ảnh cũng không ở đó.](figure:floor_plan)

Tư thế di chuyển các điểm. Còn một **hướng (direction)** là đường đi từ một điểm tới một điểm khác, chẳng hạn tia mà một điểm ảnh nhìn theo. Với hai điểm $A$ và $B$,

$$
(R\,A + t) - (R\,B + t) = R\,(A - B)
$$

Phép tịnh tiến bị triệt tiêu: một hướng chỉ bị quay.
{% if pose.mode == 'w2c' %}
## Máy ảnh của bạn

Đây là tư thế của một bức ảnh, viết theo dạng ở trên. Trục $z$ của thế giới hướng lên trên.

$$
R = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad t = {{ pose.v | tex }}
$$

Một điểm ảnh của bức ảnh nhìn theo hướng sau, trong toạ độ máy ảnh:

$$
d = {{ pose.d | tex }}
$$

![Cảnh của bạn trong toạ độ máy ảnh: máy ảnh (tam giác nhỏ đánh dấu cạnh trên của ảnh), mũi tên nét đứt $t$ tới gốc toạ độ thế giới, và $d$ màu xanh lục. Các mũi tên màu là các trục của thế giới, còn hình vuông xám là một mảnh mặt đất.](figure:your_pose)

## Nhiệm vụ

1. Tìm $C$, vị trí của máy ảnh trong toạ độ thế giới.
2. Tìm hướng của điểm ảnh đó trong toạ độ thế giới.

## Cần nộp

- $C$: ba phần tử từ trên xuống dưới.
- Hướng trong toạ độ thế giới: ba phần tử từ trên xuống dưới. Đừng thay đổi độ dài của nó.
{% else %}
## Tư thế, lưu theo chiều ngược lại

Nhiều tệp, chẳng hạn nhật ký bay của drone, lưu tư thế theo chiều ngược lại. Ma trận của chúng dẫn ra khỏi máy ảnh:

$$
X_{\text{world}} = Q\,X_{\text{cam}} + C
$$

Ở dạng này, phép tịnh tiến **đúng là** vị trí của máy ảnh: $X_{\text{cam}} = 0$ cho $C$. Đây là tư thế của một bức ảnh chụp từ drone, lưu theo cách này. Trục $z$ của thế giới hướng lên trên.

$$
Q = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad C = {{ pose.v | tex }}
$$

Nhật ký còn ghi hướng bay của drone, trong toạ độ thế giới:

$$
d = {{ pose.d | tex }}
$$

![Cảnh của bạn trong toạ độ thế giới: mũi tên nét đứt $C$ tới máy ảnh (tam giác nhỏ đánh dấu cạnh trên của ảnh), và $d$ màu xanh lục. Các mũi tên màu là các trục của máy ảnh, còn hình vuông xám là một mảnh mặt đất.](figure:your_pose)

Code của bạn thì cần tư thế dẫn vào máy ảnh, $X_{\text{cam}} = R\,X_{\text{world}} + t$.

## Nhiệm vụ

1. Tìm $t$ của tư thế đó: gốc toạ độ thế giới trong toạ độ máy ảnh.
2. Tìm hướng bay của drone trong toạ độ máy ảnh.

## Cần nộp

- $t$: ba phần tử từ trên xuống dưới.
- Hướng trong toạ độ máy ảnh: ba phần tử từ trên xuống dưới. Đừng thay đổi độ dài của nó.
{% endif %}
Mọi phần tử đều là số nguyên.

<!-- hints -->
Một phép quay: ${{ 'R' if pose.mode == 'w2c' else 'Q' }}^\top {{ 'R' if pose.mode == 'w2c' else 'Q' }}$ bằng gì?
<!-- /hints -->

## Ghi chú

Phép quay giữ nguyên độ dài, nên đáp án thứ nhất dài bằng ${{ 't' if pose.mode == 'w2c' else 'C' }}$, và đáp án thứ hai dài bằng $d$. Bạn có thể dùng điều này để kiểm tra, nhưng nó không phát hiện được ${{ '-t' if pose.mode == 'w2c' else '-C' }}$, vì vectơ này cũng có cùng độ dài.
