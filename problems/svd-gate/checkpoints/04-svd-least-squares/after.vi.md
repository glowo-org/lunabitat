## Luồng mà cửa sổ hầu như không nhận ra

$\lVert B\,d \rVert^2 = d^\top (B^\top B)\, d$, và với các luồng đơn vị (unit flow), dạng toàn phương (quadratic form) này nhỏ nhất dọc theo vectơ riêng (eigenvector) ứng với trị riêng (eigenvalue) nhỏ nhất:

$$
B^\top B = {{ k4.H | tex }} \qquad {{ k4.poly }} = {{ k4.factored }}
$$

Trị riêng nhỏ nhất là ${{ k4.m2 }}$, và vectơ riêng của nó là nghiệm của $(B^\top B - {{ k4.m2 }} I)\,d = 0$:

$$
{{ k4.shift | tex }} d = 0 \qquad d = {{ k4.d }} \qquad B\,d = {{ k4.miss }}
$$

![Ba gradient của cửa sổ thứ hai, vẽ từ cùng một điểm. Mỗi chấm cam là cái bóng của một gradient trên đường thẳng của $d$, tức số đọc của điểm ảnh đó. Đường xanh dương là hướng mà cửa sổ đọc mạnh nhất.](figure:read_least)

Bình phương của ba số đọc (reading) cộng lại bằng ${{ k4.m2 }}$, nên $\lVert B\,d \rVert = {{ k4.s2 }}{{ k4.s2_dec }}$. Đó là trị kỳ dị (singular value) nhỏ nhất của $B$, và $d$ là vectơ kỳ dị phải (right singular vector) ứng với nó. Luồng mà cửa sổ này đọc mạnh nhất thì được đọc với $\sigma_1(B) = {{ k4.s1 }}{{ k4.s1_dec }}$.

Tính chung cả ba, các gradient của bạn vươn dài dọc theo đường xanh dương hơn nhiều so với theo hướng vuông góc với nó. Vậy cửa sổ này gần như nằm trên một cạnh (edge), và $d$ chạy dọc theo cạnh đó. Nếu các gradient nằm đúng trên một đường thẳng thì $B\,d$ sẽ bằng 0, và $d$ sẽ sinh ra không gian null (null space). Khi có nhiễu (noise), trong không gian null chỉ còn vectơ không, và vectơ đơn vị có $\lVert B\,d \rVert$ nhỏ nhất thế chỗ cho nó. Thị giác máy tính thường giải các hệ $M\,x \approx 0$ lập từ số đo theo cách này.

Lỗi hay gặp ở đây là quay một gradient đi một góc vuông, chẳng hạn gradient của điểm ảnh {{ k4.top }}, rồi lấy luồng đơn vị dọc theo $({{ k4.across | join(', ') }})$. Với luồng đó, điểm ảnh {{ k4.top }} đọc được 0. Nhưng bình phương của ba số đọc cộng lại bằng ${{ k4.across_sum }}{{ k4.across_dec }}$, lớn hơn ${{ k4.m2 }}$: phải tính cả ba điểm ảnh, không phải một.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Lines That Almost Meet*.

## Tiếp theo

Bộ theo dõi (tracker) tin được những gì cửa sổ này nói đến mức nào?
