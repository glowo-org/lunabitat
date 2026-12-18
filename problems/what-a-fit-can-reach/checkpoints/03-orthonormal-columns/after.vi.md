## Các nhân tử của bạn

Gram–Schmidt trên hai cột của bạn, từng bước một:

- $\lVert a_1 \rVert^2 = {{ k3.sq1 }} = {{ k3.n1 }}$, nên $\lVert a_1 \rVert = {{ k3.r11 }}$ và $q_1 = \left({{ k3.q1 | join(',\\ ') }}\right)$;
- $q_1 \cdot a_2 = {{ k3.dots }} = {{ k3.r12 }}$, nên $u_2 = a_2 {{ k3.less }} = \left({{ k3.u2 | join(',\\ ') }}\right)$;
- $\lVert u_2 \rVert^2 = {{ k3.sq2 }} = {{ k3.n2 }}$, nên $\lVert u_2 \rVert = {{ k3.r22 }}$ và $q_2 = \left({{ k3.q2 | join(',\\ ') }}\right)$.

$$
Q = {{ k3.Q | tex }} \qquad R = {{ k3.R | tex }}
$$

Vế phải cần hai tích vô hướng:

$$
Q^\top b = \begin{bmatrix} q_1 \cdot b \\ q_2 \cdot b \end{bmatrix} = {{ k3.c | tex }}
$$

Giờ giải $R\,w = Q^\top b$ từ dưới lên. Hàng dưới nói ${{ k3.row2 }}${% if k3.r22 != 1 %}, nên $w_2 = {{ k3.w2 }}${% endif %}. Hàng trên nói ${{ k3.row1 }}$, nên $w_1 = {{ k3.w1 }}$.

Tổ hợp gần nhất của các mẫu của bạn là ${{ k3.mix }}$, và đó là $({{ k2.p | join(',\\ ') }})$: mảnh ảnh khớp $p$ của checkpoint trước. Không cần lập $A^\top A$, và không cần nghịch đảo ma trận nào.

## Hai cách mô tả một mảnh ảnh

Mảnh ảnh khớp $p$ nằm trong mặt phẳng của các mẫu của bạn. Hãy đặt mặt phẳng đó nằm phẳng trên trang giấy, với $q_1$ hướng sang phải và $q_2$ hướng lên:

![Mặt phẳng của các mẫu của bạn, đặt nằm phẳng. $a_1$ và $a_2$ kết thúc ở chỗ mà các cột của $R$ chỉ ra. Mảnh ảnh khớp $p$ (xanh lá) kết thúc ở điểm $Q^\top b$. Các mũi tên mảnh đi $w_1$ lần $a_1$ rồi $w_2$ lần $a_2$: chúng cũng kết thúc ở $p$.](figure:frame_paper)

Trong hình này, $p$ có hai cách mô tả.

- Trong hệ khung (frame) $q_1$, $q_2$, toạ độ của nó là $Q^\top b = ({{ k3.c | join(',\\ ') }})$. Chúng tốn hai tích vô hướng.
- Là một tổ hợp của các mẫu của bạn, các lượng của nó là $w = ({{ k3.w | join(',\\ ') }})$. Đó là thứ mà phép khớp được yêu cầu tìm.

$R$ dẫn từ cách mô tả này sang cách kia: các cột của nó là $a_1$ và $a_2$ trong hệ khung, nên $R\,w$ là tổ hợp $w$ viết trong hệ khung. Đó chính là phương trình $R\,w = Q^\top b$. Nó là một phép đổi toạ độ, như trong bài *A Grid of Your Own*. Gõ $Q^\top b$ vào chỗ hỏi $w$ là nhầm hai cách mô tả với nhau.

<!-- page -->

## Lại là phép chiếu

Với $Q$ của bạn, phép chiếu là hai phép chiếu kiểu checkpoint 1, cộng lại:

$$
Q\,Q^\top = q_1\,q_1^\top + q_2\,q_2^\top = \frac{1}{ {{ k3.den2 }} }{{ k3.outer1 | tex }} + \frac{1}{ {{ k3.den2 }} }{{ k3.outer2 | tex }} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}
$$

Đó là $P$ của checkpoint trước, tìm được mà không cần nghịch đảo.

Hệ khung còn cho biết độ lớn của phần dư trước khi làm bất kỳ phép khớp nào. $b$ là $p$ cộng $e$, hai vectơ này vuông góc với nhau, và $p$ dài đúng như các toạ độ $Q^\top b$ của nó cho biết. Theo Pythagoras

$$
\lVert e \rVert^2 = \lVert b \rVert^2 - \lVert Q^\top b \rVert^2 = {{ k3.bb }} - {{ k3.cc }} = {{ k3.ee }}
$$

Hãy kiểm tra với phần dư $e = ({{ k2.e | join(',\\ ') }})$ của bạn: bình phương độ dài của nó là ${{ k3.ee_work }} = {{ k3.ee }}$.

## Vì sao code giải theo cách này

Với số nguyên, cả hai cách cho cùng một $w$. Máy tính làm tròn mọi con số, và khi đó hai cách cho kết quả khác nhau. Lập $A^\top A$ nghĩa là nhân các cột với nhau. Nếu các cột gần song song, những khác biệt nhỏ giữa chúng rơi xuống dưới mức làm tròn, và chúng mất đi trước khi việc giải bắt đầu. $R\,w = Q^\top b$ không bao giờ lập tích đó. Các bộ giải trong thư viện dùng QR hoặc SVD, không bao giờ dùng $A^\top A$: `np.linalg.lstsq` dùng SVD.

Làm bằng tay thì bạn không cảm nhận được điều này, vì không có gì bị làm tròn. Bài *A Fit That Must Not Square* cho thấy nó trong code.

Một điều cần biết khi bạn gọi `np.linalg.qr(A)`: nó có thể trả về $-q_1$ ở chỗ bạn có $q_1$, với một số âm trên đường chéo của $R$. Tích $QR$ vẫn như vậy, và $w$ cũng vậy.

## Tiếp theo

Cho đến giờ, mọi phép đo đều có cùng trọng số trong $P$. Checkpoint cuối cùng quay lại một đường thẳng đi qua các điểm cạnh, và xem xét $P$ từng điểm một.
