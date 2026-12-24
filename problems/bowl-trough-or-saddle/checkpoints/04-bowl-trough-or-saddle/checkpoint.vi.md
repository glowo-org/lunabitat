---
title: Cái bát, cái máng hay yên ngựa
label_lams_a: "Hai trị riêng của $H_A = {{ HA | tex }}$, theo thứ tự nào cũng được"
label_lams_b: "Hai trị riêng của $H_B = {{ HB | tex }}$, theo thứ tự nào cũng được"
label_edge: "$\dfrac{(\operatorname{tr} H)^2}{\det H}$ với $H$ là Hessian của điểm đặc trưng là đốm"
---
Một **đốm (blob)** là một vệt tối hơn hoặc sáng hơn những gì xung quanh nó. Bộ phát hiện đốm (blob detector) biến bức ảnh thành một **đáp ứng (response)** $D$: mỗi điểm ảnh một con số, thấp nhất ở giữa một đốm tối và cao nhất ở giữa một đốm sáng. (Đáp ứng của SIFT, một bộ phát hiện điểm đặc trưng nổi tiếng, có dấu ngược lại. Phép thử dưới đây thì vẫn như vậy.)

Ở phép thử đầu tiên, làm cho nhanh, nó đánh dấu mọi điểm ảnh có $D$ thấp hơn, hoặc cao hơn, cả bốn điểm ảnh kề bên: trái, phải, trên và dưới. Những điểm ảnh này là các **điểm đặc trưng (keypoint)**.

Tại một điểm đặc trưng, đáp ứng gần như nằm ngang, nên ở quanh đó, tại vị trí lệch đi $d = (x, y)$, nó là

$$
D(d) \approx D(0) + \tfrac{1}{2}\, d^\top H\, d
$$

$H$ là một ma trận đối xứng (symmetric matrix), gọi là **Hessian** của $D$ tại điểm đặc trưng. Nó chứa các đạo hàm bậc hai của $D$: độ dốc thay đổi thế nào khi đi dọc theo $x$, dọc theo $y$, và từ trục này sang trục kia. Bộ phát hiện tính chúng từ chênh lệch của $D$ giữa các điểm ảnh cạnh nhau. Vậy quanh một điểm đặc trưng, đáp ứng lại là một dạng toàn phương (quadratic form). Nhưng dạng này không phải là một tổng bình phương, nên nó có thể âm.

Phép thử nhanh để lọt cả những điểm đặc trưng không phải là đốm. Tại một đốm, mặt cong $d^\top H\, d$ là một cái bát, để ngửa hoặc úp: từ điểm đặc trưng, nó đi về cùng một phía, lên hoặc xuống, theo mọi hướng.

## Các điểm đặc trưng của bạn

$$
H_A = {{ HA | tex }} \qquad H_B = {{ HB | tex }}
$$

![Đáp ứng quanh mỗi điểm đặc trưng, từ tối (thấp) đến sáng (cao), với $x$ sang phải và $y$ xuống dưới. Ô có viền đậm là điểm đặc trưng.](figure:two_patches)

Một trong hai điểm đặc trưng của bạn là đốm, điểm còn lại thì không.

## Nhiệm vụ

1. Tìm các trị riêng (eigenvalue) của $H_A$.
2. Tìm các trị riêng của $H_B$.
3. Với điểm đặc trưng là đốm, tính con số mà SIFT thử tiếp theo, từ vết (trace) của Hessian của nó (tổng các phần tử trên đường chéo) và định thức (determinant):

$$
\frac{(\operatorname{tr} H)^2}{\det H}
$$

## Cần nộp

- Hai trị riêng của mỗi Hessian, theo thứ tự nào cũng được, kèm dấu.
- $(\operatorname{tr} H)^2 / \det H$ của đốm: một số. Không cần rút gọn: bạn có thể gõ `13^2/7`.
