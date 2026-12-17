## Bốn con số của bạn là gì

Phần tính toán của bạn có ba tích vô hướng: $q \cdot q = {{ show.q_norm2 }}$, $c_1 \cdot c_1 = {{ show.norm2[0] }}$ và $q \cdot c_1 = {{ show.dot[0] }}$. Cả bốn đáp án đều đến từ chúng:

$$
\lVert q - c_1 \rVert = {{ show.dist[0] }} \qquad \frac{q \cdot c_1}{\lVert q \rVert \, \lVert c_1 \rVert} = \frac{ {{ show.dot[0] }} }{ {{ show.q_norm }} \cdot {{ show.norm[0] }} } = {{ show.cos1 }}
$$

Hai vectơ luôn nằm trong một mặt phẳng đi qua gốc toạ độ, dù chúng có bao nhiêu phần tử. Trong mặt phẳng đó, $q$ và $c_1$ chỉ là hai mũi tên, giống $u$ và $v$ của ví dụ nhỏ, với đúng độ dài thật và đúng góc thật giữa chúng:

![$q$ và $c_1$ của bạn trong mặt phẳng mà chúng tạo ra. Mỗi độ dài được viết cạnh mũi tên của nó, khoảng cách được viết cạnh khoảng hở nét đứt giữa hai đầu mũi tên; $\theta$ là góc mà bạn đã tìm được cosin của nó.](figure:your_plane)

**Khoảng cách hỏi hai đầu mũi tên cách nhau bao xa.** Mọi thứ của cặp vectơ đều góp vào nó: cả hai hướng và cả hai độ dài.

**Cosin chỉ hỏi về hướng.** Hãy đọc công thức của nó như sau:

$$
\frac{q}{\lVert q \rVert} \cdot \frac{c_1}{\lVert c_1 \rVert}
$$

Trước hết, mỗi vectơ được đưa về độ dài 1. Sau đó bạn lấy tích vô hướng của phần còn lại. Chính phép chia này làm cho cosin hữu ích. Tích vô hướng trần $q \cdot c_1 = {{ show.dot[0] }}$ tự nó không nói lên nhiều: nó lớn khi hai vectơ chỉ cùng một hướng, và nó cũng lớn y như vậy khi chúng chỉ hợp nhau một nửa nhưng có một vectơ rất dài.

## Cùng hướng, dài {{ times_word }}

Hãy nhìn ${{ times }}c_1 = ({{ scaled | join(", ") }})$, một ứng viên chỉ đúng hướng của $c_1$ và dài {{ times_word }}:

![Trái: $q$ và $c_1$. Phải: $q$ và ${{ times }}c_1$ (mũi tên rộng màu nhạt), nằm dọc theo $c_1$. Góc $\theta$ ở hai hình là như nhau; khoảng hở tới đầu mũi tên $q$ thì không.](figure:doubled)

- Tích vô hướng với $q$ đi từ ${{ show.dot[0] }}$ tới ${{ scaled_dot }}$: lớn {{ times_word }}.
- Khoảng cách tới $q$ đi từ ${{ show.dist[0] }}$ tới ${{ scaled_dist }}$.
- Độ tương đồng cosin vẫn là ${{ show.cos1 }}$.

## Thử xem

Đây là hai mũi tên $q$ và $c$ trong mặt phẳng để bạn kéo. Bên dưới hình, bạn đọc được tích vô hướng của chúng (dòng `q · c`) và góc giữa chúng (dòng `angle`).

![Kéo đầu mũi tên $c$ ra xa dọc theo chính đường thẳng của nó: tích vô hướng tăng, góc giữ nguyên. Rồi xoay $c$ cho tới khi nó vuông góc với $q$: tích vô hướng bằng $0$, dù các mũi tên dài bao nhiêu.](figure:drag_pair)

## Tiếp theo

Một bộ so khớp không bao giờ chỉ xem một ứng viên. Nó nhận nhiều ứng viên, và phải nói cái nào gần nhất, bằng cây thước nó chọn. Checkpoint tiếp theo cho bạn ba ứng viên cho cùng một $q$, và cả hai cây thước. Một trong ba ứng viên không đi kèm các phần tử của nó: bạn chỉ có hai con số về nó, và chừng đó là đủ.
