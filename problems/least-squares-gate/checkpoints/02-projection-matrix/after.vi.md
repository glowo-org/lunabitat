## Phần không giải thích được chỉ có một hướng

![Vectơ $b$ của bạn, tách làm hai. Mũi tên xanh lá $p = P\,b$ nằm trong mặt phẳng của các cột: đó là phần mà luồng tốt nhất giải thích được. Mũi tên tím $e$ vuông góc với mặt phẳng: không luồng nào với tới nó.](figure:second_split)

Công thức $P = A\,(A^\top A)^{-1} A^\top$ cho ra ma trận của bạn, nhưng phải nhân khá dài. Với ba điểm ảnh và hai ẩn thì có cách ngắn hơn. Chỉ có một hướng vuông góc với mặt phẳng, và [tích có hướng (cross product)](concept:cross-product) của hai cột cho ta hướng đó:

$$
a_1 \times a_2 = {{ k2.cross | tex }}{% if k2.scaled %} = {{ k2.r22 }}\,{{ k2.n | tex }}{% endif %} \qquad n = {{ k2.n | tex }} \qquad n \cdot n = {{ k2.nn }}
$$

Chiếu lên mặt phẳng chính là bỏ đi phần dọc theo $n$:

$$
P = I - \frac{n\,n^\top}{n \cdot n} = I - \frac{1}{ {{ k2.nn }} }{{ k2.n_outer | tex }} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}
$$

Phần bỏ đi ấy là phần mà không luồng (flow) nào giải thích được. Ở khung hình 2, $n \cdot b = {{ k2.nb_work }} = {{ k2.nb }}$, nên

$$
e = b - P\,b = \frac{n \cdot b}{n \cdot n}\,n = {{ k2.share_work }}\,n = {{ k2.e | tex }}
$$

Bộ theo dõi (tracker) luôn để ý độ lớn của $e$. Khi $e$ lớn, có vật gì đó đã che mất điểm đang theo dõi, hoặc mảnh ảnh đã thay đổi, và bộ theo dõi thôi không bám theo điểm đó nữa.

Lỗi hay gặp ở đây là chiếu lên $a_1$, chiếu lên $a_2$, rồi cộng hai kết quả lại. Cách đó chỉ đúng khi hai cột vuông góc với nhau, còn hai cột của bạn có $a_1 \cdot a_2 = {{ k1.N[0][1] }}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *What a Fit Can Reach*.

## Tiếp theo

Khung hình nào bộ theo dõi cũng phải giải một hệ cùng kiểu, với cùng một $A$. Vì vậy nó chuẩn bị $A$ một lần, rồi mỗi khung hình chỉ còn tốn ít công.
