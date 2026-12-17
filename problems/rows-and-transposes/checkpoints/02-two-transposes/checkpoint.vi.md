---
title: Hai phép chuyển vị
label_C: "$(AB)^\top$ với các ma trận $A$ và $B$ có $A^\top = {{ At | tex }}$ và $B^\top = {{ Bt | tex }}$, từng phần tử như bạn viết trên giấy"
---
Một thư viện lưu điểm theo hàng sẽ nhân bảng điểm với ma trận của ánh xạ ở bên phải, ở dạng chuyển vị: $P\,A^\top$, như ở checkpoint 1. Vì thế nó hầu như không dùng đến chính $A$. Nó lưu $A^\top$, và $A^\top$ là thứ nó đưa cho bạn khi bạn hỏi ánh xạ.

Dạng lưu này dễ đọc. Hàng 1 của $A^\top$ là cột 1 của $A$: nơi ánh xạ đưa $e_1 = (1, 0)$ tới. Hàng 2 là nơi nó đưa $e_2 = (0, 1)$ tới.

## Các ma trận của bạn

Bạn nhận hai ánh xạ (map) của mặt phẳng, với các ma trận $A$ và $B$, ở dạng lưu đó:

$$
A^\top = {{ At | tex }} \qquad B^\top = {{ Bt | tex }}
$$

![Mỗi ma trận lưu đặt cạnh ánh xạ của nó. Hàng 1 (xanh lam) là nơi ánh xạ đưa $e_1$ tới, và hàng 2 (cam) là nơi nó đưa $e_2$ tới. Chữ F cho thấy ánh xạ làm gì với ô vuông đơn vị; chữ có thể bị ép gần như dẹt, nhưng các mũi tên vẫn cho thấy $e_1$ và $e_2$ đi đâu.](figure:stored_maps)

## Nhiệm vụ

Ánh xạ "trước $B$, rồi $A$" có ma trận $AB$, vì $(AB)x = A(Bx)$. Hãy tính dạng mà thư viện lưu nó:

$$
(AB)^\top
$$

## Cần nộp

$(AB)^\top$, hai hàng, mỗi hàng hai ô, từng phần tử như bạn viết trên giấy.

## Ghi chú

Có một đường dài: bỏ hai phép chuyển vị, nhân, rồi chuyển vị kết quả. Cách đó đúng, nhưng nó viết ra ba ma trận mà không ai hỏi. Một tích của hai ma trận ở trên, giữ nguyên như khi được cho, cho cùng đáp án. Hãy tìm xem đó là tích nào, và vì sao.
