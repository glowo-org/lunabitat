---
title: Bị quay đi hay chỉ bị kéo giãn
label_Au: "$Au$ với $A = {{ A | tex }}$ và $u = {{ u | tex }}$: hai phần tử của nó, toạ độ thứ nhất ở ô trên"
label_Aw: "$Aw$ với $w = {{ w | tex }}$: hai phần tử của nó, toạ độ thứ nhất ở ô trên"
label_lam: "Hệ số $\lambda$ của mũi tên giữ nguyên hướng: số thoả $Au = \lambda\,u$ hoặc $Aw = \lambda\,w$, kèm dấu của nó"
---
Trước khi đi tìm những hướng được giữ nguyên, bạn cần nhận ra được một hướng như vậy khi gặp nó.

Một mũi tên $v$, khác vectơ không, **giữ nguyên hướng** qua ánh xạ (map) $A$ khi $Av$ là một bội của $v$:

$$
Av = \lambda\,v
$$

Một $v$ như vậy được gọi là **vectơ riêng (eigenvector)** của $A$. Số $\lambda$ là **trị riêng (eigenvalue)** của nó: hệ số mà $A$ nhân vào $v$ khi kéo giãn nó. Hệ số này có thể âm. Khi đó $Av$ chỉ theo chiều ngược lại, nhưng vẫn nằm trên đường thẳng của $v$.

Ánh xạ trong hình mở đầu là $E = \begin{bmatrix} 2 & 1 \\[0.3em] \tfrac12 & \tfrac32 \end{bmatrix}$. Nó đưa $(2, 1)$ tới $(5, \tfrac52)$, tức là $\tfrac52 \cdot (2, 1)$: đây là một vectơ riêng, với trị riêng $\tfrac52$. Nó đưa $(2, 0)$ tới $(4, 1)$, không phải là bội của $(2, 0)$: mũi tên đó bị quay đi.

## Phép biến dạng của bạn

Một bộ theo dõi (tracker) báo phép biến dạng (warp) của một mảnh ảnh (patch) giữa hai khung hình:

$$
A = {{ A | tex }}
$$

Bạn vẽ hai mũi tên lên mảnh ảnh ở khung hình thứ nhất:

$$
u = {{ u | tex }} \qquad w = {{ w | tex }}
$$

![Hai mũi tên của bạn ở khung hình thứ nhất.](figure:your_arrows)

Một trong hai mũi tên giữ nguyên hướng qua $A$. Mũi tên kia bị quay đi.

## Nhiệm vụ

1. Tính $Au$ và $Aw$, hai mũi tên đó ở khung hình thứ hai.
2. Cho biết hệ số $\lambda$ của mũi tên giữ nguyên hướng.

## Cần nộp

- $Au$ và $Aw$: mỗi vectơ hai phần tử, toạ độ thứ nhất ở ô trên.
- $\lambda$: một số, kèm dấu của nó.

Cả ba đáp án đều gồm các số nguyên và phải chính xác.
