---
title: Máy ảnh ở đâu?
label_origin: "{% if pose.mode == 'w2c' %}Vị trí $C$ của máy ảnh trong toạ độ thế giới, với tư thế $X_{\text{cam}} = R\,X_{\text{world}} + t$ có $R = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ và $t = ({{ pose.v | join(', ') }})$: ba phần tử của nó từ trên xuống dưới{% else %}Gốc toạ độ thế giới trong toạ độ máy ảnh ($t$ của $X_{\text{cam}} = R\,X_{\text{world}} + t$), với tư thế $X_{\text{world}} = Q\,X_{\text{cam}} + C$ có $Q = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ và $C = ({{ pose.v | join(', ') }})$: ba phần tử của nó từ trên xuống dưới{% endif %}"
label_ray: "{% if pose.mode == 'w2c' %}Hướng mà trong toạ độ máy ảnh là $d = ({{ pose.d | join(', ') }})$, viết trong toạ độ thế giới{% else %}Hướng mà trong toạ độ thế giới là $d = ({{ pose.d | join(', ') }})$, viết trong toạ độ máy ảnh{% endif %}: ba phần tử của nó từ trên xuống dưới"
---
## Một tư thế dẫn vào trong máy ảnh

Một máy ảnh đứng ở đâu đó trong thế giới và nhìn về một hướng nào đó. **Tư thế (pose)** của nó cho biết điều này, bằng một phép quay $R$ và một phép tịnh tiến (translation) $t$:

$$
X_{\text{cam}} = R\,X_{\text{world}} + t
$$

Bạn đưa vào một điểm theo toạ độ thế giới của nó, và nhận được cùng điểm đó trong toạ độ máy ảnh: nó nằm bên phải máy ảnh bao xa, bên dưới bao xa, và phía trước bao xa. Thế giới có trục $z$ hướng lên trên.

## $t$ là gì, và không phải là gì

Hãy bắt đầu trong mặt phẳng, với một máy ảnh trên một bản vẽ mặt bằng. Nó có hai trục riêng, $x_c$ và $y_c$, và tư thế của nó là

$$
X_{\text{cam}} = \begin{bmatrix} 0.8 & 0.6 \\ -0.6 & 0.8 \end{bmatrix} X_{\text{world}} + \begin{bmatrix} -4 \\ 3 \end{bmatrix}
$$

![Một máy ảnh trên bản vẽ mặt bằng. Nó đứng ở $C$ và có các trục $x_c$ và $y_c$. Đường nét đứt dẫn từ máy ảnh tới gốc toạ độ thế giới: $-4$ dọc theo $x_c$, rồi $+3$ dọc theo $y_c$.](figure:floor_plan)

Đưa gốc toạ độ thế giới vào tư thế: $X_{\text{world}} = (0, 0)$ cho $X_{\text{cam}} = t$. Vậy $t$ là **gốc toạ độ thế giới, như máy ảnh nhìn thấy nó**. Hãy đi theo đường nét đứt trong hình: từ máy ảnh, đi $-4$ dọc theo $x_c$ rồi $+3$ dọc theo $y_c$, và bạn đứng đúng ở gốc toạ độ thế giới.

Vậy $t$ không phải vị trí của máy ảnh. Điểm $-t = (4, -3)$ cũng không phải vị trí của máy ảnh: hãy nhìn vòng tròn đỏ. Nó cách gốc đúng khoảng cách 5, nhưng các số $-4$ và $3$ được đếm dọc theo các trục của máy ảnh, còn vòng tròn đỏ đếm chúng dọc theo các trục của thế giới.

Vậy máy ảnh ở đâu? Nó là điểm duy nhất có mọi toạ độ máy ảnh bằng không:

$$
R\,C + t = 0
$$

Trên bản vẽ, $C = (5, 0)$. Hãy kiểm tra: $R\,C = (4, -3)$, và $(4, -3) + (-4, 3) = (0, 0)$.

Để lấy $C$ ra khỏi phương trình này, bạn phải hoàn tác $R$. Checkpoint 1 đã cho biết cách hoàn tác một phép quay.

## Điểm và hướng

Một tư thế di chuyển các điểm. Một **hướng (direction)** là thứ khác: đường đi từ một điểm tới một điểm khác, chẳng hạn tia mà một điểm ảnh nhìn dọc theo. Lấy hai điểm $A$ và $B$ và đưa cả hai qua tư thế. Đường đi từ điểm này tới điểm kia trở thành

$$
(R\,A + t) - (R\,B + t) = R\,(A - B)
$$

Phép tịnh tiến bị triệt tiêu. Một hướng không có vị trí, nên nó chỉ bị quay.

<!-- page -->
{% if pose.mode == 'w2c' %}
## Máy ảnh của bạn

Một chương trình dựng lại cảnh từ ảnh chụp, chẳng hạn COLMAP, lưu một tư thế cho mỗi bức ảnh, theo dạng ở trên. Đây là tư thế của một bức ảnh:

$$
X_{\text{cam}} = R\,X_{\text{world}} + t \qquad R = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad t = {{ pose.v | tex }}
$$

![Cảnh của bạn trong toạ độ máy ảnh. Máy ảnh ở gốc và nhìn dọc theo $z_c$; tam giác nhỏ đánh dấu cạnh trên của ảnh. Mũi tên nét đứt $t$ dẫn tới gốc toạ độ thế giới. Các mũi tên màu ở đó là các trục của thế giới $x_w$, $y_w$, $z_w$, chính là các cột của $R$, và hình vuông xám là một mảnh mặt đất.](figure:your_pose)

Một điểm ảnh của bức ảnh nhìn dọc theo hướng

$$
d = {{ pose.d | tex }}
$$

trong toạ độ máy ảnh: mũi tên xanh lục.

## Nhiệm vụ

1. Tìm $C$, vị trí của máy ảnh trong toạ độ thế giới.
2. Tìm hướng của điểm ảnh đó trong toạ độ thế giới.

## Cần nộp

- $C$: ba phần tử của nó từ trên xuống dưới.
- Hướng trong toạ độ thế giới: ba phần tử của nó từ trên xuống dưới. Đừng thay đổi độ dài của nó.

Cả hai đều là số nguyên.
{% else %}
## Tư thế, lưu theo chiều ngược lại

Nhiều tệp lưu tư thế theo chiều ngược lại. Các bộ dữ liệu NeRF làm vậy, và nhật ký bay của drone cũng vậy. Ma trận của chúng dẫn ra khỏi máy ảnh:

$$
X_{\text{world}} = Q\,X_{\text{cam}} + C
$$

Đưa vào $X_{\text{cam}} = (0, 0, 0)$, tức chính máy ảnh, và bạn nhận được $C$: ở dạng này, phép tịnh tiến **chính là** vị trí của máy ảnh. Còn các cột của $Q$ là ba trục của máy ảnh, trong toạ độ thế giới.

Đây là tư thế của một bức ảnh chụp từ drone, lưu theo cách này:

$$
Q = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad C = {{ pose.v | tex }}
$$

![Cảnh của bạn trong toạ độ thế giới. Hình vuông xám là một mảnh mặt đất ở gốc toạ độ thế giới. Mũi tên nét đứt $C$ dẫn tới máy ảnh, máy ảnh nhìn dọc theo $z_c$; tam giác nhỏ đánh dấu cạnh trên của ảnh. Các mũi tên màu là các trục của máy ảnh $x_c$, $y_c$, $z_c$, chính là các cột của $Q$.](figure:your_pose)

Code của bạn chiếu các điểm như *Pinhole Camera Projection*, nên nó cần tư thế dẫn vào trong máy ảnh, $X_{\text{cam}} = R\,X_{\text{world}} + t$. $t$ của nó là gốc toạ độ thế giới trong toạ độ máy ảnh.

Nhật ký bay cũng ghi lại hướng mà drone bay:

$$
d = {{ pose.d | tex }}
$$

trong toạ độ thế giới: mũi tên xanh lục.

## Nhiệm vụ

1. Tìm $t$: gốc toạ độ thế giới trong toạ độ máy ảnh.
2. Tìm hướng mà drone bay, trong toạ độ máy ảnh.

## Cần nộp

- $t$: ba phần tử của nó từ trên xuống dưới.
- Hướng trong toạ độ máy ảnh: ba phần tử của nó từ trên xuống dưới. Đừng thay đổi độ dài của nó.

Cả hai đều là số nguyên.
{% endif %}
## Ghi chú

Một phép quay giữ nguyên độ dài. {% if pose.mode == 'w2c' %}Vậy máy ảnh cách gốc toạ độ thế giới đúng bằng khoảng cách từ gốc toạ độ thế giới tới máy ảnh: đáp án thứ nhất của bạn có cùng độ dài với $t$.{% else %}Vậy gốc toạ độ thế giới cách máy ảnh đúng bằng khoảng cách từ máy ảnh tới gốc toạ độ thế giới: đáp án thứ nhất của bạn có cùng độ dài với $C$.{% endif %} Tương tự, đáp án thứ hai của bạn có cùng độ dài với $d$. Hãy dùng cả hai để kiểm tra, nhưng phép kiểm tra này không bắt được {% if pose.mode == 'w2c' %}$-t${% else %}$-C${% endif %}, vì nó cũng có cùng độ dài.
