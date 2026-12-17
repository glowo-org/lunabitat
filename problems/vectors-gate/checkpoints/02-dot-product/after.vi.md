## Kết quả cho thấy điều gì

![Tam giác của bạn, trải phẳng trên trang. Trái: cả hai mũi tên đều xuất phát từ ${{ angle_at }}$, và $\theta$ là góc giữa chúng, phía trong tam giác. Phải: đi vào ${{ angle_at }}$ dọc một cạnh, rồi đi ra dọc cạnh kia. Lúc này góc giữa hai mũi tên là góc phía ngoài, $180^\circ - \theta$.](figure:angle_inside_outside)

Hãy nhìn hình bên trái. Hai cạnh gặp nhau tại ${{ angle_at }}$ là hai mũi tên đi từ ${{ angle_at }}$ tới hai đỉnh còn lại:

$$
{{ show.others[0] }} - {{ angle_at }} = ({{ show.u | join(', ') }}) \qquad {{ show.others[1] }} - {{ angle_at }} = ({{ show.v | join(', ') }})
$$

**Tích vô hướng** (dot product) của chúng là ${{ show.dot }}$. Chia nó cho hai độ dài, bạn được cosin của góc:

$$
\cos\theta = {{ show.cos_tex }} \qquad \theta \approx {{ show.theta }}^\circ
$$

Dấu của tích vô hướng đã báo trước cho bạn loại góc cần chờ đợi: nó {{ "âm, nên góc là góc tù" if show.dot < 0 else "dương, nên góc là góc nhọn" }}.

Giờ hãy nhìn hình bên phải. Cả hai mũi tên phải xuất phát từ ${{ angle_at }}$. Nếu thay vào đó bạn đi vòng quanh tam giác, vào ${{ angle_at }}$ dọc một cạnh rồi ra dọc cạnh kia, thì một mũi tên bị quay ngược lại. Tích vô hướng đổi dấu, và bạn đo được $180^\circ - \theta \approx {{ show.outside }}^\circ$, góc phía ngoài tam giác.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Nearest by Distance, Nearest by Angle*.

## Tiếp theo

Vẫn tam giác đó, và một trong các đường cao của nó.
