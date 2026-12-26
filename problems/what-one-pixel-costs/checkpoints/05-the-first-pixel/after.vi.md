## Hẹp lại và rộng ra

Sau quãng trượt $x$ điểm ảnh, phần giao rộng $w - x$, còn phần hợp rộng $w + x$. Cả hai cao bằng nhau, nên chiều cao được giản ước:

$$
\text{IoU} = 100 \cdot \frac{w - x}{w + x}
$$

![Vẫn quãng trượt đó. Phần giao (xanh lá) hẹp lại, và phần hợp (tím) rộng ra.](figure:narrower_and_wider)

Tử số $w - x$ có độ dốc (slope) $-1$, và mẫu số $w + x$ có độ dốc 1. Tại $x = 0$, cả hai đều bằng $w$. Thay vào quy tắc thương (quotient rule):

$$
100 \cdot \left(\frac{-1}{w} - \frac{w \cdot 1}{w^2}\right) = -\frac{100}{w} - \frac{100}{w} = -\frac{200}{w}
$$

Vậy tử số làm mất $\frac{100}{w}$ điểm trên mỗi điểm ảnh, và mẫu số cũng vậy. Với hộp (box) của bạn:

$$
\frac{200}{w} = {{ show.c }} \quad\Longrightarrow\quad w = {{ show.w1 }}
$$

## Rẻ với hộp lớn, đắt với hộp nhỏ

Trên một hộp rộng 200 điểm ảnh, điểm ảnh đầu tiên làm mất khoảng 1 điểm. Trên một hộp rộng 20 điểm ảnh, nó làm mất gần 10 điểm. Cùng một sai lệch nhỏ thì rẻ với vật (object) lớn và đắt với vật nhỏ.

## Chỉ tính tử số

Lỗi hay gặp là chỉ tính tử số, $\frac{100}{w}$. Khi đó hộp của bạn sẽ rộng ${{ show.half }}$ điểm ảnh, bằng một nửa bề rộng thật. Nhưng trong khi phần giao hẹp lại thì phần hợp rộng ra, và điều đó cũng làm mất đúng bằng chừng đó.

## Tiếp theo

Một công thức dài là vài công thức đơn giản ghép lại với nhau, và độ dốc của nó cũng được ghép từ độ dốc của chúng. *Sure and Wrong* là bài nên luyện tiếp. Ở đó, các công thức đơn giản là $e^x$ và logarit.
