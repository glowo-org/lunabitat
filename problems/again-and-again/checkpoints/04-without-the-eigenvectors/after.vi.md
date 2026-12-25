{%- set w = pw -%}
## Trị riêng lớn nhất thắng

Ba lượt (pass) của bạn:

$$
x_0 = {{ w.x[0] | tex }} \ \longmapsto\ x_1 = {{ w.x[1] | tex }} \ \longmapsto\ x_2 = {{ w.x[2] | tex }} \ \longmapsto\ x_3 = {{ w.x[3] | tex }}
$$

Bạn không tính chúng, nhưng $M$ có hai vectơ riêng (eigenvector) là $q_1$ và $q_2$, và $x_0$ là một tổ hợp nào đó của chúng, $c_1 q_1 + c_2 q_2$. Mỗi lượt nhân hai phần đó với hai trị riêng (eigenvalue) $\lambda_1$ và $\lambda_2$. Ở đây $\lambda_1$ là trị riêng có giá trị tuyệt đối lớn hơn; dấu của nó không quan trọng:

$$
M^k x_0 = c_1 \lambda_1^k\, q_1 + c_2 \lambda_2^k\, q_2 = \lambda_1^k \left( c_1 q_1 + c_2 \left( \frac{\lambda_2}{\lambda_1} \right)^{k} q_2 \right)
$$

Với $M$ của bạn, tỉ số $\lambda_2 / \lambda_1$ vào khoảng ${{ w.ratio }}$. So với phần dọc theo $q_1$, phần dọc theo $q_2$ bị nhân với tỉ số đó sau mỗi lượt, nên nó nhỏ dần{% if w.negative %}, và nó đổi dấu, vì tỉ số này âm{% endif %}. Vì vậy, miễn là $c_1$ khác 0, các vectơ quay dần về phía đường thẳng của $q_1$:

![Bốn vectơ của bạn, mỗi vectơ được đưa về độ dài 1. Chúng tiến lại gần đường thẳng của $q_1$ (nét đứt){% if w.negative %}, lúc từ phía này, lúc từ phía kia{% endif %}.](figure:turning)

## Thương Rayleigh cho biết gì

{% if w.factor > 1 -%}
$x_3$ của bạn cùng hướng với $({{ w.short | join(", ") }})$, và $M$ đưa vectơ đó tới $({{ w.image | join(", ") }})$. Vậy
{%- else -%}
$M$ đưa $x_3$ của bạn tới $({{ w.image | join(", ") }})$. Vậy
{%- endif %}

$$
r(x_3) = \frac{x_3 \cdot M x_3}{x_3 \cdot x_3} = \frac{ {{ w.top }} }{ {{ w.bottom }} } {% if w.rq_exact %}= {{ w.rq_value }}{% else %}\approx {{ w.rq }}{% endif %}
$$

Hãy thử lại bằng cách cũ: $\lambda^2 - {{ w.trace }}\,\lambda {{ w.det_term }} = 0$ cho $\lambda_1 = {{ w.l1 }}{% if not w.whole %} \approx {{ w.l1_decimal }}{% endif %}$. Chỉ với ba phép nhân, bạn đã tới cách nó khoảng ${{ w.gap }}$.

Đây là **phép lặp luỹ thừa (power iteration)**: nhân, thu ngắn vectơ lại để các con số không quá lớn, rồi lặp lại. Sau đó thương Rayleigh (Rayleigh quotient) cho biết trị riêng. Phương pháp này chỉ cần các tích $Mx$, nên nó dùng được cho cả những ma trận quá lớn, không thể phân tích được. Chuẩn hoá phổ (spectral normalisation), kỹ thuật giúp việc huấn luyện một mạng GAN ổn định, chạy một bước như vậy trong mỗi bước huấn luyện.

## Chia cho $x \cdot x$

Lỗi hay gặp là dừng lại ở $x_3 \cdot M x_3 = {{ w.undivided }}$. Con số đó tăng theo độ dài của $x_3$. Chia cho $x_3 \cdot x_3$, tức bình phương của độ dài, thì độ dài không còn ảnh hưởng nữa, và kết quả chỉ phụ thuộc vào hướng.

## Tiếp theo

Hãy nhìn lại $M$ của bạn: hai số nằm ngoài đường chéo của nó bằng nhau. Một ma trận như vậy được gọi là **đối xứng (symmetric)**, và các vectơ riêng của nó có một điều đặc biệt. Bài nên luyện tiếp là *Two Stretches at Right Angles*.
