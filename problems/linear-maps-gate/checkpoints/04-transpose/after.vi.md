## Khi các điểm là hàng, ma trận phải chuyển vị

$$
W = (AB)^\top = B^\top A^\top = {{ show.Bt | tex }} {{ show.At | tex }} = {{ show.W | tex }}
$$

Hai bước này, $B$ trước rồi $A$, đưa điểm $p$ tới $ABp$. Trong bảng, điểm đó là một hàng, nên hãy **chuyển vị** (transpose) nó. Phép chuyển vị đảo ngược thứ tự của tích:

$$
(ABp)^\top = p^\top B^\top A^\top
$$

Giờ các ma trận đứng bên phải điểm, và $B$, bước tác động trước, vẫn đứng sát điểm.

![Mảnh ảnh của bạn trước (nét đứt) và sau `P @ W` (màu tím). Con số ở mỗi góc màu tím là số thứ tự hàng của góc đó trong `P_new`.](figure:rows_move)

Hàng đầu tiên của bảng là góc $Q$. Hàng đầu tiên của `P @ W` là $\left({{ show.ABq | join(', ') }}\right)$, và đó chính là điểm $ABQ$.

Lỗi hay gặp ở đây là quên chuyển vị. `P @ (A @ B)` cũng chạy được, vì kích thước vẫn khớp, nhưng nó đưa mỗi điểm $p$ tới $(AB)^\top p$ chứ không phải tới $ABp$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Points as Rows*.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Matrices as linear maps*.

Khối tiếp theo là *Linear systems, inverses and determinants*, bắt đầu với bài *Three Matches, One Affine Map*. Bài đó đi xa hơn checkpoint 1 của bài kiểm tra này một bước. Ở đây, hai điểm và nơi chúng rơi tới cho bạn một ánh xạ không có phép tịnh tiến. Ở bài đó, ba điểm và nơi chúng rơi tới xác định một ánh xạ có cả phép tịnh tiến, và bạn tìm nó bằng cách giải một hệ phương trình theo **phép khử** (elimination).
