---
title: Hai phép chuyển vị
label_C: "$(AB)^\top$ với các ma trận $A$ và $B$ có $A^\top = {{ At | tex }}$ và $B^\top = {{ Bt | tex }}$, từng phần tử như bạn viết trên giấy"
---
Một thư viện lưu điểm theo hàng chỉ nhân với ma trận đã chuyển vị (transpose), $P\,A^\top$. Vì thế nó lưu $A^\top$, và $A^\top$ là thứ nó đưa cho bạn khi bạn hỏi ánh xạ (map).

## Các ma trận của bạn

Bạn nhận hai ánh xạ của mặt phẳng, với các ma trận $A$ và $B$, ở dạng lưu đó:

$$
A^\top = {{ At | tex }} \qquad B^\top = {{ Bt | tex }}
$$

![Mỗi ma trận lưu, và điều ánh xạ của nó làm với chữ F. Hàng 1 (xanh dương) là nơi ánh xạ đưa $e_1 = (1, 0)$ tới, và hàng 2 (cam) là nơi nó đưa $e_2 = (0, 1)$ tới.{% if flat_brief %} Một ánh xạ có thể ép chữ F gần như dẹt.{% endif %}](figure:stored_maps)

## Nhiệm vụ

Tích $AB$ là ma trận của ánh xạ "trước $B$, rồi $A$": $(AB)x = A(Bx)$ với mọi vectơ $x$. Bạn thấy được điều này ở các cột: cột $j$ của $AB$ là $A$ nhân với cột $j$ của $B$, tức là nơi $B$ đưa $e_j$ tới. Bạn không được đổi chỗ hai thừa số: $BA$ là "trước $A$, rồi $B$", nói chung là một ánh xạ khác.

Hãy tính dạng mà thư viện lưu ánh xạ "trước $B$, rồi $A$":

$$
(AB)^\top
$$

## Cần nộp

$(AB)^\top$, hai hàng, mỗi hàng hai ô, từng phần tử như bạn viết trên giấy.

<!-- hints -->
Một phần tử của $(AB)^\top$: hàng nào gặp cột nào?

<!-- hint -->
Các hàng của $A$ nằm ở đâu trong $A^\top$? Còn các cột của $B$ trong $B^\top$?
<!-- /hints -->

## Ghi chú

Có một đường dài: bỏ hai phép chuyển vị, nhân, rồi chuyển vị kết quả. Một tích của hai ma trận ở trên, giữ nguyên như khi được cho, cũng ra đúng đáp án đó. Hãy tìm xem đó là tích nào, và vì sao.
