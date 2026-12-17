## Kết quả cho thấy gì

![$L$ nhân $U$ bằng $K$. Các hệ số nhân (màu cam) nằm trong $L$ đúng ở chỗ mà $U$ có các số 0 do chúng tạo ra; các phần tử trụ của $U$ màu xanh dương.](figure:lu_product)

Hãy nhìn phần của $L$ nằm dưới đường chéo. Nó giữ ba hệ số nhân (multiplier), mỗi hệ số ở đúng vị trí của phần tử mà nó đã khử: ${{ show.l21 }}$ và ${{ show.l31 }}$ khử cột thứ nhất, ${{ show.l32 }}$ khử cột thứ hai. Nhân $L$ với $U$, bạn lấy lại được $K$. Ví dụ, hàng 2 của $K$ bằng ${{ show.l21 }}$ lần hàng 1 của $U$, cộng với hàng 2 của $U$. Nếu đổi dấu các hệ số nhân, tích đó không còn là $K$ nữa.

Vế phải đi qua đúng ba bước như ma trận: ${{ rhs | tex }}$ trở thành ${{ show.z | tex }}$. Khi đó hàng cuối của $U$ chỉ còn một ẩn, ${{ show.last }}$, và phép thế ngược (back substitution) đi lên từ đó:

$$
\begin{bmatrix} {{ show.names | join(" \\\\ ") }} \end{bmatrix} = {{ show.row | tex }}
$$

Vậy phép biến dạng đưa $(x, y)$ tới một điểm có ${{ "x'" if which == "x" else "y'" }} = {{ show.formula }}$.

![Các điểm nguồn, và các đường thẳng trên đó ${{ "x'" if which == "x" else "y'" }} = {{ show.formula }}$ nhận giá trị của một cặp điểm khớp. Mỗi điểm nằm trên đường của chính cặp của nó.](figure:row_levels)

Trong hình, mọi điểm trên cùng một đường màu xám có cùng một ${{ "x'" if which == "x" else "y'" }}$. Hàng này khớp với cả ba cặp điểm: mỗi điểm nguồn nằm trên đường mang giá trị mà cặp của nó cho.

Đề bài không hỏi $U$, nhưng hàng này được tính ra từ nó. Các phần tử trụ của $U$ là ${{ show.pivots | join("$, $") }}$. Không phần tử nào bằng 0, nên đây là hàng duy nhất khớp với ba cặp điểm. Checkpoint cuối sẽ quay lại chuyện gì xảy ra khi một phần tử trụ bằng 0.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Three Matches, One Affine Map*.

## Tiếp theo

Toàn bộ phép biến dạng, và nó làm gì với một diện tích.
