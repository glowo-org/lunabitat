---
title: Một mảnh ảnh trong một cơ sở khác
label_c: "Toạ độ của mảnh ảnh $x = {{ patch.x | tex }}$ trong cơ sở $h_1 = \tfrac12\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, $h_2 = \tfrac12\begin{bmatrix} 1 & -1 \\ 1 & -1 \end{bmatrix}$, $h_3 = \tfrac12\begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$, $h_4 = \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$: $c_1$ ở ô trên cùng, rồi $c_2$, $c_3$, và $c_4$ ở ô dưới cùng"
label_rebuilt: "Mảnh ảnh dựng chỉ từ hai toạ độ có độ lớn lớn nhất, hai toạ độ kia đặt bằng không: bốn điểm ảnh của nó, đặt như trong mảnh ảnh"
label_error: "Độ dài của hiệu giữa $x$ và mảnh ảnh đó (căn bậc hai của tổng bốn bình phương hiệu các điểm ảnh): chính xác, viết như sqrt(7)"
---
## Bốn mẫu

Hãy tạm rời các máy ảnh, và lấy một mảnh ảnh (patch): hai hàng, mỗi hàng hai điểm ảnh. Nó là bốn con số, nên nó là một vectơ có bốn phần tử được viết thành hình vuông, giống những bức ảnh nhỏ của *A Grid of Your Own*. Bạn cộng hai mảnh ảnh theo từng điểm ảnh. Tích vô hướng của chúng cũng lấy theo từng điểm ảnh: nhân hai điểm ảnh trên bên trái với nhau, hai điểm ảnh trên bên phải với nhau, và cứ thế, rồi cộng bốn tích lại.

Cách thông thường để mô tả một mảnh ảnh là từng điểm ảnh một. Đây là một cơ sở khác cho cùng những mảnh ảnh đó, gồm bốn mẫu:

![Bốn mẫu. Mỗi phần tử là $\tfrac12$ hoặc $-\tfrac12$; ô sáng là dương và ô tối là âm.](figure:four_patterns)

Hãy kiểm tra hai điều trên chúng.

Mỗi mẫu có độ dài 1: bốn phần tử của nó là $\pm\tfrac12$, nên tổng các bình phương là $4 \cdot \tfrac14 = 1$.

Hai mẫu bất kỳ vuông góc với nhau. Ví dụ $h_1 \cdot h_2 = \tfrac14 - \tfrac14 + \tfrac14 - \tfrac14 = 0$: hai mẫu cùng dấu ở hai điểm ảnh và khác dấu ở hai điểm ảnh còn lại. Mọi cặp khác cũng vậy.

Vậy bốn mẫu là một **cơ sở trực chuẩn (orthonormal basis)** của không gian các mảnh ảnh.

## Toạ độ mà không cần giải

Toạ độ của một mảnh ảnh $x$ trong cơ sở này là bốn số thoả mãn

$$
x = c_1\,h_1 + c_2\,h_2 + c_3\,h_3 + c_4\,h_4
$$

Trong *A Grid of Your Own*, một công thức như thế có nghĩa là một hệ phương trình, và phép khử. Ở đây, hãy lấy tích vô hướng của cả hai vế với $h_2$. Ở vế phải, ba trong bốn số hạng biến mất, vì $h_2$ vuông góc với các mẫu kia. Và $h_2 \cdot h_2 = 1$. Thứ còn lại là

$$
h_2 \cdot x = c_2
$$

Với mỗi mẫu đều như vậy. **Trong một cơ sở trực chuẩn, mỗi toạ độ là một tích vô hướng với vectơ cơ sở của nó.** Đây chính là lối tắt đã không dùng được trên cái bảng nghiêng.

Ví dụ, lấy mảnh ảnh có hàng trên $9,\ 3$ và hàng dưới $4,\ 2$:

$$
\begin{aligned} c_1 &= \tfrac12\,(9 + 3 + 4 + 2) = 9 \\ c_2 &= \tfrac12\,(9 - 3 + 4 - 2) = 4 \\ c_3 &= \tfrac12\,(9 + 3 - 4 - 2) = 3 \\ c_4 &= \tfrac12\,(9 - 3 - 4 + 2) = 2 \end{aligned}
$$

![Mảnh ảnh ví dụ dưới dạng công thức pha trộn của nó: 9 phần mẫu phẳng, 4 phần mẫu trái–phải, 3 phần mẫu trên–dưới và 2 phần mẫu bàn cờ. Cộng bốn hình vuông theo từng điểm ảnh và bạn được mảnh ảnh.](figure:example_recipe)

Mỗi toạ độ nói lên một điều về mảnh ảnh. $c_1$ là độ sáng chung của nó: gấp đôi trung bình của bốn điểm ảnh. $c_2$ so sánh cột trái với cột phải, $c_3$ so sánh hàng trên với hàng dưới, và $c_4$ so sánh đường chéo này với đường chéo kia.

<!-- page -->

## Giữ lại ít hơn

Bốn toạ độ chứa cùng lượng thông tin như bốn điểm ảnh. Lý do để đổi cơ sở là các toạ độ không quan trọng như nhau. Trong một mảnh ảnh của một bức ảnh thật, một vài toạ độ lớn và các toạ độ còn lại gần bằng không. Vì thế một chương trình có thể chỉ lưu những toạ độ lớn, rồi dựng mảnh ảnh từ chúng. JPEG làm điều này với các mảnh tám nhân tám điểm ảnh và 64 mẫu, và các mẫu của nó cũng là một cơ sở trực chuẩn.

Trên đường đi, một chút thông tin bị mất. Một thước đo công bằng cho phần mất là độ dài của hiệu giữa mảnh ảnh thật và mảnh ảnh được dựng lại.

## Mảnh ảnh của bạn

$$
x = {{ patch.x | tex }}
$$

![Mảnh ảnh của bạn. Số càng lớn thì điểm ảnh càng sáng.](figure:your_patch)

## Nhiệm vụ

1. Tìm các toạ độ $c_1$, $c_2$, $c_3$, $c_4$ của mảnh ảnh của bạn trong cơ sở gồm bốn mẫu.
2. Giữ lại hai toạ độ có độ lớn lớn nhất, đặt hai toạ độ kia bằng không, và dựng mảnh ảnh mà chúng cho. Độ lớn của một toạ độ là giá trị tuyệt đối của nó: $-5$ có độ lớn lớn hơn $3$.
3. Lấy hiệu giữa mảnh ảnh của bạn và mảnh ảnh ở phần 2, theo từng điểm ảnh, và tìm độ dài của nó: căn bậc hai của tổng bốn bình phương.

## Cần nộp

- Các toạ độ: $c_1$ ở ô trên cùng, rồi $c_2$, $c_3$, và $c_4$ ở ô dưới cùng.
- Mảnh ảnh ở phần 2: bốn điểm ảnh của nó, đặt như trong mảnh ảnh của bạn. Một điểm ảnh có thể ra một nửa: gõ nó như `2.5` hoặc `5/2`.
- Độ dài: chính xác, là một số nguyên hoặc viết như `sqrt(7)`.

## Ghi chú

Hãy tính độ dài ở phần 3 từ bốn điểm ảnh một lần. Rồi hãy nhìn vào hai toạ độ mà bạn đã đặt bằng không.
