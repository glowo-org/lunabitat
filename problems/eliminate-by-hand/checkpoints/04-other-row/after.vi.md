## Chỉ cần khử một lần

![$L$ nhân $U$ cho lại $M$. Mỗi hệ số nhân nằm trong $L$ (cam), ở đúng chỗ mà $U$ có số 0 do nó tạo ra.](figure:lu_product)

Phép khử viết $M$ thành tích của hai ma trận tam giác, và $L$ ghi lại phép khử đó: mỗi hệ số nhân (multiplier) nằm ở đúng chỗ của số 0 mà nó tạo ra. Hàng 3 đã qua hai bước, nên nó có hai hệ số nhân:

$$
\text{hàng 3 của } M = \ell_{31} \cdot \text{hàng 1 của } U + \ell_{32} \cdot \text{hàng 2 của } U + \text{hàng 3 của } U
$$

Lỗi hay gặp là ghi $-\ell_{ij}$ vào $L$, vì bước khử là một phép trừ. Nhưng $LU$ cộng trả lại những gì đã trừ đi. Nếu ghi $-\ell_{21}$ vào $L$, hàng 2 của tích sẽ là ${{ show.L_negative_row2 }}$ chứ không phải ${{ show.row2 }}$.

## Giữ lại $L$ và $U$ để làm gì

Thế xuôi (forward substitution) cho ${z_1 = {{ ys[0] }}}$, rồi

$$
z_2 = {{ show.zy_work[0] }} = {{ show.zy[1] }} \qquad z_3 = {{ show.zy_work[1] }} = {{ show.zy[2] }}
$$

Đây chính là ba bước đã biến $x'$ thành $z$ của nó, giờ làm trên $y'$. Vậy từ phép khử bạn chỉ cần giữ $L$ và $U$: mỗi vế phải mới chỉ tốn hai lần giải hệ tam giác, và không bao giờ phải khử $M$ lần nữa. Với 1000 ẩn, phép khử cần khoảng 300 triệu phép nhân, còn hai lần giải đó chỉ khoảng một triệu.

## Ánh xạ

$$
\begin{bmatrix} x' \\ y' \end{bmatrix} = {{ show.A | tex }} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}
$$

![Ánh xạ của bạn, mỗi bên vẽ theo một tỉ lệ riêng. Nó đưa ba điểm của bạn tới các điểm rơi, và cả tờ giấy kẻ ô cũng đi theo.](figure:your_warp)

Trong numpy, `np.linalg.solve(M, dst).T` chính là ma trận này, khi các hàng của `dst` là ba điểm rơi. `solve` phân tích $M$ một lần, rồi giải hai hệ tam giác cho mỗi cột của `dst`: cột $x'$ trước, cột $y'$ sau.
