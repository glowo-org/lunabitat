---
title: Kiểm tra một hệ trục
label_G: "$M^\top M$ với $M = {{ frame.M | tex }}$: hai hàng, mỗi hàng hai ô, mỗi phần tử chính xác, ở dạng số thập phân như 2.05"
label_R: "Ma trận quay $R$ có cột thứ nhất là ${{ k1.r1 | tex }}$ và cột thứ hai là ${{ k1.r2 | tex }}$, trong đó dấu chấm hỏi là một số cần tìm: cả chín phần tử, từng phần tử ở đúng chỗ như khi bạn viết ra giấy, một phân số gõ như 2/{{ frame.den }}"
---
## Độ dài 1, và một góc vuông

Hãy nhìn hai mũi tên trong hình. Chúng là các cột của ma trận này:

$$
Q = \begin{bmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{bmatrix}
$$

![Các cột $q_1$ và $q_2$ của $Q$, và đường tròn bán kính 1. Cả hai mũi tên đều kết thúc trên đường tròn, và chúng vuông góc với nhau.](figure:unit_and_square)

Mỗi mũi tên có độ dài 1, và hai mũi tên vuông góc với nhau. Một cặp như vậy gọi là **trực chuẩn (orthonormal)**. Tích vô hướng (dot product) nói đúng điều đó mà không cần hình:

$$
q_1 \cdot q_1 = 1 \qquad q_2 \cdot q_2 = 1 \qquad q_1 \cdot q_2 = 0
$$

Hai đẳng thức đầu là bình phương độ dài. Đẳng thức thứ ba bằng không vì góc vuông.

## Một tích chứa cả phép thử

Trong *Points as Rows* bạn đã tính $D^\top D$ cho một bảng $D$, và mỗi phần tử là tích vô hướng của một cột của $D$ với một cột của $D$. Hãy làm như vậy với $Q$:

$$
Q^\top Q = \begin{bmatrix} q_1 \cdot q_1 & q_1 \cdot q_2 \\ q_2 \cdot q_1 & q_2 \cdot q_2 \end{bmatrix} = \begin{bmatrix} 0.64 + 0.36 & -0.48 + 0.48 \\ -0.48 + 0.48 & 0.36 + 0.64 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$

Vậy các cột của một ma trận là trực chuẩn đúng khi

$$
Q^\top Q = I
$$

Các số 1 trên đường chéo nói rằng mỗi cột có độ dài 1. Các số 0 nói rằng hai cột bất kỳ vuông góc với nhau. Một ma trận vuông qua được phép thử này gọi là **ma trận trực giao (orthogonal matrix)**. Mọi phép quay (rotation) đều là một ma trận như vậy.

## Một phép quay đã bị trôi

Một bộ theo dõi (tracker) lưu hướng của một máy ảnh dưới dạng một ma trận quay. Mỗi giây nó nhân ma trận đó với một phép quay nhỏ nhiều lần, và mỗi tích đều được làm tròn. Sau nhiều nghìn phép nhân, ma trận không còn đúng là một phép quay nữa: nó đã bị **trôi (drift)**. Không có gì báo cho bạn biết. Ma trận trông vẫn như một phép quay, và nó vẫn xoay các điểm, nhưng nó cũng kéo giãn chúng một chút.

Phép thử tìm ra độ trôi. Đây là một ma trận $M$ của mặt phẳng, từng là một phép quay. Độ trôi thật thì rất nhỏ, còn độ trôi ở đây lớn, để bạn nhìn thấy được và tính được bằng tay:

$$
M = {{ frame.M | tex }}
$$

![Các cột $m_1$ và $m_2$ của $M$ của bạn, và đường tròn bán kính 1.](figure:your_drift)

<!-- page -->

## Chín phần tử, ít tự do

Một phép quay của không gian có ba cột và chín phần tử. Phép thử ràng buộc chúng với nhau. Mỗi cột có độ dài 1: đó là ba điều kiện. Hai cột bất kỳ vuông góc với nhau: thêm ba điều kiện nữa. Vì thế chín phần tử còn rất ít tự do. Khi bạn biết một vài phần tử, các phần tử còn lại theo sau.

Hãy thử trong mặt phẳng trước. Một ma trận có các cột trực chuẩn có cột thứ nhất là $(\tfrac{5}{13}, \tfrac{12}{13})$, còn ở cột thứ hai bạn chỉ biết phần tử dưới: $(\,?\,, \tfrac{5}{13})$. Góc vuông cho một phương trình cho số còn thiếu:

$$
\tfrac{5}{13} \cdot \,?\, + \tfrac{12}{13} \cdot \tfrac{5}{13} = 0 \qquad \text{so} \qquad ? = -\tfrac{12}{13}
$$

Trong không gian còn thêm một điều. Hai cột trực chuẩn để lại hai ứng viên cho cột thứ ba: một vectơ $v$ vuông góc với cả hai và có độ dài 1, và $-v$. Một phép quay lấy một trong hai, còn một ảnh qua gương lấy cái kia. Với một phép quay, cột thứ ba là tích có hướng (cross product) của hai cột đầu, theo đúng thứ tự đó:

$$
r_3 = r_1 \times r_2
$$

Khi đó $r_1$, $r_2$, $r_3$ nằm giống như các trục $x$, $y$ và $z$: một hệ trục thuận (right-handed).

## Một phép quay có lỗ hổng

Đây là một ma trận quay $R$ của không gian. Năm phần tử của nó đã biết:

![$R$ của bạn. Cột thứ nhất đầy đủ. Cột thứ hai thiếu một phần tử, và cột thứ ba thiếu hẳn.](figure:holes)

$$
r_1 = {{ k1.r1 | tex }} \qquad r_2 = {{ k1.r2 | tex }}
$$

## Nhiệm vụ

1. Tính $M^\top M$ cho ma trận đã trôi $M$ của bạn.
2. Tìm bốn phần tử còn thiếu của $R$: phần tử {{ k1.place }} của cột thứ hai, và cột thứ ba.

## Cần nộp

- $M^\top M$: hai hàng, mỗi hàng hai ô. Mỗi phần tử là một số thập phân chính xác, có nhiều nhất hai chữ số sau dấu chấm, như 2.05.
- $R$, cả chín phần tử, kể cả những phần tử đã biết: ba hàng, mỗi hàng ba ô, từng phần tử ở đúng chỗ như khi bạn viết ra giấy. Gõ một phân số như `2/{{ frame.den }}`.

Cả hai phải chính xác.

## Ghi chú

Hai trong sáu điều kiện chỉ chứa phần tử còn thiếu của $r_2$ mà không chứa ẩn nào khác. Một điều kiện để ngỏ dấu của nó, còn điều kiện kia thì không.
