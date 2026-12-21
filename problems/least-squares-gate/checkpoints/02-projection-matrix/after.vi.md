## Kết quả cho thấy gì

Phép chiếu lên mặt phẳng của các cột là $P = A\,(A^\top A)^{-1} A^\top$. $A^\top A$ của bạn có định thức (determinant) ${{ k2.det }}$, nên tích đó tính khá dài.

Với ba điểm ảnh và hai ẩn thì có một cách ngắn hơn. Mặt phẳng của các cột có đúng một hướng vuông góc với nó, là pháp tuyến (normal) của nó. Tích có hướng (cross product) của hai cột cho hướng đó:

$$
a_1 \times a_2 = {{ k2.cross | tex }}{% if k2.scaled %} = {{ k2.r22 }}\,{{ k2.n | tex }}{% endif %} \qquad n = {{ k2.n | tex }} \qquad n \cdot n = {{ k2.nn }}
$$

Chiếu lên mặt phẳng cũng chính là bỏ đi phần dọc theo $n$:

$$
P = I - \frac{n\,n^\top}{n \cdot n} = I - \frac{1}{ {{ k2.nn }} }{{ k2.n_outer | tex }} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}
$$

Cả hai cách cho cùng một ma trận. Hãy để ý $P$ được tạo từ gì: các gradient, và không gì khác. Bộ theo dõi (tracker) có thể dựng nó một lần và dùng cho mọi khung hình.

Với khung hình 2, $n \cdot b = {{ k2.nb_work }} = {{ k2.nb }}$, nên phần của $b$ dọc theo $n$ là

$$
e = b - P\,b = \frac{n \cdot b}{n \cdot n}\,n = {{ k2.share_work }}\,n = {% if k2.reduces %}{{ k2.share }} = {% endif %}{{ k2.e | tex }}
$$

![Vectơ $b$ của bạn được tách làm hai. Mũi tên xanh lá $p = P\,b$ nằm trong mặt phẳng của các cột: nó là phần mà luồng tốt nhất giải thích được. Mũi tên tím $e$ vuông góc với mặt phẳng: không luồng nào với tới được nó.](figure:second_split)

Phần khớp là $p = P\,b = {{ k2.fit_pair }}$. Nó là một tổ hợp của $a_1$ và $a_2$, và các lượng của tổ hợp này chính là luồng (flow) bình phương tối thiểu của khung hình 2. Bạn không cần luồng đó để tìm $e$.

Hãy so với checkpoint 1. Phần dư (leftover) của khung hình 1 là ${{ k2.first_share }}$, và phần dư của khung hình 2 là ${{ k2.share }}$: cả hai đều nằm dọc theo $n$. Với ba điểm ảnh và hai ẩn, một phép khớp chỉ có thể để lại phần dư theo đúng một hướng.

Bộ theo dõi để mắt đến độ lớn của $e$. Phần dư nhỏ là nhiễu. Phần dư lớn nghĩa là không chuyển động nào của cửa sổ giải thích được khung hình: có vật gì đó đã đi vào phía trước điểm, hoặc mảnh ảnh đã thay đổi. Khi đó bộ theo dõi ngừng bám theo điểm này. Phần dư của bạn lớn chỉ vì bài này cần những con số tính được chính xác.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *What a Fit Can Reach*.

## Tiếp theo

Bộ theo dõi giải cùng một kiểu hệ cho mọi khung hình, với cùng một $A$. Vì vậy nó chuẩn bị $A$ một lần, và sau đó mỗi khung hình chỉ tốn ít công.
