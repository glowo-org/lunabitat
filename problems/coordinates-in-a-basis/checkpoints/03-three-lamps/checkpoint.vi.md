---
title: Ba ngọn đèn
label_c: "{% if light == 'forward' %}Toạ độ $c$ của ngọn đèn $l = {{ target | tex }}$ trong cơ sở $l_1 = {{ lamps[0] | tex }}$, $l_2 = {{ lamps[1] | tex }}$, $l_3 = {{ lamps[2] | tex }}${% else %}Toạ độ $c$ của bức ảnh $P = {{ shot | tex }}$ trong cơ sở $P_1 = {{ photos[0] | tex }}$, $P_2 = {{ photos[1] | tex }}$, $P_3 = {{ photos[2] | tex }}$, tức là $P = c_1 P_1 + c_2 P_2 + c_3 P_3${% endif %}: $c_1$ ở ô trên, $c_2$ ở ô giữa, $c_3$ ở ô dưới"
label_out: "{% if light == 'forward' %}Bức ảnh dưới ngọn đèn $l$, với các bức ảnh $P_1 = {{ photos[0] | tex }}$, $P_2 = {{ photos[1] | tex }}$, $P_3 = {{ photos[2] | tex }}$ của các ngọn đèn $l_1$, $l_2$, $l_3$: bốn điểm ảnh của nó, đặt như trong các bức ảnh{% else %}Ngọn đèn $l$ đã cho ra bức ảnh $P$, với các ngọn đèn $l_1 = {{ lamps[0] | tex }}$, $l_2 = {{ lamps[1] | tex }}$, $l_3 = {{ lamps[2] | tex }}$ của các bức ảnh $P_1$, $P_2$, $P_3$: $x$ của nó ở ô trên, $y$ ở ô giữa, $z$ ở ô dưới{% endif %}"
---
Một vật có bề mặt nhám, không bóng (matte) nằm trên bàn: một viên sỏi, một bức tượng đất sét. Phía trên nó, một máy ảnh đứng yên. Bạn chụp một bức ảnh dưới một ngọn đèn, rồi một bức nữa dưới ngọn đèn khác. Về sau bạn lại muốn có bức ảnh dưới một ngọn đèn mà bạn chưa hề bật. *Chiếu sáng lại dựa trên ảnh (image-based relighting)* tạo ra nó từ những bức ảnh đã có. Cách này không cần biết hình dạng của vật. Nó cần một cơ sở.

## Trộn các ngọn đèn là trộn các bức ảnh

Một ngọn đèn là một vectơ $l$. Nó chỉ từ vật về phía ngọn đèn, và độ dài của nó là cường độ của đèn. Trục $x$ và trục $y$ nằm trên mặt bàn, còn $z$ hướng lên.

Mỗi điểm ảnh thấy một mảnh nhỏ của vật. Với bề mặt nhám, độ sáng của nó là một tích vô hướng $m \cdot l$, trong đó $m$ là vectơ riêng của mảnh đó. Bạn không bao giờ biết $m$, mà cũng không cần: tích vô hướng với một tổ hợp của các ngọn đèn chính là tổ hợp đó của các tích vô hướng. Điều này đúng với mọi điểm ảnh, nên đúng với cả bức ảnh:

$$
\text{bức ảnh dưới } c_1\,l_1 + c_2\,l_2 + c_3\,l_3 \quad \text{là} \quad c_1\,P_1 + c_2\,P_2 + c_3\,P_3
$$

Ở đây $P_1$, $P_2$ và $P_3$ là các bức ảnh dưới các ngọn đèn $l_1$, $l_2$ và $l_3$. Trong checkpoint này một bức ảnh có bốn điểm ảnh, hai hàng, mỗi hàng hai điểm: nó là một vectơ có bốn phần tử, được viết thành hình vuông. Khi nhân ảnh với một số hay cộng các ảnh, ta làm theo từng điểm ảnh.

![Một ví dụ với hai ngọn đèn: bức ảnh dưới ngọn đèn $2\,l_1 - l_2$. Không ngọn đèn nào có cường độ âm, nhưng một bức ảnh thì trừ đi được.](figure:example_relight)

Quy tắc này không còn đúng trong bóng tối và trên bề mặt bóng loáng. Ở đây mọi ngọn đèn đều chiếu sáng mọi điểm ảnh, và không có bề mặt nào bóng loáng.

## Một cơ sở của không gian

Ba vectơ độc lập tuyến tính của không gian là một **cơ sở của không gian**: không vectơ nào nằm trong mặt phẳng của hai vectơ kia, và tới mỗi vectơ của không gian có đúng một cách đi dọc theo chúng. Ba ngọn đèn của bạn là một cơ sở như vậy.
{% if light == 'forward' %}
## Nhiệm vụ

Ba ngọn đèn của bạn, và các bức ảnh chụp dưới chúng:

$$
l_1 = {{ lamps[0] | tex }} \qquad l_2 = {{ lamps[1] | tex }} \qquad l_3 = {{ lamps[2] | tex }}
$$

$$
P_1 = {{ photos[0] | tex }} \qquad P_2 = {{ photos[1] | tex }} \qquad P_3 = {{ photos[2] | tex }}
$$

Bây giờ là ngọn đèn thứ tư:

$$
l = {{ target | tex }}
$$

![Ba ngọn đèn của bạn phía trên mặt bàn, và ngọn đèn thứ tư $l$. Vật nằm ở gốc toạ độ. Các đường nét đứt đi từ các ngọn đèn thẳng xuống mặt bàn.](figure:your_lamps)

1. Tìm toạ độ $c$ của $l$ trong cơ sở $l_1$, $l_2$, $l_3$.
2. Tìm bức ảnh dưới ngọn đèn $l$.

## Cần nộp

- $c$: $c_1$ ở ô trên, $c_2$ ở ô giữa, $c_3$ ở ô dưới. Phân số thì cứ gõ nguyên dạng, ví dụ `7/3`.
- Bức ảnh: bốn điểm ảnh của nó, đặt như trong các bức ảnh ở trên.
{% else %}
Ba bức ảnh cũng độc lập tuyến tính, nên chúng là một cơ sở của mọi bức ảnh có thể chụp được từ vật của bạn.

## Nhiệm vụ

Ba ngọn đèn của bạn, và các bức ảnh chụp dưới chúng:

$$
l_1 = {{ lamps[0] | tex }} \qquad l_2 = {{ lamps[1] | tex }} \qquad l_3 = {{ lamps[2] | tex }}
$$

$$
P_1 = {{ photos[0] | tex }} \qquad P_2 = {{ photos[1] | tex }} \qquad P_3 = {{ photos[2] | tex }}
$$

![Ba ngọn đèn của bạn phía trên mặt bàn. Vật nằm ở gốc toạ độ. Các đường nét đứt đi từ các ngọn đèn thẳng xuống mặt bàn.](figure:your_lamps)

Có người đưa cho bạn bức ảnh thứ tư của vật, chụp bằng cùng máy ảnh đó dưới một ngọn đèn mà bạn không biết:

$$
P = {{ shot | tex }}
$$

1. Tìm toạ độ $c$ của $P$ trong cơ sở $P_1$, $P_2$, $P_3$: các số sao cho $P = c_1\,P_1 + c_2\,P_2 + c_3\,P_3$. Ba trong bốn điểm ảnh là đủ để tìm ra chúng; điểm thứ tư dùng để kiểm tra.
2. Tìm ngọn đèn $l$ đã cho ra bức ảnh $P$. Với vật của bạn, chỉ có một ngọn đèn như vậy.

## Cần nộp

- $c$: $c_1$ ở ô trên, $c_2$ ở ô giữa, $c_3$ ở ô dưới. Phân số thì cứ gõ nguyên dạng, ví dụ `7/3`.
- Ngọn đèn $l$: $x$ của nó ở ô trên, $y$ ở ô giữa, $z$ ở ô dưới.
{% endif %}
