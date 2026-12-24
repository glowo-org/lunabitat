## $L$ ghi lại các bước khử

![$L$ nhân $U$ bằng $K$. Các hệ số nhân (cam) nằm trong $L$ ở đúng chỗ mà $U$ có số 0 do chúng tạo ra; các phần tử trụ của $U$ có màu xanh dương.](figure:lu_product)

Mỗi số nằm dưới đường chéo của $L$ là một **hệ số nhân** (multiplier), đặt ở đúng chỗ của phần tử mà nó đã khử: ${{ show.l21 }}$ và ${{ show.l31 }}$ khử cột thứ nhất, ${{ show.l32 }}$ khử cột thứ hai. Vậy nhìn vào $L$ là biết những bước nào đã biến $K$ thành $U$.

Vế phải cũng đi qua đúng các bước đó. Khi ấy hàng cuối của $U$ chỉ còn một ẩn, và từ đó bạn giải ngược lên trên:

$$
{{ rhs | tex }} \;\longrightarrow\; {{ show.z | tex }} \qquad { {{ show.last }} } \qquad \begin{bmatrix} {{ show.names | join(" \\\\ ") }} \end{bmatrix} = {{ show.row | tex }}
$$

Vậy phép biến dạng đưa $(x, y)$ tới một điểm có ${{ "x'" if which == "x" else "y'" }} = {{ show.formula }}$. Không **phần tử trụ** (pivot) nào của $U$ bằng 0, nên đây là hàng duy nhất phù hợp với cả ba cặp điểm khớp.

Lỗi hay gặp ở đây là sai dấu của hệ số nhân. Nó cho biết bạn **trừ đi** bao nhiêu lần một hàng. Nếu bạn đã cộng ${{ show.l21[1:] if show.l21.startswith('-') else '-' ~ show.l21 }}$ lần hàng 1 vào hàng 2, thì hệ số nhân là ${{ show.l21 }}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Three Matches, One Affine Map*.

## Tiếp theo

Toàn bộ phép biến dạng, và nó làm gì với một diện tích.
