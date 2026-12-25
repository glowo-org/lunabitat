---
title: Ma trận của n bước
label_Sn: "Ma trận $S^{ {{ st.n }} }$ với $S = {{ st.S | tex }}$: từng phần tử như bạn viết trên giấy; mỗi ô có thể là một biểu thức, chẳng hạn 5*(3/7)^6 + 2/3*(1/9)^6"
---
Ở checkpoint 1, bạn đi theo một trạng thái. Một chương trình phải xử lý nhiều vật thì cần nhiều hơn thế: một ma trận nhảy thẳng tới $n$ khung hình sau, với bất kỳ trạng thái nào. Ma trận đó là $A^n$, và các vectơ riêng (eigenvector) cho bạn nó mà không cần $n$ phép nhân.

## Một máy ảnh tự xoay theo vật

Một máy ảnh gắn trên động cơ giữ cho vật luôn ở giữa khung hình. Trạng thái (state) ở đây cũng là một cột gồm hai số: ở trên là **độ lệch (offset)** $e$ của vật so với điểm giữa, tính bằng điểm ảnh, và ở dưới là vận tốc $w$ của độ lệch đó, tính bằng điểm ảnh trên mỗi khung hình.

Ở mỗi khung hình, độ lệch được cộng thêm vận tốc, và động cơ kéo vật trở về phía điểm giữa. Lực kéo bằng $k$ lần độ lệch, còn vận tốc cũ giảm đi theo hệ số $d$:

$$
\begin{bmatrix} e \\ w \end{bmatrix} \ \longmapsto\ \begin{bmatrix} e + w \\ d\,w - k\,e \end{bmatrix} = S \begin{bmatrix} e \\ w \end{bmatrix} \qquad S = \begin{bmatrix} 1 & 1 \\ -k & d \end{bmatrix}
$$

## Máy ảnh của bạn

Máy ảnh của bạn có $k = {{ st.k }}$ và $d = {{ st.d }}$:

$$
S = {{ st.S | tex }}
$$

![Một vật ban đầu đứng yên, cách điểm giữa {{ st.start }} điểm ảnh về bên phải, và chỗ của nó trong ba khung hình tiếp theo với máy ảnh của bạn.](figure:steering)

## Nhiệm vụ

Tìm $S^{ {{ st.n }} }$, ma trận đưa trạng thái của máy ảnh ở một khung hình bất kỳ tới trạng thái của nó {{ st.n }} khung hình sau.

## Cần nộp

$S^{ {{ st.n }} }$: hai hàng, mỗi hàng hai ô. Các phần tử của nó có mẫu số lớn, nên hãy gõ chúng dưới dạng biểu thức, chẳng hạn `5*(3/7)^6 + 2/3*(1/9)^6`. Chúng phải chính xác.

<!-- hints -->
Trong cơ sở các vectơ riêng, $S$ thành ma trận gì?

<!-- hint -->
Các cột của $S^n$: $(1, 0)$ và $(0, 1)$ đi tới đâu?
<!-- /hints -->
