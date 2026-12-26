## Đường thẳng bỏ qua điều gì

Độ dốc của độ dốc (slope) là $L''(w) = {{ five.bend_at }}$. Tại $w = {{ w0 }}$, đường cong có ba con số này:

$$
L = {{ five.value }} \qquad L' = {{ five.slope }} \qquad L'' = {{ five.bend }}
$$

Đường thẳng dùng hai số đầu, còn parabol cộng thêm một số hạng có số thứ ba:

$$
\begin{aligned} \text{đường thẳng:} \quad & {{ five.value }} {{ five.slope_term }} \cdot {{ five.step }} = {{ five.line }} \\[0.4em] \text{parabol:} \quad & {{ five.line }} + \tfrac{1}{2} \cdot {{ five.bend }} \cdot {{ five.step }}^2 = {{ five.par }} \end{aligned}
$$

![Trái: bước của bạn, với mất mát (xanh dương), đường thẳng (cam), parabol (tím) và tầm (xanh lá). Phải: đoạn cuối của bước, phóng to.](figure:line_and_parabola)

Sau bước này, mất mát (loss) thật ra là ${{ five.true }}$. Vậy đường thẳng quá thấp: đường cong uốn lên, và độ dốc phẳng dần trên đường đi xuống. Parabol cũng uốn cong, và nó chỉ sai ${{ five.miss }}$.

Sau một bước $h$, đường thẳng và parabol cách nhau $\frac{1}{2} \cdot {{ five.bend }} \cdot h^2$. Ở cuối tầm (reach), số này bằng ${{ limit }}$:

$$
h = \sqrt{\frac{2 \cdot {{ limit }} }{ {{- five.bend -}} }} {{ five.reach }}
$$

Bước của bạn dài hơn thế, nên với giới hạn này, đường thẳng chưa đủ tốt.

Lỗi hay gặp ở đây là quên một nửa ở trước $L''$. Khi đó parabol cho ${{ five.slip }}$, và số này quá cao.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *How Far a Line Holds*.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Derivatives of one variable*.

Giờ bạn có thể nói một thay đổi nhỏ của một con số ảnh hưởng thế nào đến mọi thứ phụ thuộc vào nó, giá trị nào của nó là tốt nhất, và bạn tin được một đường thẳng đến đâu. Một mạng thật có nhiều trọng số (weight) không bị đóng băng (freeze), và mỗi trọng số có độ dốc riêng của nó. Khối tiếp theo, *Gradients and gradient descent*, gộp tất cả các độ dốc này thành một mũi tên, rồi dùng nó để đi xuống dốc.

Quy tắc chuỗi (chain rule), độ dốc của log-loss và bước đi ngược với độ dốc sẽ trở lại trong *A Hidden Layer by Hand*. Ở đó, bạn tính độ dốc của mất mát theo từng trọng số của một mạng nhỏ, rồi dùng chúng để huấn luyện mạng.

Bài kiểm tra này không yêu cầu viết code. Nếu bạn đã bỏ qua *How Far a Line Holds*, hãy thử nó ngay bây giờ: ở cuối bài đó, bạn viết một hàm ngắn.
