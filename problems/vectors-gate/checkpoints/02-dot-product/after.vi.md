## Cả hai mũi tên đều xuất phát từ ${{ angle_at }}$

![Tam giác của bạn, trải phẳng trên trang. Trái: cả hai mũi tên đều xuất phát từ ${{ angle_at }}$. Phải: một mũi tên đi vào ${{ angle_at }}$, và góc giữa hai mũi tên nằm phía ngoài tam giác.](figure:angle_inside_outside)

Góc $\theta$ tại ${{ angle_at }}$ là góc giữa hai mũi tên đi từ ${{ angle_at }}$ tới hai đỉnh còn lại:

$$
{{ show.others[0] }} - {{ angle_at }} = ({{ show.u | join(', ') }}) \qquad {{ show.others[1] }} - {{ angle_at }} = ({{ show.v | join(', ') }})
$$

**Tích vô hướng** (dot product) của chúng là ${{ show.dot }}$. Chia nó cho cả hai độ dài, bạn được cosin của góc:

$$
\cos\theta = {{ show.cos_tex }} \qquad \theta \approx {{ show.theta }}^\circ
$$

Lỗi hay gặp ở đây là đi vòng theo tam giác: vào ${{ angle_at }}$ dọc theo một cạnh, rồi ra dọc theo cạnh kia. Khi đó một mũi tên bị quay ngược lại, nên tích vô hướng đổi dấu. Bạn sẽ được $180^\circ - \theta \approx {{ show.outside }}^\circ$, góc phía ngoài tam giác.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Nearest by Distance, Nearest by Angle*.

## Tiếp theo

Vẫn tam giác đó, và một trong các đường cao của nó.
