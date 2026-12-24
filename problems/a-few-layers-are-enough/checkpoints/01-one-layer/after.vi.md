## Sáu con số cho chín điểm ảnh

![Mảnh ảnh của bạn dưới dạng một cột nhân một hàng: ánh sáng của từng hàng (xanh dương) nhân với các sọc (cam).](figure:stripes_split)

Hàng trên cùng của mảnh ảnh (patch) là $c_1\,r^\top$, nên các sọc chính là hàng trên cùng chia cho $c_1 = {{ stripes.top }}$. Mọi hàng khác cũng là những sọc đó, chỉ khác ánh sáng. Hàng 2 bắt đầu bằng ${{ one.first_col[1] }}$, và ${{ one.first_col[1] }}$ chia cho sọc đầu tiên, ${{ one.r[0] }}$, là ánh sáng của nó, ${{ one.c[1] }}$. Hàng 3 cũng làm như vậy:

$$
c = {{ one.c | tex }} \qquad r^\top = \begin{bmatrix} {{ one.r | join(' & ') }} \end{bmatrix}
$$

**Trong một lớp (layer), mọi hàng đều là bội của cùng một hàng, và mọi cột đều là bội của cùng một cột.** Ở đây hàng 2 là ${{ one.c[1] }}\,r^\top$, hàng 3 là ${{ one.c[2] }}\,r^\top$, và cột 2 bằng ${{ one.col_ratio }}$ lần cột 1. Phép khử sẽ chỉ để lại một phần tử trụ (pivot): một lớp là một ma trận có [hạng (rank) 1](concept:rank-nullspace).

Vì thế nó tốn ít chỗ. Sáu con số chứa đủ chín điểm ảnh của bạn, và $m + n$ con số chứa đủ một lớp có $m$ hàng và $n$ cột.

## Lỗi hay gặp

Lỗi hay gặp là lấy nguyên cột đầu tiên và hàng đầu tiên của mảnh ảnh, $({{ one.first_col | join(', ') }})$ và $({{ one.first_row | join(', ') }})$. Cả hai đều quá lớn: cột lớn gấp $r_1 = {{ one.r[0] }}$ lần, hàng lớn gấp $c_1 = {{ one.c[0] }}$ lần. Vì vậy mọi điểm ảnh trong tích của chúng đều lớn gấp $c_1 r_1 = {{ one.corner }}$ lần giá trị đúng.

## Độ lớn nằm ở đâu

Bạn được cho sẵn $c_1$ vì độ lớn của một lớp có thể nằm trong $c$ hoặc trong $r$. Phân tích trị kỳ dị (singular value decomposition) có cách riêng để giải quyết chuyện này. Nó cho cả hai vectơ độ dài 1, và viết độ lớn thành một con số đứng trước:

$$
A = \sigma\,u\,v^\top, \qquad u = \frac{c}{\lVert c \rVert}, \quad v = \frac{r}{\lVert r \rVert}, \quad \sigma = \lVert c \rVert\,\lVert r \rVert = \sqrt{ {{ one.cc }} } \cdot \sqrt{ {{ one.rr }} } = {{ one.sigma }}
$$

Số $\sigma$ này là trị kỳ dị (singular value) duy nhất khác 0 của mảnh ảnh. Nó là độ mạnh của lớp.

## Tiếp theo

Mảnh ảnh cắt từ một bức ảnh thật không phải là một lớp. Ở bước tiếp theo, bạn tìm lớp nằm gần một mảnh ảnh như vậy nhất.
