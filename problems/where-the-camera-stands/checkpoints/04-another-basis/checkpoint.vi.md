---
title: Một mảnh ảnh trong một cơ sở khác
label_c: "Toạ độ của mảnh ảnh $x = {{ patch.x | tex }}$ trong cơ sở $h_1 = \tfrac12\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, $h_2 = \tfrac12\begin{bmatrix} 1 & -1 \\ 1 & -1 \end{bmatrix}$, $h_3 = \tfrac12\begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$, $h_4 = \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$: $c_1$ ở ô trên cùng, rồi $c_2$, $c_3$, và $c_4$ ở ô dưới cùng"
label_rebuilt: "Mảnh ảnh dựng chỉ từ hai toạ độ có độ lớn lớn nhất, hai toạ độ kia đặt bằng không: bốn điểm ảnh của nó, đặt như trong mảnh ảnh"
label_error: "Độ dài của hiệu giữa $x$ và mảnh ảnh đó (căn bậc hai của tổng bốn bình phương hiệu các điểm ảnh): chính xác, viết như sqrt(7)"
---
Một mảnh ảnh (patch) gồm hai hàng, mỗi hàng hai điểm ảnh, là một vectơ có bốn phần tử được viết thành hình vuông. Tích vô hướng (dot product) của hai mảnh ảnh được tính theo từng điểm ảnh: nhân hai điểm ảnh ở cùng một chỗ, rồi cộng bốn tích lại.

Thông thường, người ta mô tả một mảnh ảnh bằng từng điểm ảnh một. Đây là một cơ sở khác cho chính những mảnh ảnh đó, gồm bốn mẫu (pattern):

![Bốn mẫu. Mỗi phần tử là $\tfrac12$ hoặc $-\tfrac12$; ô sáng là dương, ô tối là âm.](figure:four_patterns)

Mỗi mẫu có độ dài 1, vì $4 \cdot \tfrac14 = 1$. Hai mẫu bất kỳ vuông góc với nhau: chúng cùng dấu ở hai điểm ảnh và trái dấu ở hai điểm ảnh còn lại, nên tích vô hướng bằng 0. Vậy bốn mẫu là một **cơ sở trực chuẩn (orthonormal basis)**. Toạ độ của một mảnh ảnh $x$ trong cơ sở này là bốn số thoả mãn

$$
x = c_1\,h_1 + c_2\,h_2 + c_3\,h_3 + c_4\,h_4
$$

## Giữ lại ít hơn

Trong một mảnh của ảnh chụp thật, chỉ vài toạ độ là lớn, còn những toạ độ khác gần bằng 0. Vì thế một chương trình có thể chỉ lưu các toạ độ lớn, rồi dựng lại mảnh ảnh từ chúng. JPEG làm như vậy, với các khối tám nhân tám điểm ảnh và 64 mẫu. Phần mất đi là độ dài của hiệu giữa mảnh ảnh thật và mảnh ảnh được dựng lại.

## Mảnh ảnh của bạn

$$
x = {{ patch.x | tex }}
$$

![Mảnh ảnh của bạn. Số càng lớn thì điểm ảnh càng sáng.](figure:your_patch)

## Nhiệm vụ

1. Tìm các toạ độ $c_1$, $c_2$, $c_3$, $c_4$ của mảnh ảnh của bạn trong cơ sở gồm bốn mẫu.
2. Giữ lại hai toạ độ có độ lớn lớn nhất, đặt hai toạ độ kia bằng 0, rồi dựng mảnh ảnh từ chúng. Độ lớn của một toạ độ là giá trị tuyệt đối của nó: $-5$ có độ lớn lớn hơn $3$.
3. Lấy hiệu giữa mảnh ảnh của bạn và mảnh ảnh ở phần 2, theo từng điểm ảnh, rồi tìm độ dài của nó: căn bậc hai của tổng bốn bình phương.

## Cần nộp

- Các toạ độ: $c_1$ ở ô trên cùng, rồi $c_2$, $c_3$, và $c_4$ ở ô dưới cùng.
- Mảnh ảnh ở phần 2: bốn điểm ảnh, đặt như trong mảnh ảnh của bạn. Một điểm ảnh có thể lẻ một nửa: gõ nó như `2.5` hoặc `5/2`.
- Độ dài: chính xác, là một số nguyên hoặc viết như `sqrt(7)`.

<!-- hints -->
Độ dài 1, vuông góc nhau: có lối tắt nào cho $c_1$?
<!-- /hints -->

## Ghi chú

Hãy tính độ dài ở phần 3 từ bốn điểm ảnh một lần, rồi nhìn lại hai toạ độ mà bạn đã đặt bằng 0.
