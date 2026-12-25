## Đáp án ngắn nhất trên cả một đường thẳng đáp án

Thay $X = P^\top c$ vào $PX = p$. Khi đó $P P^\top c = p$, nên $c = (P P^\top)^{-1} p$, và điểm $P^\top c$ là một ma trận nhân với $p$:

$$
P^+ = P^\top (P P^\top)^{-1} = {{ k2.Pp | tex }} \qquad P^+ p = {{ k2.X | tex }}
$$

Điểm của bạn được vẽ đúng tại $p$: lần này không còn phần dư nào, vì $P P^+ = (P P^\top)(P P^\top)^{-1} = I$.

Nhưng nó không phải là điểm duy nhất như vậy. Máy ảnh của bạn nhìn dọc theo $d = ({{ k2.d | join(', ') }})$: $Pd = 0$, nên một bước dọc theo $d$ không làm gì trong ảnh thay đổi. Mọi điểm $P^+ p + t\,d$ cũng được vẽ tại $p$. Đó là tất cả các điểm như vậy, một nghiệm cộng với không gian null (null space), như trong *None, One or a Line of Them*.

![Đường thẳng gồm mọi điểm mà máy ảnh của bạn vẽ tại $p$ (xanh dương). Lưới xám là mặt sàn $z = 0$. $P^+ p$ (xanh lá) là điểm của đường thẳng gần gốc toạ độ nhất: mũi tên xanh lá gặp đường thẳng theo một góc vuông. Vòng tròn đỏ là chỗ đường thẳng đi xuyên qua mặt sàn.](figure:nearest_on_the_line)

**Vì sao $P^+ p$ ngắn nhất.** Điểm $P^\top c$ của bạn là một tổ hợp của hai hàng $r_1$ và $r_2$ của $P$: ở đây là ${{ k2.rows }}$. Mà $Pd = 0$ nói rằng $d$ vuông góc với cả hai hàng, nên cũng vuông góc với mọi tổ hợp của chúng. Mọi đáp án khác là $P^+ p$ cộng thêm một bước vuông góc với nó, và theo định lý Pythagoras thì đáp án đó dài hơn:

$$
\lVert P^+ p + t\,d \rVert^2 = \lVert P^+ p \rVert^2 + t^2\,\lVert d \rVert^2
$$

## Lỗi hay gặp

Với một hệ như thế này, phép khử (elimination) có một thói quen: $z$ là biến tự do (free variable), nên đặt $z = 0$ rồi giải hai ẩn còn lại. Cách đó cho $({{ k2.Z | join(',\\ ') }})$, vòng tròn đỏ. Nó được vẽ tại $p$, nhưng bình phương độ dài của nó là ${{ k2.len2_Z }}$, còn của điểm bạn tìm được là ${{ k2.len2 }}$. Và nếu chọn $x$ làm biến tự do, cũng thói quen đó lại cho một điểm khác. Điểm ngắn nhất thì không phụ thuộc vào cách chọn nào như vậy.

## Điều nó không làm được

$P^+ p$ không phải là điểm đã được chụp. Không ma trận nào tìm được điểm đó: máy ảnh chưa bao giờ đo xem điểm nằm ở đâu trên đường ngắm (line of sight) của nó. $P^+$ trả lời bằng điểm duy nhất không khẳng định gì dọc theo $d$. Đó là lý do một ảnh chỉ cho một đường thẳng, và muốn có độ sâu (depth) thì cần máy ảnh thứ hai.

## Tiếp theo

Một công thức cho trường hợp quá nhiều phương trình, một công thức khác cho trường hợp quá ít. Ở bước tiếp theo lại có ba máy ảnh.
