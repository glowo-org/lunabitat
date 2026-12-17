## Kết quả cho thấy điều gì

$$
W = (AB)^\top = B^\top A^\top = {{ show.Bt | tex }} {{ show.At | tex }} = {{ show.W | tex }}
$$

Một hàng của bảng là một điểm nằm ngang, $p^\top$. $B$ trước, rồi $A$ đưa $p$ tới $ABp$. Đặt cột đó nằm ngang, bạn được

$$
(ABp)^\top = p^\top B^\top A^\top
$$

Vậy bảng được nhân bên phải với chuyển vị (transpose) của $AB$. Phép chuyển vị đảo ngược thứ tự của một tích, nên $B^\top$ đứng sát bảng. Bước tác động trước vẫn đứng sát các điểm, chỉ là giờ ở bên phải chúng.

![Mảnh ảnh trước (nét đứt) và sau `P @ W` (màu tím). Con số ở mỗi góc màu tím là số thứ tự hàng của nó trong `P_new`: góc $i$ của bảng rơi vào đó. Màu đỏ, nét đứt: mảnh ảnh sau khi làm $A$ trước, rồi $B$.](figure:rows_move)

Hàng đầu tiên của bảng là góc $Q$. Hàng đầu tiên của `P @ W` là $\left({{ show.ABq | join(', ') }}\right)$: điểm $ABQ$, nằm ngang.

Hai ma trận khác trông có vẻ đúng nhưng sai. $A^\top B^\top$ giữ các chuyển vị theo thứ tự của các chữ cái. Nó là chuyển vị của $M$ mà bạn tìm ở checkpoint 3, và nó đưa bảng qua $A$ trước, rồi $B$: mảnh ảnh màu đỏ. Bản thân $AB$, không chuyển vị, cũng khớp kích thước, nhưng nó đưa mọi hàng qua một ánh xạ khác.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Points as Rows*.

<!-- page -->

## Hai bước, bốn câu hỏi

Bạn đã trả lời bốn câu hỏi về hai bước của một quy trình.

- Checkpoint 1 đọc một ma trận từ các điểm mà nó di chuyển. Các cột của nó là nơi $e_1$ và $e_2$ rơi tới, và mọi điểm khác đi theo chúng.
- Checkpoint 2 hỏi cùng điều đó về một ánh xạ được mô tả bằng lời: $e_1$ và $e_2$ đi đâu? Hướng của $y$ là một phần của đáp án.
- Checkpoint 3 gộp hai bước thành một tích, với bước đầu tiên đứng sát điểm.
- Checkpoint 4 chạy chúng theo thứ tự ngược lại trên một bảng các điểm. Ở đó tích đứng ở phía bên kia của các điểm, và được chuyển vị.

Mã tăng cường dữ liệu làm cả bốn việc này ở mỗi bước huấn luyện. Nó chọn ngẫu nhiên một phép quay, một phép lật hay một phép trượt, rồi dựng ma trận cho từng phép. Nó nhân chúng thành một ma trận, theo đúng thứ tự đã chọn, để bức ảnh chỉ cần lấy mẫu lại (resample) một lần. Và nó di chuyển các nhãn cùng với bức ảnh: các điểm mốc (keypoint) và góc của các hộp bao, lưu thành hàng, đi qua `points @ M.T`.

## Đã xong khối này

Khi vượt qua bài kiểm tra này, bạn đã xong khối *Matrices as linear maps*.

Khối tiếp theo là *Linear systems, inverses and determinants*, và nó bắt đầu bằng *Three Matches, One Affine Map*. Bài đó đưa checkpoint 1 của bài kiểm tra này đi thêm một bước. Ở đây, hai điểm và ảnh của chúng cho một ánh xạ không có phép tịnh tiến, và bạn chỉ cần giải hai tổ hợp nhỏ. Ở đó, ba cặp điểm khớp nhau xác định một ánh xạ có phép tịnh tiến, và bạn tìm nó bằng cách giải một hệ phương trình bằng phép khử.
