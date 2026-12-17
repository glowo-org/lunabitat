## Kết quả cho thấy điều gì

Lấy **tích có hướng** (cross product) của hai cạnh xuất phát từ $A$, và gọi kết quả là $c$:

$$
c = (B - A) \times (C - A) = ({{ show.e1 | join(', ') }}) \times ({{ show.e2 | join(', ') }}) = ({{ show.cross | join(', ') }})
$$

![Trái: tam giác trải phẳng. Nó là một nửa của hình bình hành nét đứt dựng trên hai cạnh xuất phát từ $A$. Phải: tam giác của bạn và một mảnh màu xám của mặt phẳng chứa nó, nhìn gần như từ cạnh bên, để thấy được hai phía của mặt phẳng. Từ giữa tam giác, $c$ (tím, nét đứt) chỉ về phía không có camera, còn $n$ (xanh lục) chỉ về phía có camera. Cả hai được vẽ dài 2 đơn vị, chỉ để cho thấy hướng. Mũi tên xanh mòng két chỉ từ $A$ về phía camera.](figure:normal_and_camera)

**Độ dài của $c$** là ${{ show.norm_tex }}$. Đó là diện tích hình bình hành dựng trên hai cạnh. Tam giác là một nửa hình bình hành, nên diện tích của nó là ${{ show.area_tex }}$.

**Hướng của $c$** vuông góc với mặt phẳng. Nhưng ở phía nào của mặt phẳng? Chỉ camera mới cho bạn biết bạn cần phía nào. Mũi tên từ tam giác tới camera là $E - A = ({{ show.to_camera | join(', ') }})$, và tích vô hướng của nó với $c$ là ${{ show.facing }}$. Số này âm, nên $c$ chỉ ra xa camera. Vectơ pháp tuyến $n$ là vectơ ngược hướng với $c$, được đưa về độ dài 1:

$$
n = \left({{ show.n_tex | join(', ') }}\right)
$$

Thứ tự các chữ cái $A$, $B$, $C$ không cho bạn biết gì về camera. Trên tam giác của bạn, thứ tự đó cho ra vectơ pháp tuyến quay ra xa camera.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Normals, Areas and Lines Through Points*.

<!-- page -->

## Một tam giác, bốn câu trả lời

![Cạnh từ ${{ side[0] }}$ tới ${{ side[1] }}$ làm đáy (xanh lam), và đường cao xuống cạnh đó (xanh lục), từ checkpoint 3.](figure:base_and_height)

Checkpoint 3 đã đo cùng tam giác này theo một cách khác. Cạnh từ ${{ side[0] }}$ tới ${{ side[1] }}$ có độ dài ${{ show.base_tex }}$, và đường cao xuống cạnh đó là ${{ show.h_tex }}$. Một nửa đáy nhân chiều cao:

$$
\tfrac{1}{2} \cdot {{ show.base_tex }} \cdot {{ show.h_tex }} = {{ show.area_tex }}
$$

Lại là diện tích đó, mà không cần tích có hướng. Đây không phải chuyện ngẫu nhiên. Độ dài của $a \times b$ bằng độ dài của $a$ nhân với độ dài phần của $b$ vuông góc với $a$. Tích có hướng bỏ qua phần của $b$ nằm dọc theo $a$: đúng phần mà hình chiếu ở checkpoint 3 đã tách ra.

Bốn checkpoint đã làm bốn việc với các cạnh của một tam giác. Tổ hợp hai cạnh thì tới được mọi điểm của mặt phẳng chứa nó. Tích vô hướng cho góc giữa hai cạnh. Hình chiếu tách một cạnh thành một phần dọc theo cạnh kia và một phần vuông góc với nó. Tích có hướng cho hướng duy nhất mà không tổ hợp nào của các cạnh tới được, cùng với diện tích giữa chúng.

Trình kết xuất hỏi những câu này với mọi tam giác của một lưới tam giác. Cặp $s$, $t$ đặt một điểm lên tam giác, và cho biết màu nào của texture thuộc về điểm đó. Vectơ pháp tuyến của tam giác có quay về phía camera hay không quyết định tam giác có được vẽ hay không. Tích vô hướng của vectơ pháp tuyến đó với hướng ánh sáng quyết định tam giác sáng tới mức nào.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, khối *Vectors, dot products and projections* đã ở phía sau bạn.

Khối tiếp theo là *Matrices as linear maps*, và nó bắt đầu với *Where the Basis Lands*. Ý đầu tiên của nó chính là checkpoint 1 của bài kiểm tra này, viết theo một cách khác. Xếp hai cạnh đứng kề nhau, làm hai cột của một ma trận: khi đó $s\,(B - A) + t\,(C - A)$ là ma trận đó nhân với vectơ $(s, t)$.
