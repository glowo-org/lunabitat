## Không còn nghịch đảo nữa

Khi các cột trực chuẩn (orthonormal), không phải tính nghịch đảo nào cả: giải một hệ tam giác là có phép khớp.

$$
Q = {{ k3.Q | tex }} \qquad R = {{ k3.R | tex }} \qquad Q^\top b = {{ k3.c | tex }}
$$

Hàng dưới của $R\,w = Q^\top b$ là ${{ k3.row2 }}${% if k3.r22 != 1 %}, nên $w_2 = {{ k3.w2 }}${% endif %}. Hàng trên là ${{ k3.row1 }}$, nên $w_1 = {{ k3.w1 }}$. Tổ hợp ${{ k3.mix }}$ này của các mẫu bằng $({{ k2.p | join(',\\ ') }})$, đúng là mảnh ảnh khớp $p$ của checkpoint 2.

Vì sao vẫn là phép khớp đó? Hãy thay $A = QR$ vào hệ phương trình chuẩn (normal equations). [Chuyển vị (transpose)](concept:matrix-transpose) của $QR$ là $R^\top Q^\top$, và các cột của $Q$ trực chuẩn nên $Q^\top Q = I$:

$$
R^\top Q^\top Q\,R\,w = R^\top Q^\top b \quad\Longrightarrow\quad R^\top R\,w = R^\top Q^\top b
$$

$R^\top$ có nghịch đảo, vì trên đường chéo của nó không có số nào bằng 0. Nhân cả hai vế với nghịch đảo đó, và còn lại $R\,w = Q^\top b$.

## Một mảnh ảnh, hai cách mô tả

![Mặt phẳng của các mẫu, trải phẳng ra trang giấy, với $q_1$ hướng sang phải và $q_2$ hướng lên. Mảnh ảnh khớp $p$ (xanh lá) kết thúc ở điểm $Q^\top b$. Các mũi tên nét đứt đi $w_1$ lần $a_1$, rồi $w_2$ lần $a_2$, và cũng kết thúc ở đó.](figure:frame_paper)

$Q^\top b$ chứa toạ độ của $p$ trong hệ khung (frame) $q_1$, $q_2$. Các lượng $w$ mô tả cũng chính $p$ đó, nhưng là một tổ hợp của $a_1$ và $a_2$. Chỗ dễ sai là lấy cái này thay cho cái kia; $R$ dẫn từ $w$ tới $Q^\top b$.

Trong hệ khung này, bạn được phép chiếu lên từng cột một rồi cộng lại, vì các cột vuông góc với nhau. Chúng lại có độ dài 1, nên cũng không phải chia:

$$
P = q_1\,q_1^\top + q_2\,q_2^\top = Q\,Q^\top
$$

## Trong code

Code chuộng cách này hơn hệ phương trình chuẩn. Máy tính làm tròn các con số, và khi hai cột gần như song song, $A^\top A$ có thể đánh mất khác biệt nhỏ giữa chúng. *A Fit That Must Not Square* cho thấy điều đó. `np.linalg.qr(A)` có thể trả về số âm trên đường chéo của $R$, và khi đó các cột tương ứng của $Q$ cũng đổi dấu. Tích $QR$ vẫn như cũ, và $w$ cũng vậy.

## Tiếp theo

$P$ còn cho biết thêm một điều: mỗi phép đo có sức nặng đến đâu. Checkpoint cuối cùng đọc điều đó từ $P$ của một đường thẳng khớp với các điểm cạnh.
