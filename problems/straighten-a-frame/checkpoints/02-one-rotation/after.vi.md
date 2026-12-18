## Phép quay của bạn

![Trái: $a_2$ của bạn được tách ở bước 2, trong không gian. Thanh tím trên đường thẳng của $a_1$ là phần của nó dọc theo $q_1$, và mũi tên xanh lục $u_2$ là phần còn lại. Phải: ba cột của phép quay của bạn, phóng to nhiều lần, nhìn từ cùng một phía.](figure:frame_made)

**Bước 1.** $\lVert a_1 \rVert = \sqrt{ {{ k2.sq1 }} } = \sqrt{ {{ k2.n1 }} } = {{ k2.t11 }}$, nên

$$
q_1 = {{ k2.q1 | tex }}
$$

**Bước 2.** $q_1 \cdot a_2 = {{ k2.dots }} = {{ k2.t12 }}$, nên

$$
u_2 = a_2 {{ k2.less }} = {{ k2.u2 | tex }}
$$

**Bước 3.** $\lVert u_2 \rVert = \sqrt{ {{ k2.sq2 }} } = \sqrt{ {{ k2.n2 }} } = {{ k2.t22 }}$, nên

$$
q_2 = {{ k2.q2 | tex }}
$$

**Tích có hướng (cross product).** Phần tử trên cùng của nó là ${{ k2.cross_first }} = {{ k2.q3[0] }}$, và cả vectơ là

$$
q_1 \times q_2 = {{ k2.q3 | tex }}
$$

Vậy sáu con số đã cho phép quay

$$
R = {{ k2.R | tex }}
$$

## Sáu con số đã thành ra sao

Hãy so sánh hai hình. $a_1$ giữ hướng của nó và mất độ dài. $a_2$ bị bẻ hướng, nhưng nó không bao giờ rời mặt phẳng của hai mũi tên: $u_2$ là $a_2$ trừ đi một bội của $q_1$. Vậy $q_1$ và $q_2$ nằm trong mặt phẳng của $a_1$ và $a_2$, và cột thứ ba là pháp tuyến (normal) của mặt phẳng đó.

Độ dài không quan trọng. Thay $a_1$ bằng $2\,a_1$: bước 1 cho cùng một $q_1$, và phép quay vẫn như cũ. Một phép quay của không gian được xác định bởi ba con số, còn mạng cho ra sáu. Công thức đã bỏ ba số kia trên đường đi.

Chính điều này làm sáu con số dễ học. Cặp mũi tên nào cũng cho một phép quay, miễn là hai mũi tên không nằm trên cùng một đường thẳng. Và khi sáu con số thay đổi một chút, phép quay cũng thay đổi một chút. Ba góc, hay bốn số của một quaternion, không hứa được điều đó: ở đâu đó chúng buộc phải nhảy vọt trong khi phép quay chuyển động trơn tru, và một mạng học những bước nhảy rất kém. Cách viết một phép quay như vậy được gọi là **biểu diễn 6D (6D representation)** (Zhou và các cộng sự, *On the Continuity of Rotation Representations in Neural Networks*, 2019).

## Cùng cách sửa cho một tấm đánh dấu

*Homography from Point Matches* đã tìm ra phép biến đổi xạ ảnh (homography) $H$ của một tấm đánh dấu phẳng (marker). Bỏ ma trận máy ảnh đi: hai cột đầu của $K^{-1}H$ là hai cột đầu của phép quay của tấm đánh dấu, nhân với một hệ số chung. Đó là lý thuyết. Các điểm ảnh có nhiễu, nên trong thực tế hai cột này có độ dài khác nhau và không vuông góc với nhau.

Cách sửa đơn giản nhất chính là việc bạn vừa làm: Gram–Schmidt trên hai cột, và một tích có hướng cho cột thứ ba.

## Tiếp theo

Công thức đã gặp ba con số trên đường đi và bỏ chúng đi:

$$
\lVert a_1 \rVert = {{ k2.t11 }} \qquad q_1 \cdot a_2 = {{ k2.t12 }} \qquad \lVert u_2 \rVert = {{ k2.t22 }}
$$

Chúng đáng được giữ lại. Checkpoint sau cho thấy vì sao.
