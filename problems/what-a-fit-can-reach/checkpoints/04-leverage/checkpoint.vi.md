---
title: Đòn bẩy
label_lev: "Đòn bẩy của từng điểm trong bốn điểm của bạn, tức đường chéo của $P$, với các hoành độ $x = ({{ line.xs | join(', ') }})$: điểm 1 ở ô trên cùng, điểm 4 ở ô dưới cùng"
label_move: "Mỗi hàng khớp trong bốn hàng khớp dịch đi bao nhiêu khi hàng của điểm {{ k4.far_no }} dịch đi ${{ k4.slip }}$: điểm 1 ở ô trên cùng, dương nếu đi xuống trong ảnh, âm nếu đi lên"
---
## Trở lại các điểm cạnh

Trong bài *The Line Nobody Is On*, một bộ dò cạnh (edge detector) đã đánh dấu vài điểm ảnh của một vạch kẻ làn đường thẳng, và bạn đã khớp đường thẳng $y = m\,x + q$ với chúng. Mỗi điểm cho một hàng $(x_i, 1)$ của $A$, và $b$ chứa các hàng $y_i$ của ảnh nơi tìm thấy mép.

Đây là bốn điểm như vậy. Đánh số chúng từ trái sang phải.

![Bốn điểm cạnh của bạn, được đánh số từ trái sang phải. Điểm {{ k4.far_no }} nằm xa ba điểm còn lại.](figure:far_given)

Tại hoành độ (x-position) của mỗi điểm, đường thẳng khớp đi qua một hàng nào đó. Bốn **hàng khớp** (fitted rows) này là $p = P\,b$, với cùng ma trận $P = A\,(A^\top A)^{-1} A^\top$ như trước. Giờ $P$ có bốn hàng và bốn cột, mỗi hàng và mỗi cột ứng với một điểm.

Hãy nhìn xem $P$ được tạo từ gì: các hoành độ $x_i$ của các điểm của bạn, và không gì khác. Các hàng $y_i$, tức các phép đo, không có trong nó.

Giờ hãy đọc $p = P\,b$ từng thành phần một:

$$
p_i = P_{i1}\,b_1 + P_{i2}\,b_2 + P_{i3}\,b_3 + P_{i4}\,b_4
$$

Vậy $P_{ij}$ cho biết hàng khớp tại điểm $i$ dịch đi bao nhiêu khi hàng đo được của điểm $j$ dịch đi một điểm ảnh. Số trên đường chéo, $P_{ii}$, cho biết đường thẳng đi theo chính điểm $i$ đến đâu. Nó được gọi là **đòn bẩy** (leverage) của điểm $i$.

<!-- page -->

## Ma trận, không cần nghịch đảo

$A\,(A^\top A)^{-1} A^\top$ là một việc dài với bốn điểm. Checkpoint trước đã chỉ ra một cách tốt hơn: mô tả cùng mặt phẳng đó bằng các cột trực giao.

Các cột của $A$ là $x$ và cột toàn số 1, $\mathbf{1}$. Chúng không trực giao. Lấy đi khỏi $x$ phần của nó dọc theo $\mathbf{1}$. Theo ví dụ của checkpoint 1, phần đó là trung bình $\bar{x}$ ở mọi thành phần. Thứ còn lại là cột **đã trung tâm hoá** (centred):

$$
c_i = x_i - \bar{x}
$$

Các thành phần của nó cộng lại bằng 0, nên $c$ trực giao với $\mathbf{1}$. Và $\mathbf{1}$ và $c$ trải ra cùng mặt phẳng với $\mathbf{1}$ và $x$. Đây là một bước của Gram–Schmidt, và nó chính là phép trung tâm hoá của bài *The Line Nobody Is On*.

Với các cột trực giao, bạn có thể chiếu lên từng cột một rồi cộng lại. Không cột nào có độ dài 1, nên mỗi phép chiếu giữ phép chia của riêng nó:

$$
P = \frac{\mathbf{1}\,\mathbf{1}^\top}{n} + \frac{c\,c^\top}{c^\top c} \qquad P_{ij} = \frac{1}{n} + \frac{c_i\,c_j}{S}
$$

Ở đây $n$ là số điểm và $S = c^\top c$ là tổng các bình phương $c_i^2$.

## Một ví dụ với ba điểm

Lấy ba điểm tại các hoành độ $x = (1, 2, 6)$. Trung bình của chúng là $\bar{x} = 3$, nên $c = (-2, -1, 3)$, và $S = 4 + 1 + 9 = 14$ là tổng các bình phương của nó.

$$
P = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix} + \frac{1}{14}\begin{bmatrix} 4 & 2 & -6 \\ 2 & 1 & -3 \\ -6 & -3 & 9 \end{bmatrix} = \frac{1}{42}\begin{bmatrix} 26 & 20 & -4 \\ 20 & 17 & 5 \\ -4 & 5 & 41 \end{bmatrix}
$$

Các đòn bẩy là đường chéo: $\tfrac{26}{42}$, $\tfrac{17}{42}$ và $\tfrac{41}{42}$. Điểm thứ ba nằm xa hai điểm kia, và đòn bẩy của nó gần bằng 1.

Giờ cho hàng của điểm thứ ba dịch xuống 2 điểm ảnh. Các hàng khớp dịch đi 2 lần cột của $P$ ứng với điểm thứ ba:

$$
2 \cdot \frac{1}{42}\begin{bmatrix} -4 \\ 5 \\ 41 \end{bmatrix} = \begin{bmatrix} -\tfrac{4}{21} \\[0.35em] \tfrac{5}{21} \\[0.35em] \tfrac{41}{21} \end{bmatrix}
$$

![Ví dụ. Điểm thứ ba dịch xuống 2 điểm ảnh, từ vòng tròn rỗng đến chấm đặc. Đường thẳng khớp xoay từ đường xám sang đường xanh lá. Các con số cho biết nó dịch đi bao nhiêu tại mỗi hoành độ trong ba hoành độ.](figure:lever_example)

Tại điểm thứ ba, đường thẳng đi theo gần như trọn vẹn: $\tfrac{41}{21}$ trong 2 điểm ảnh. Tại điểm thứ nhất nó dịch **lên**, một lượng $\tfrac{4}{21}$. Đường thẳng xoay như một cái bập bênh.

## Nhiệm vụ

Bốn điểm cạnh của bạn là {{ k4.points }}. Điểm {{ k4.far_no }}, tại $({{ k4.xf }}, {{ k4.yf }})$, là điểm ở xa.

1. Tìm đòn bẩy của từng điểm trong bốn điểm: đường chéo của $P$.
2. Giả sử bộ dò đã tìm thấy điểm {{ k4.far_no }} ở hàng ${{ k4.yf_new }}$ thay vì ${{ k4.yf }}$, tức là {{ k4.slip_words }}. Mỗi hàng khớp trong bốn hàng khớp dịch đi bao nhiêu?

## Cần nộp

- Bốn đòn bẩy, điểm 1 ở ô trên cùng. Mỗi đòn bẩy là một phân số như `17/42`. Bạn cũng có thể gõ tổng mà bạn đã tính, chẳng hạn `1/3 + 1/14`.
- Bốn độ dịch, theo cùng thứ tự và có dấu: dương khi hàng khớp dịch xuống trong ảnh, nơi $y$ tăng, và âm khi nó dịch lên.

Checkpoint được chấp nhận khi cả hai đều đúng. Một cách kiểm tra trước khi gửi: bốn đòn bẩy cộng lại đúng bằng 2.
