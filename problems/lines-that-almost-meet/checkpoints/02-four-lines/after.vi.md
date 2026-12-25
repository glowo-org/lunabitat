## Vectơ kỳ dị cuối cùng, đọc thành một điểm ảnh

Vectơ đơn vị có $\lVert Ap \rVert$ nhỏ nhất là vectơ riêng (eigenvector) đơn vị của $G$ ứng với trị riêng (eigenvalue) nhỏ nhất, như ở checkpoint 1. Vậy $p$ là nghiệm của $(G - {{ a_lam }}I)\,p = 0$:

$$
G = {{ a_G | tex }}, \qquad G - {{ a_lam }}I = {{ a_shift | tex }}
$$

Phép khử (elimination) tìm ra không gian null của ma trận đó, như trong *None, One or a Line of Them*. [Tích có hướng (cross product)](concept:cross-product) của hai hàng của nó cũng vậy. Cả hai cách đều cho các bội của $({{ a_w | join(', ') }})$, một vectơ có độ dài ${{ a_size }}$:

$$
p = {{ a_unit_tex }}, \qquad \text{điểm ảnh } (x, y) = {{ a_vp_tex }}
$$

![Chỗ các đường thẳng của bạn gần như gặp nhau, vẽ lớn hơn. Các điểm rỗng là những chỗ hai đường thẳng của bạn cắt nhau. Điểm xanh lá là điểm ảnh ${{ a_vp_tex }}$ của bạn, nằm gần cả bốn đường thẳng.](figure:best_point)

Ở checkpoint 1, $a^2 + b^2 = 1$ khiến mỗi thành phần của $Dn$ là một khoảng cách. Ở đây các hàng được để nguyên như bộ dò báo về, nên đường thẳng nào có các số lớn hơn thì có sức nặng lớn hơn. Hãy viết $l_1$ với các số lớn gấp mười: nó vẫn là đường thẳng đó, nhưng điểm ảnh dời lại gần nó hơn. Vì vậy, một chương trình cẩn thận sẽ co giãn (scale) các số của mọi đường thẳng trước, sao cho $a^2 + b^2 = 1$.

## Bốn độ lệch nói gì

$$
Ap = {{ a_misses_tex }}
$$

Bình phương của bốn độ lệch cộng lại bằng ${{ a_lam }}$, nên $\lVert Ap \rVert = {{ a_least }}$, trị kỳ dị (singular value) nhỏ nhất của $A$. Nó cho biết bốn phương trình mâu thuẫn với nhau đến mức nào. Nếu các đường thẳng của bạn gặp nhau ở một điểm ảnh, nó sẽ bằng 0, và các bội của $p$ sẽ là cả không gian null, như trong *None, One or a Line of Them*.

## Lỗi hay gặp

Độ dài được cố định trước, còn điểm ảnh được đọc ra sau cùng. Hai thành phần đầu của vectơ đơn vị là khoảng ${{ a_first_two }}$. Đó không phải là điểm ảnh của bạn, vốn ở khoảng ${{ a_vp_decimal }}$: hãy chia cho thành phần cuối. Còn các độ lệch là của vectơ đơn vị. Với $(x, y, 1)$, cùng hướng nhưng khác độ dài, mỗi độ lệch lớn gấp khoảng ${{ a_longer }}$ lần.

## numpy làm việc này ở đâu

*Homography from Point Matches* và *Fundamental Matrix from Point Matches* dùng đúng bước này. Ở đó, mỗi cặp điểm khớp thêm vài hàng vào $A$, và ẩn là cả một ma trận, viết thành một vectơ dài $h$. Thứ cuối cùng mà `np.linalg.svd(A)` trả về là $V^\top$, và hàng cuối của $V^\top$ là vectơ đơn vị có $\lVert Ah \rVert$ nhỏ nhất.

## Tiếp theo

Một điểm ảnh kết thúc bằng 1. Vậy sao phải tìm một vectơ đơn vị trước, rồi mới chia? Bước tiếp theo đặt số 1 vào ngay từ đầu.
