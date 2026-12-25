## Chỉ có góc là quan trọng

Với các máy ảnh có độ phóng (zoom) bằng 1, hãy lấy các trị kỳ dị (singular value) từ $A A^\top$. Ngoài các số 1, nó chỉ chứa tích vô hướng (dot product) $c$ của hai hàng:

$$
A A^\top = \begin{bmatrix} 1 & c \\ c & 1 \end{bmatrix}, \qquad \sigma_1^2 = 1 + \lvert c \rvert, \qquad \sigma_2^2 = 1 - \lvert c \rvert
$$

Cặp rộng của bạn có $\lvert c \rvert = {{ k2.wide.c }}$, và cặp hẹp có $\lvert c \rvert = {{ k2.narrow.c }}$:

$$
\kappa(A_{\text{wide}}) = \sqrt{\frac{1 + \lvert c \rvert}{1 - \lvert c \rvert}} = \sqrt{\frac{ {{ k2.wide.plus }} }{ {{ k2.wide.minus }} }} = {{ k2.wide.kappa }}, \qquad \kappa(A_{\text{narrow}}) = \sqrt{\frac{ {{ k2.narrow.plus }} }{ {{ k2.narrow.minus }} }} = {{ k2.narrow.kappa }}
$$

Với các vectơ đơn vị (unit vector), $\lvert c \rvert$ là cosin của góc $\theta$ giữa hai đường ngắm (line of sight), và căn bậc hai ở trên trở thành

$$
\kappa = \frac{1}{\tan(\theta / 2)}
$$

Ở góc ${{ k2.wide.angle }}°$, nó bằng ${{ k2.wide.kappa_plain }}$, và ở góc ${{ k2.narrow.angle }}°$, nó bằng ${{ k2.narrow.kappa_plain }}$. Ở góc vuông, nó bằng 1, và không ma trận nào có số điều kiện (condition number) nhỏ hơn thế. Khi hai đường ngắm khép lại gần nhau, nó tăng lên không giới hạn.

![Giả sử mỗi số đọc có thể lệch tới ${{ k2.eps }}$, theo cả hai phía. Khi đó điểm nằm trong một dải quanh mỗi đường ngắm, và trong hình thoi (tím) nơi hai dải cắt nhau. Hai hình có cùng tỉ lệ. Đỏ: nơi điểm bị dời tới, khi máy ảnh thứ hai của mỗi cặp có sai số ${{ k2.eps }}$ của bạn.](figure:diamonds)

Hình thoi của cặp hẹp dài và mỏng, và nó dài theo hướng mà cả hai máy ảnh cùng nhìn. Theo hướng cắt ngang các đường ngắm, hai máy ảnh cho biết khá chắc chắn điểm nằm ở đâu. Còn điểm ở cách xa bao nhiêu thì chúng hầu như không biết.

## Một số đọc sai

$$
\delta X = A_{\text{narrow}}^{-1} \begin{bmatrix} 0 \\ {{ k2.eps }} \end{bmatrix} = {{ k2.dX | tex }}, \qquad \lVert \delta X \rVert = \frac{ {{ k2.eps }} }{\lvert \det A_{\text{narrow}} \rvert} = {{ k2.move }}
$$

Số đọc (reading) của máy ảnh 1 vẫn như cũ, nên điểm trượt dọc theo đường ngắm của máy ảnh 1. Với các vectơ đơn vị, định thức (determinant) bằng $\sin\theta$ nếu bỏ qua dấu: góc càng hẹp, điểm trượt càng xa. (Ở đây định thức lại cho biết một điều có ích, vì mọi độ phóng đều cố định bằng 1.) Cũng sai số đó ở máy ảnh 2 chỉ làm điểm của cặp rộng dời đi ${{ k2.move_wide }}$.

Hai máy ảnh đặt cạnh nhau nhìn một điểm ở xa theo một góc hẹp như vậy. Đó là lý do *Depth from Two Cameras* tìm độ sâu (depth) của những vật ở xa rất kém, và vì sao đặt hai máy ảnh xa nhau hơn thì tốt hơn.

## Ở đây $\kappa$ cho biết điều gì

Một sai số có độ dài ${{ k2.eps }}$ làm điểm của cặp hẹp dời đi ít nhất là ${{ k2.eps }} / \sigma_1 \approx {{ k2.least }}$, và nhiều nhất là ${{ k2.eps }} / \sigma_2 \approx {{ k2.most }}$. Mức nhiều nhất gấp $\kappa = {{ k2.narrow.kappa }}$ lần mức ít nhất. Sai số của bạn chỉ nằm ở một máy ảnh, và nó làm điểm dời đi một khoảng ở giữa hai mức đó: ${{ k2.move }}$.

Vậy $\kappa$ nhân với sai số, ${{ k2.narrow.kappa }} \cdot {{ k2.eps }} = {{ k2.times }}$, không phải là khoảng mà điểm dời đi. Muốn biết khoảng đó, hãy giải hệ với chính sai số, như bạn đã làm.

## Tiếp theo

Cặp hẹp thì không sửa được: hai máy ảnh đó thật sự cho biết rất ít về độ sâu. Nhưng đôi khi, một số điều kiện lớn chỉ đến từ cách viết các con số. Khi đó ta có thể loại bỏ nó.
