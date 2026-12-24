## Camera quyết định chọn phía nào

Một **tích có hướng** (cross product) cho cả hai đáp án. Hãy nhân có hướng hai cạnh xuất phát từ $A$, và gọi kết quả là $c$:

$$
c = (B - A) \times (C - A) = ({{ show.e1 | join(', ') }}) \times ({{ show.e2 | join(', ') }}) = ({{ show.cross | join(', ') }})
$$

![Trái: tam giác của bạn là một nửa hình bình hành dựng trên $B - A$ và $C - A$. Phải: mặt phẳng chứa nó, nhìn gần như dọc theo chính mặt phẳng ấy, cùng với hướng (không phải độ dài) của $c$, của $n$ và từ $A$ tới camera $E$.](figure:normal_and_camera)

**Độ dài của $c$** là diện tích hình bình hành dựng trên hai cạnh, ${{ show.norm_tex }}$. Tam giác là một nửa hình bình hành đó, nên diện tích của nó là ${{ show.area_tex }}$.

**Hướng của $c$** vuông góc với mặt phẳng, nhưng ở phía nào? Hãy so nó với mũi tên từ tam giác tới camera, ${E - A} = ({{ show.to_camera | join(', ') }})$. Tích vô hướng của hai mũi tên là ${{ show.facing }}$. Số này âm, nên $c$ chỉ ra xa camera. Quay ngược $c$ lại và đưa nó về độ dài 1:

$$
n = \left({{ show.n_tex | join(', ') }}\right)
$$

Lỗi hay gặp ở đây là tin vào thứ tự các chữ cái $A$, $B$, $C$. Thứ tự đó không nói gì về camera, và với tam giác của bạn, nó cho ra vectơ pháp tuyến quay ra xa camera.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Normals, Areas and Lines Through Points*.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Vectors, dot products and projections*.

Khối tiếp theo là *Matrices as linear maps*, bắt đầu với bài *Where the Basis Lands*. Ý đầu tiên của bài đó chính là checkpoint 1 của bài kiểm tra này, viết theo một cách khác. Hãy xếp hai cạnh thành hai cột của một ma trận: khi đó ${s\,(B - A) + t\,(C - A)}$ là ma trận đó nhân với vectơ $(s, t)$.
