---
title: Kiểm tra một hệ trục
label_G: "$M^\top M$ với $M = {{ frame.M | tex }}$: hai hàng, mỗi hàng hai ô, mỗi phần tử chính xác, ở dạng số thập phân như 2.05"
label_R: "Ma trận quay $R$ có cột thứ nhất là ${{ k1.r1 | tex }}$ và cột thứ hai là ${{ k1.r2 | tex }}$, trong đó dấu chấm hỏi là một số cần tìm: cả chín phần tử, từng phần tử ở đúng chỗ như khi bạn viết ra giấy, một phân số gõ như 2/{{ frame.den }}"
---
Hai cột $q_1$ và $q_2$ của một ma trận $Q$ là **trực chuẩn (orthonormal)** khi mỗi cột có độ dài 1 và hai cột vuông góc với nhau. Viết bằng tích vô hướng (dot product): $q_1 \cdot q_1 = 1$, $q_2 \cdot q_2 = 1$ và $q_1 \cdot q_2 = 0$. Chỉ cần một tích ma trận là có đủ các số này, vì mỗi phần tử của $Q^\top Q$ là tích vô hướng của một cột của $Q$ với một cột của $Q$:

$$
Q^\top Q = \begin{bmatrix} q_1 \cdot q_1 & q_1 \cdot q_2 \\ q_2 \cdot q_1 & q_2 \cdot q_2 \end{bmatrix}
$$

Vậy các cột của một ma trận là trực chuẩn khi và chỉ khi

$$
Q^\top Q = I
$$

Điều này đúng với bao nhiêu cột cũng được. Một ma trận vuông qua được phép thử này gọi là **ma trận trực giao (orthogonal matrix)**. Mọi phép quay (rotation) đều là ma trận trực giao.

## Một phép quay đã bị trôi

Một bộ theo dõi (tracker) lưu hướng của máy ảnh dưới dạng một ma trận quay. Mỗi giây, nó nhân ma trận đó nhiều lần với một phép quay nhỏ, và mỗi tích đều bị làm tròn. Sau nhiều nghìn phép nhân, ma trận không còn đúng là một phép quay nữa: nó đã bị **trôi (drift)**. Nhìn thì nó vẫn giống một phép quay, nhưng phép thử phát hiện ra độ trôi. Đây là một ma trận của mặt phẳng, trước kia từng là một phép quay. Nó trôi nhiều hơn hẳn so với thực tế, để bạn nhìn thấy được:

$$
M = {{ frame.M | tex }}
$$

![Hai cột $m_1$ và $m_2$ của ma trận $M$, và đường tròn bán kính 1.](figure:your_drift)

## Một phép quay có lỗ hổng

Phép thử còn ràng buộc các phần tử của một phép quay với nhau: biết một số phần tử thì suy ra được những phần tử còn lại. Đây là một phép quay $R$ của không gian, với năm phần tử đã biết:

$$
R = {{ k1.R_holes | tex }}
$$

Khi đã có hai cột trực chuẩn $r_1$ và $r_2$, cột thứ ba chỉ còn hai khả năng: một vectơ $v$ có độ dài 1 và vuông góc với cả hai cột, hoặc $-v$. Một trong hai cho một phép quay, cái còn lại cho một ảnh qua gương. Với phép quay, cột thứ ba là tích có hướng (cross product) của hai cột đầu, theo đúng thứ tự đó:

$$
r_3 = r_1 \times r_2
$$

## Nhiệm vụ

1. Tính $M^\top M$ cho ma trận $M$ đã bị trôi của bạn.
2. Tìm bốn phần tử còn thiếu của $R$: phần tử {{ k1.place }} của cột thứ hai, và cả cột thứ ba.

## Cần nộp

- $M^\top M$: hai hàng, mỗi hàng hai ô. Mỗi phần tử là một số thập phân chính xác, có nhiều nhất hai chữ số sau dấu chấm, như 2.05.
- $R$: đủ chín phần tử, kể cả những phần tử đã biết, từng phần tử ở đúng chỗ như khi bạn viết ra giấy. Gõ phân số như `2/{{ frame.den }}`.

Cả hai phải chính xác.

## Ghi chú

Có hai điều kiện chứa phần tử còn thiếu của $r_2$ mà không chứa ẩn nào khác: độ dài của cột này, và góc vuông giữa nó với cột thứ nhất. Một điều kiện chưa cho biết dấu, còn điều kiện kia thì có.
