## Một chia cho một số nhỏ

Tách các số đọc (reading) thành phần dọc theo $u_1$ và phần dọc theo $u_2$, chia mỗi phần cho trị kỳ dị (singular value) của nó, rồi ghép điểm lại dọc theo $v_1 = {{ k4.v1 }}$ và $v_2 = {{ k4.v2 }}$, các cột của $V$:

$$
U^\top b = {{ k4.c | tex }} \quad\longrightarrow\quad {{ k4.scaled | tex }} \quad\longrightarrow\quad A^+ b = {{ k4.sum }} = {{ k4.X | tex }}
$$

Các số đọc chính xác cho $U^\top b_0 = ({{ k4.c0 | join(',\\ ') }})$: chỉ có số thứ hai là khác. Vậy sai số của các máy ảnh nằm dọc theo $u_2$, và độ dài của nó là ${{ k4.err }}$. $\Sigma^+$ có $\frac{1}{\sigma_2} = 10$ ở chỗ đó, nên nó nhân sai số lên 10 lần. Đáp án của bạn cách điểm thật, $X_0 = {{ k4.true_sum }}$, một khoảng ${{ k4.move }}$.

![Các đường thẳng của những số đọc nhận được, nhìn từ gần. Bây giờ chúng cắt nhau tại $A^+ b$ (xanh lá). Điểm thật $X_0$ nằm giữa hai đường, gần cả hai. Điểm tím là đáp án đã cắt.](figure:error_grows)

Lỗi không nằm ở phương pháp. $A$ vuông và có nghịch đảo, và khi đó giả nghịch đảo (pseudo-inverse) chính là nghịch đảo ấy: $A^+ = A^{-1}$. Giải đúng hai phương trình cũng cho chính điểm này. Lỗi nằm ở các máy ảnh. Chúng nhìn gần như cùng một hướng, nên hầu như không đo được điểm nằm ở đâu dọc theo các đường ngắm (line of sight). Những gì chúng báo lại về điều đó chủ yếu là nhiễu (noise).

## Phép cắt làm gì

Phép cắt bỏ hẳn hướng đó:

$$
V\,\Sigma^+_{\text{cut}}\,U^\top b = {{ k4.cut_sum }} = {{ k4.cut | tex }}
$$

Đáp án này không có phần nào dọc theo $v_2$, đúng như khi hai máy ảnh nhìn cùng một hướng, như ở bước trước. Sai số không chạm tới nó được. Nhưng nó cũng không phải là điểm thật: nó cách điểm thật ${{ k4.lost }}$, chính là phần của $X_0$ dọc theo $v_2$ mà nó đã bỏ đi. Ở đây, cái giá đó nhỏ hơn sai số ${{ k4.move }}$. Với một điểm nằm xa hơn dọc theo $v_2$, cái giá sẽ lớn hơn.

`np.linalg.pinv(A)` cho đáp án thứ nhất của bạn: mặc định, nó chỉ cắt những trị kỳ dị bằng 0, hoặc chỉ khác 0 do làm tròn. `np.linalg.pinv(A, rcond=0.05)` cho đáp án thứ hai: nó cắt mọi trị kỳ dị nhỏ hơn 0.05 lần trị kỳ dị lớn nhất. `rcond` nên lớn bao nhiêu là tuỳ vào nhiễu của bạn. *How Much an Error Grows* đo xem một ma trận bất kỳ có thể làm một sai số lớn lên bao nhiêu.

## Luyện gì tiếp theo

Giả nghịch đảo dẫn ngược về những gì dẫn ngược về được, và đưa phần còn lại về 0. Chỉ một quy tắc đó đã cho bình phương tối thiểu (least squares), đáp án ngắn nhất và phép cắt. Nhưng khi vế phải của mọi phương trình đều là 0, $A^+ b$ là vectơ không, và nó không cho bạn biết gì. *Lines That Almost Meet* đi tìm đáp án tốt nhất khác vectơ không.
