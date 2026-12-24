## $T$ là $A$, nhìn từ khung

Ba con số gặp trên đường đi chính là các phần tử của $T$:

$$
T = \begin{bmatrix} \lVert a_1 \rVert & q_1 \cdot a_2 \\ 0 & \lVert u_2 \rVert \end{bmatrix} = {{ k3.T | tex }}
$$

![Mặt phẳng của $a_1$ và $a_2$, trải phẳng trên trang giấy và kẻ ô theo $q_1$ và $q_2$. Các số dọc theo mép tính theo độ dài của $q_1$ và của $q_2$.](figure:frame_paper)

Hãy xem đầu các mũi tên của bạn nằm ở đâu: $a_1$ ở $({{ k3.T[0][0] }}, 0)$ và $a_2$ ở $({{ k3.T[0][1] }}, {{ k3.T[1][1] }})$. Đó chính là các cột của $T$. Vậy **$T$ chứa toạ độ của các mũi tên trong khung**. Trong một cơ sở trực chuẩn (orthonormal), toạ độ là tích vô hướng (dot product) với các vectơ cơ sở, nên một tích duy nhất cho ra $T$:

$$
T = Q^\top A
$$

Số 0 ở góc cho biết $a_1$ không cần đến $q_2$: $q_1$ được tạo ra chỉ từ $a_1$. Ma trận chỉ có số 0 bên dưới đường chéo được gọi là **tam giác trên (upper triangular)**. Sách giáo khoa viết $A = QR$ và gọi đó là **phân tích QR (QR factorisation)**. Ở đây $R$ đã là phép quay, nên ma trận tam giác được gọi là $T$.

Lỗi hay gặp là đặt độ dài của $a_2$ lên đường chéo. Phần tử ở đó là ${{ k3.T[1][1] }}$, độ dài phần còn lại của $a_2$: đoạn nét đứt trong hình. Bản thân mũi tên $a_2$ thì dài hơn.

## Toạ độ của $b$

Đường dài là tính hai tích vô hướng, $q_1 \cdot b$ và $q_2 \cdot b$. Đường ngắn dùng $T$. $b = {{ k3.recipe }}$ là $A$ nhân với vectơ $x = ({{ k3.x | join(', ') }})$, nên $b = Ax = Q\,(Tx)$, và

$$
y = Tx = \begin{bmatrix} {{ k3.y_work[0] }} \\ {{ k3.y_work[1] }} \end{bmatrix} = {{ k3.y | tex }}
$$

Đó cũng là chỗ đầu mũi tên $b$ nằm trong hình.

## Tiếp theo

Hai vectơ đã cho hai cột của $Q$ và hai cột của $T$. Tiếp theo là một vectơ thứ ba.
