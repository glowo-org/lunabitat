## Một tích cho mọi hướng

$$
\text{phương sai dọc theo } d = d^\top C\, d
$$

Với các số của bạn:

$$
d_1^\top C\, d_1 = {{ sh.sum1 }} = {{ sh.var1_big }}
$$

$$
d_2^\top C\, d_2 = {{ sh.sum2 }} = {{ sh.var2_big }}
$$

Hãy kiểm tra số thứ nhất bằng cách dài hơn. Số đo (score) của các điểm của bạn dọc theo $d_1$ là ${{ sh.scores1 }}$, mỗi số chia cho ${{ sh.len1 }}$. Trung bình của bình phương các số đo là

$$
{{ sh.squares1 }} = {{ sh.var1_big }}
$$

![Mỗi điểm đặc trưng được hạ vuông góc xuống đường thẳng dọc theo $d_1$ (trái) và dọc theo $d_2$ (phải). Số đo của một điểm là chỗ nó rơi xuống, tính từ trung bình (xanh lá).](figure:dropped)

## Vì sao

Viết mọi số đo thành một cột. Cột đó là $Xd$: mỗi hàng của $X$ nhân với $d$. Các hàng của $X$ có tổng bằng 0, nên các số đo có trung bình bằng 0, và phương sai (variance) của chúng là trung bình của bình phương các số đo:

$$
\frac{1}{N}\,(Xd) \cdot (Xd) = \frac{1}{N}\, d^\top X^\top X\, d = d^\top C\, d
$$

Chuyển vị (transpose) của tích $Xd$ là $d^\top X^\top$, như trong *Points as Rows*.

Vậy $C$ cho biết đám điểm trải rộng bao nhiêu dọc theo mọi hướng, và bạn không cần đến các điểm nữa.

## Hiệp phương sai được tính hai lần

Nhân ra, $d^\top C\, d$ là một dạng toàn phương (quadratic form) của hai phần tử của $d$, như trong *Bowl, Trough or Saddle*:

$$
d^\top \begin{bmatrix} a & b \\ b & c \end{bmatrix} d = a\,d_x^2 + 2b\,d_x d_y + c\,d_y^2
$$

Lỗi hay gặp là chỉ dùng hai phương sai trên đường chéo mà quên số hạng chéo (cross term), số hạng chứa hiệp phương sai (covariance). Với $d_1$ của bạn, riêng đường chéo cho ${{ sh.diag1 }}$. Số hạng chéo {% if sh.cross1_less %}bớt đi ${{ sh.cross1 }}${% else %}thêm vào ${{ sh.cross1 }}${% endif %}, và chỉ mình nó biết rằng đám điểm của bạn nằm nghiêng.

## Tiếp theo

Phương sai thay đổi theo hướng. Dọc theo hướng nào thì nó lớn nhất, và ở đó nó lớn bao nhiêu?
