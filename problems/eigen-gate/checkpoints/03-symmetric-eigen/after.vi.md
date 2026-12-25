## Một góc vuông, và hai lớp

$$
\lambda_1 = {{ sh.t1 }}: \quad q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ sh.t2 }}: \quad q_2 = {{ sh.q2 }}
$$

$M$ đối xứng (symmetric), nên hai hướng của nó vuông góc với nhau: $q_1 \cdot q_2 = 0$. Hướng thứ hai không tốn công tính. Chỉ cần quay hướng thứ nhất một góc vuông, $(x, y) \to (-y, x)$, là bạn có nó.

![Các gradient của ba điểm ảnh của bạn (xám), vẽ từ cùng một điểm, và hai hướng mà $M$ chỉ kéo giãn: $q_1$ (xanh dương) và $q_2$ (cam).](figure:two_directions)

Lớp (layer) của $q_1$ dùng vectơ đơn vị hai lần, một lần làm cột và một lần làm hàng. Vì vậy ta chia cho độ dài $\sqrt{ {{ sh.size }} }$ hai lần, và không còn căn bậc hai nào:

$$
L_1 = \lambda_1\, q_1 q_1^\top = \frac{ {{ sh.t1 }} }{ {{ sh.size }} } {{ sh.outer | tex }} = {{ sh.L1 | tex }}
$$

Những gì còn lại của $M$ là lớp của hướng kia:

$$
M - L_1 = {{ sh.L2 | tex }} = \lambda_2\, q_2 q_2^\top
$$

Một ma trận đối xứng là hai phép kéo giãn vuông góc với nhau, và không còn gì khác.

Với bộ theo dõi (tracker), độ sáng của mảnh ảnh (patch) thay đổi nhiều nhất dọc theo $q_1$ và ít nhất dọc theo $q_2$. Nó chỉ bám theo được một mảnh ảnh khi độ sáng thay đổi theo cả hai hướng, nên nó hỏi: ngay cả trị riêng (eigenvalue) nhỏ hơn, ở đây là ${{ sh.t2 }}$, có đủ lớn không?

Lỗi hay gặp ở đây là dựng lớp từ vectơ riêng (eigenvector) lấy thẳng từ không gian null (null space), $v = ({{ sh.u1 | join(', ') }})$. Độ dài của nó là $\sqrt{ {{ sh.size }} }$ chứ không phải 1, nên mọi phần tử đều lớn gấp ${{ sh.size }}$ lần:

$$
\lambda_1\, v v^\top = {{ sh.slip | tex }}
$$

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Two Stretches at Right Angles*.

## Tiếp theo

Nhiều khung hình sau đó, mảnh ảnh trông đã khác, nên tensor cấu trúc (structure tensor) của nó là một ma trận mới, $N$. Bộ theo dõi lại đi tìm mảnh ảnh, bằng cách thử các phép dịch (shift).
