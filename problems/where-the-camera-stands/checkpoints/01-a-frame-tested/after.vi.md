## Ma trận chuyển vị dẫn ngược lại

Hãy đọc $Q^\top Q = I$ như hai ánh xạ nối tiếp nhau: trước là $Q$, sau là $Q^\top$, và mọi vectơ trở về đúng chỗ ban đầu. Vậy ma trận chuyển vị (transpose) $Q^\top$ hoàn tác $Q$. Với một ma trận vuông, điều đó có nghĩa là

$$
Q^{-1} = Q^\top
$$

Thông thường, muốn có ma trận nghịch đảo (inverse) thì phải tính định thức rồi chia, hoặc làm cả một phép khử. Với ma trận trực giao (orthogonal matrix) thì không tốn gì: bạn chỉ việc viết các cột thành hàng. Chẳng hạn với phép quay của bạn:

$$
R = {{ k1.R | tex }} \qquad R^{-1} = R^\top = {{ k1.Rt | tex }}
$$

Ma trận trực giao còn giữ nguyên mọi độ dài. Hãy chuyển $Q$ sang vế bên kia của tích vô hướng, như trong *Points as Rows*:

$$
(Qx) \cdot (Qx) = x \cdot (Q^\top Q\,x) = x \cdot x
$$

## Chỉ khi qua được phép thử

Ma trận $M$ của bạn không qua được:

$$
M^\top M = {{ k1.G | tex }}
$$

Vì thế $M^\top$ không hoàn tác được $M$ một cách chính xác. Các phần tử ở đây còn cho biết $M$ đã trôi bao nhiêu. Trên đường chéo là bình phương độ dài của hai cột, đáng lẽ phải bằng 1. Ngoài đường chéo là $m_1 \cdot m_2$, đáng lẽ phải bằng 0: góc giữa hai cột vào khoảng ${{ k1.angle }}^\circ$, không phải $90^\circ$.

![Hai cột của bạn, với độ dài của mỗi cột và góc giữa chúng.](figure:drift_read)

*Six Numbers, One Rotation* sửa lại một ma trận như thế này.

## Bốn phần tử còn thiếu

Góc vuông cho biết phần tử còn thiếu của $r_2$. Viết nó thành $\tfrac{n}{ {{ frame.den }} }$, rồi chỉ nhìn vào các tử số:

$$
{{ k1.hole_eq }} \qquad \text{nên} \qquad n = {{ k1.hole_n }}
$$

Độ dài của $r_2$ chỉ cho biết độ lớn của $n$, không cho biết dấu. Cột thứ ba là tích có hướng (cross product):

$$
r_3 = r_1 \times r_2 = \tfrac{1}{ {{ k1.den2 }} } {{ k1.raw | tex }} = {{ k1.r3 | tex }}
$$

![Ba cột của bạn: mỗi cột có độ dài 1 và vuông góc với hai cột kia. Mũi tên nét đứt là khả năng còn lại, $-r_3$.](figure:your_frame)

Với $-r_3$, ma trận vẫn qua được phép thử, nhưng đó là một ảnh qua gương. Vậy phép thử chỉ nói "phép quay hoặc ảnh qua gương", còn thứ tự của tích có hướng mới phân biệt được hai trường hợp.

## Tiếp theo

Trong thị giác máy tính, một phép quay thường là một nửa của một **tư thế (pose)**, thứ cho biết máy ảnh đứng trong thế giới như thế nào. Checkpoint tiếp theo cho một tư thế và hỏi máy ảnh ở đâu.
