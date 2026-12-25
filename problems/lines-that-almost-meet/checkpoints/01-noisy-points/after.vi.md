## Vectơ riêng của trị riêng nhỏ nhất

$$
D = {{ e_D | tex }}, \qquad D^\top D = {{ e_S | tex }}, \qquad {{ e_poly }} = 0, \qquad \lambda = {{ e_big }} \ \text{hoặc} \ {{ e_small }}
$$

Tổng bình phương các khoảng cách là bình phương độ dài của $Dn$, và đó chính là dạng toàn phương (quadratic form) mà *Turn, Stretch, Turn* đã dùng cho hệ số kéo giãn:

$$
\lVert Dn \rVert^2 = n^\top (D^\top D)\, n
$$

Ở bài đó, bạn đã tìm vectơ đơn vị mà một ma trận kéo giãn ít nhất. Ở đây, vectơ đó chính là đáp án. Nó là vectơ kỳ dị (singular vector) cuối cùng của $D$: vectơ riêng (eigenvector) đơn vị của $D^\top D$ ứng với trị riêng (eigenvalue) **nhỏ nhất**, ${{ e_small }}$.

$$
n = {{ e_n_tex }}, \qquad c = -n \cdot \bar P = {{ e_c_tex }}, \qquad (a, b, c) = {{ e_line_tex }}
$$

Tổng bình phương nhỏ nhất là chính trị riêng đó, ${{ e_small }}$: bình phương của trị kỳ dị (singular value) nhỏ nhất của $D$.

![Trái: đường thẳng của bạn (xanh lá) và bốn khoảng cách (tím), mỗi khoảng cách vuông góc với nó. Phải: đường thẳng ${{ e_reg }}$ mà *The Line Nobody Is On* sẽ khớp với cùng các điểm đó (xám), và các phần dư của nó dọc theo cột.](figure:two_leftovers)

Đường xám làm cho những phần dư (leftover) khác nhỏ đi, nên nó là một đường thẳng khác. Đo vuông góc với nó, tổng bình phương khoảng cách từ các điểm của bạn là khoảng ${{ e_reg_square }}$, lớn hơn ${{ e_small }}$ của bạn.

## Vì sao là trọng tâm

Giữ nguyên $n$ và dời đường thẳng sang bên: chỉ có $c$ thay đổi. Bốn số $n \cdot P_i + c$ có tổng bình phương nhỏ nhất khi trung bình của chúng bằng 0, vì trung bình là phép khớp bình phương tối thiểu (least squares) của một con số. Khi đó $c = -n \cdot \bar P$, và đường thẳng ấy đi qua trọng tâm (centroid) $\bar P$.

## Lỗi hay gặp

$D^\top D$ còn một vectơ riêng đơn vị thứ hai, ${{ e_t_tex }}$, ứng với ${{ e_big }}$. Đó là hướng chạy **dọc theo** đường thẳng của bạn: các điểm trải ra nhiều nhất theo hướng này. Nếu gõ nó vào chỗ của $(a, b)$, bạn được đường thẳng qua $\bar P$ vuông góc với đường của bạn. Trong mọi đường thẳng qua $\bar P$, đường đó có tổng lớn nhất, ${{ e_big }}$. Đường thẳng tốt nhất lấy pháp tuyến theo hướng mà các điểm trải ra **ít nhất**.

Phép khớp này gọi là **bình phương tối thiểu toàn phần (total least squares)**. *Robust Line Fitting* dùng nó cho những điểm mà nó tin.

## Tiếp theo

Ở đây ẩn $n$ có hai thành phần. Một điểm trên bốn đường thẳng thì có ba.
