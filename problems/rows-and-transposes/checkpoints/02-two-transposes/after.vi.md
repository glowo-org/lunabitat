## Thứ tự bị đảo ngược

$$
(AB)^\top = B^\top A^\top = {{ Bt | tex }} {{ At | tex }} = {{ C | tex }}
$$

Chuyển vị (transpose) của một tích là tích của các chuyển vị **theo thứ tự ngược lại**.

## Vì sao: đi theo một bảng

Lấy một bảng $P$ bất kỳ, mỗi hàng một điểm. Đưa nó qua $B$, rồi đưa kết quả qua $A$. Mỗi ánh xạ nhân vào bên phải, ở dạng chuyển vị, và trong một tích bạn được dời dấu ngoặc:

$$
(P\,B^\top)\,A^\top = P\,(B^\top A^\top)
$$

Nhưng hai bước gộp lại là một ánh xạ duy nhất $AB$, và nó đưa bảng tới $P\,(AB)^\top$. Cả hai đều đúng với mọi bảng $P$, nên $(AB)^\top = B^\top A^\top$. Một hàng gặp các ánh xạ của nó từ trái sang phải: $B$ đến trước, nên $B^\top$ đứng cạnh $P$.

## Theo đúng thứ tự được cho

$$
A^\top B^\top = {{ At | tex }} {{ Bt | tex }} = {{ C_swapped | tex }}
$$

Đây là $(BA)^\top$: hai ánh xạ chạy sai thứ tự. Khi $A$ và $B$ không vuông, kích thước thường không khớp, và bạn nhận ra ngay. Với các ma trận vuông, như của bạn, cả hai tích đều tồn tại và không có gì cảnh báo bạn.

## Tiếp theo

Đến giờ phép chuyển vị được dùng để đưa các bảng điểm qua ánh xạ. Nó còn một việc thứ hai, bên trong một tích vô hướng (dot product).
