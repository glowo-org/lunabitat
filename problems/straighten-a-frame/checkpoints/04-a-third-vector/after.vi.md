## Cột thứ ba của bạn

![Trái: $a_3$ của bạn được tách ra. Mũi tên tím là phần của nó trong mặt phẳng của $q_1$ và $q_2$ (mảng xám), và mũi tên xanh lục $u_3$ là phần còn lại, vuông góc với mặt phẳng. Phải: khung, phóng to nhiều lần, nhìn từ cùng một phía: $q_1$, $q_2$, $q_3$ của bạn, và tích có hướng $q_1 \times q_2$ (nét đứt).](figure:third_steps)

Hai tích vô hướng là $q_1 \cdot a_3 = {{ k4.dots1 }} = {{ k4.r13 }}$ và $q_2 \cdot a_3 = {{ k4.dots2 }} = {{ k4.r23 }}$. Vậy

$$
u_3 = a_3 {{ k4.less }} = {{ k4.u3 | tex }}
$$

Độ dài của nó là $\sqrt{ {{ k4.sq3 }} } = \sqrt{ {{ k4.n3 }} } = {{ k4.r33 }}$, và

$$
q_3 = {{ k4.q3 | tex }}
$$

Cột thứ ba của $T$ là $({{ k4.r13 }}, {{ k4.r23 }}, {{ k4.r33 }})$.

## Không phải tích có hướng

Hãy so sánh $q_3$ của bạn với cột thứ ba của phép quay của bạn:

$$
q_3 = {{ k4.q3 | tex }} \qquad q_1 \times q_2 = {{ k4.cross | tex }}
$$

Chúng ngược nhau. Hãy nhìn hình bên phải: cả hai dài 1, và cả hai vuông góc với $q_1$ và $q_2$. Chúng là hai mũi tên duy nhất làm được vậy.

Gram–Schmidt lấy mũi tên ở phía của $a_3$. Bạn đã thấy điều tương tự trong mặt phẳng, nơi $q_2$ đứng về phía của $a_2$. $a_3$ của bạn nằm ở phía của mặt phẳng mà tích có hướng (cross product) chỉ ra xa: $(q_1 \times q_2) \cdot a_3 = {{ k4.signed }}$, một số âm.

Vậy hãy đặt ba vectơ của bạn vào một ma trận:

$$
Q = {{ k4.Q | tex }}
$$

Nó qua được phép thử $Q^\top Q = I$. Nhưng nó không phải là một phép quay. Định thức (determinant) của nó là $-1$: nó là một phép quay đi kèm một phép đối xứng gương (mirror). Một ma trận như vậy biến bàn tay phải thành bàn tay trái, và không cái cốc nào xoay được như thế. Là một tư thế, nó không có nghĩa gì.

## Vì sao sáu con số dừng ở hai

Bạn có thể biết điều này trước khi bắt đầu. Ba mũi tên là các cột của

$$
A = {{ k4.A | tex }} = QT \qquad T = {{ k4.T | tex }}
$$

Định thức của một tích là tích các định thức (*Undoing a Warp*). $T$ là ma trận tam giác, nên định thức của nó là tích các phần tử trên đường chéo: ${{ k4.det_work }} = {{ k4.det_T }}$. Đường chéo chứa các độ dài, nên tích này dương, dù ba mũi tên là gì đi nữa. Vậy $\det Q$ luôn cùng dấu với $\det A$. Của bạn là $\det A = {{ k4.det }}$, và $\det Q = -1$.

Chín con số tự do cho ra định thức âm cũng dễ như định thức dương. Nếu mạng cho mũi tên ngược lại ${{ k4.flipped }}$ thay cho $a_3$ của bạn, Gram–Schmidt sẽ kết thúc với $q_1 \times q_2$, và $Q$ sẽ là một phép quay.

Với sáu con số thì điều này không thể xảy ra. Không có mũi tên thứ ba nào để chọn phía, và tích có hướng luôn chọn phía tạo ra một phép quay. Đó là lý do biểu diễn 6D (6D representation) dừng lại sau hai mũi tên.

## Toàn bộ phép phân tích

Phương pháp này dùng được cho bao nhiêu vectơ cũng được, miễn là không vectơ nào là tổ hợp của các vectơ đứng trước nó. Mỗi vectơ mới mất các phần của nó dọc theo những $q$ đã có. Các tích vô hướng trên đường đi lấp đầy cột tiếp theo của $T$ phía trên đường chéo, và độ dài của phần còn lại nằm trên đường chéo.

## Luyện gì tiếp theo

Bạn đã tạo một khung từ những vectơ chưa phải là khung, giữ các số trên đường đi trong một thừa số tam giác, và thấy khi nào khung là một phép quay và khi nào nó là một ảnh qua gương.

- Nếu bước 2 làm bạn chậm, hãy quay lại *Along the Line and Away from It*: bài đó luyện việc tách một vectơ theo một hướng.
- Nếu phép thử $Q^\top Q = I$ hay hai ứng viên cho cột thứ ba còn mới với bạn, *The Transpose Leads Back* luyện cả hai.
- Nếu tích có hướng làm bạn mất thời gian, *Normals, Areas and Lines Through Points* luyện nó.

Tiếp theo là bài kiểm tra cuối khối (gate) của khối này. Thừa số $T$ quay lại trong *What a Fit Can Reach*, nơi $A = QT$ giải một phép khớp mà không cần tích $A^\top A$.
