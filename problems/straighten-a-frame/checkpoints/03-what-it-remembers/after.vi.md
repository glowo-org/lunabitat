## Hai công thức pha

Đọc theo chiều ngược, các bước cho

$$
a_1 = {{ k2.t11 }}\,q_1 \qquad a_2 = {{ k3.a2_recipe }}
$$

và hai công thức pha là các cột của $T$:

![$A = QT$ với các số của bạn.](figure:factor_found)

Số 0 ở góc nói rằng $a_1$ không cần $q_2$: $q_1$ được tạo chỉ từ $a_1$. Một ma trận có các số 0 bên dưới đường chéo được gọi là **tam giác trên (upper triangular)**.

Hãy xem ba con số đã đi đâu. Đường chéo chứa hai độ dài, $\lVert a_1 \rVert$ và $\lVert u_2 \rVert$: độ dài của mỗi mũi tên vào lúc nó được đưa về độ dài 1. Chúng là số dương. Phía trên đường chéo là tích vô hướng $q_1 \cdot a_2$ của bước 2.

Sách giáo khoa gọi đây là **phân tích QR (QR factorisation)** và viết $A = QR$. Trong bài này $R$ đã là phép quay, nên ở đây thừa số tam giác là $T$. `np.linalg.qr(A)` cho bạn cả hai thừa số. Nó có thể cho một cột của $Q$ với dấu ngược lại, và khi đó cùng hàng ấy của $T$ cũng đổi dấu; với đường chéo dương, như Gram–Schmidt tạo ra, chỉ có một cặp như vậy.

## $T$ là $A$, nhìn từ khung

![Mặt phẳng của $a_1$ và $a_2$, đặt nằm trên trang giấy và kẻ ô theo $q_1$ và $q_2$. Các số dọc theo mép đếm độ dài theo $q_1$ và theo $q_2$. $a_1$ nằm trên trục thứ nhất. Đường nét đứt hạ từ đầu của $a_2$ xuống trục đó, vuông góc với nó.](figure:frame_paper)

Đây là mặt phẳng của hai mũi tên của bạn, đặt nằm phẳng trên trang giấy. Giấy được kẻ ô theo $q_1$ và $q_2$. Hãy đọc chỗ các mũi tên kết thúc: $a_1$ ở $({{ k3.T[0][0] }}, 0)$ và $a_2$ ở $({{ k3.T[0][1] }}, {{ k3.T[1][1] }})$. Đó là các cột của $T$.

Vậy $T$ chứa toạ độ của $a_1$ và $a_2$ trong khung. Trong *The Transpose Leads Back*, toạ độ trong một cơ sở trực chuẩn là tích vô hướng với các vectơ cơ sở, và điều đó cho một cách thứ hai để viết thừa số: $T = Q^\top A$.

Khung là trực chuẩn, nên hình này cho đúng độ dài và đúng góc. Nó là $A$ của bạn, không mất gì ngoài cách mặt phẳng được xoay trong không gian, và đó chính là thứ $Q$ giữ lại.

## Toạ độ của $b$

**Đường ngắn.** $b = {{ k3.recipe }}$ là $A$ nhân với vectơ $x = ({{ k3.x | join(', ') }})$. Thay $A$ bằng $QT$:

$$
b = Ax = Q\,(Tx)
$$

Vậy toạ độ của $b$ trong khung là $y = Tx$:

$$
y = \begin{bmatrix} {{ k3.y_work[0] }} \\ {{ k3.y_work[1] }} \end{bmatrix} = {{ k3.y | tex }}
$$

**Đường dài.** Lấy tích vô hướng của $b$ với khung: $q_1 \cdot b = {{ k3.dots_b[0] }} = {{ k3.y[0] }}$ và $q_2 \cdot b = {{ k3.dots_b[1] }} = {{ k3.y[1] }}$. Vẫn hai số đó.

Trong hình ở trên, $b$ kết thúc ở $({{ k3.y[0] }}, {{ k3.y[1] }})$.

$x$ và $y$ mô tả một vectơ trong hai cơ sở: $x$ đếm theo $a_1$ và $a_2$, còn $y$ đếm theo $q_1$ và $q_2$. $T$ biến cặp số thứ nhất thành cặp số thứ hai. Đó là một phép đổi cơ sở (change of basis), như trong *Same Map, Other Axes*.

## Ba lỗi hay gặp

- **Đổi chỗ hàng và cột.** Ma trận ${{ k3.transposed | tex }}$ có số 0 ở góc kia. Cột thứ nhất của nó sẽ nói rằng $a_1$ cần $q_2$.
- **$a_1$ thay cho $q_1$.** Phần tử phía trên đường chéo là $q_1 \cdot a_2 = {{ k2.t12 }}$, không phải $a_1 \cdot a_2$.
- **Độ dài của $a_2$ trên đường chéo.** Phần tử thứ hai trên đường chéo là độ dài của phần còn lại của $a_2$, tức là ${{ k2.t22 }}$. Bản thân $a_2$ dài hơn.

## Tiếp theo

Hai vectơ đã cho hai cột của $Q$ và một thừa số $T$ có hai cột. Tiếp theo là một vectơ thứ ba.
