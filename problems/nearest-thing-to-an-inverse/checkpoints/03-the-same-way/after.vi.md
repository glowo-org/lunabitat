## Dẫn ngược về ở chỗ có thể, còn lại là 0

$A$ của bạn chỉ có một trị kỳ dị (singular value) khác 0, nên $A^+$ chỉ là một bước dẫn ngược về:

$$
\sigma_1 = {{ k3.sigma }}, \qquad u_1 = {{ k3.u }}, \qquad v_1 = {{ k3.v }}
$$

$$
A^+ = \tfrac{1}{\sigma_1}\, v_1 u_1^\top = {{ k3.front }} {{ k3.vu | tex }} \qquad A^+ b = {{ k3.X | tex }} \qquad d = {{ k3.d | tex }}
$$

Hãy theo các số đọc (reading) của bạn đi qua $\tfrac{1}{\sigma_1}\, v_1\,(u_1^\top b)$. Có hai điều xảy ra với chúng.

**Chỉ giữ lại phần mà các máy ảnh có thể tạo ra.** Các máy ảnh nhìn cùng một hướng, có độ phóng (zoom) theo tỉ lệ ${{ k3.ratio }}$, thì với điểm nào cũng cho ba số đọc theo đúng tỉ lệ đó: một bội của $u_1$. Vì vậy $u_1^\top b$ giữ lại phần của $b$ dọc theo $u_1$. Phần còn lại của $b$ là nhiễu (noise), vuông góc với $u_1$, và nó bị đưa về 0. Đó là bình phương tối thiểu (least squares). Đường xanh lá nét đứt, ${{ k3.line }}$, chứa mọi điểm bình phương tối thiểu.

**Đáp án là một bội của $v_1$.** $v_1$ vuông góc với các đường ngắm (line of sight). Dọc theo các đường này, tức theo hướng $d$, các máy ảnh không thấy gì, và $A^+$ cũng không trả lời gì: trong mọi điểm trên đường xanh lá, bạn nhận được điểm gần gốc toạ độ nhất.

![Ba đường thẳng của bạn (nét mảnh), đường thẳng gồm mọi điểm bình phương tối thiểu (nét đứt), và $A^+ b$, điểm của đường đó gần gốc toạ độ nhất. $d$ chỉ dọc theo các đường ngắm. Vòng tròn đỏ là điểm bình phương tối thiểu có $y = 0$.](figure:shortest_of_the_best)

Vậy một ma trận làm được cả hai việc: bình phương tối thiểu ở chỗ có quá nhiều phương trình, và đáp án ngắn nhất ở chỗ có quá ít. Vòng tròn đỏ lại là thói quen của phép khử (elimination): một điểm bình phương tối thiểu, $({{ k3.Z | join(',\\ ') }})$, nhưng không phải điểm ngắn nhất.

## Lỗi hay gặp

Ở đây không dùng được công thức nào trong hai công thức của các bước trước:

$$
A^\top A = {{ k3.G | tex }} \quad \text{có định thức bằng } 0
$$

và $A A^\top$ cũng vậy. Thay $A = U\,\Sigma\,V^\top$ vào công thức thứ nhất, nó trở thành $V(\Sigma^\top \Sigma)^{-1}\Sigma^\top U^\top = V\,\Sigma^+ U^\top$: cùng một ma trận, miễn là $A^\top A$ có nghịch đảo. SVD không cần điều đó, nên lúc nào cũng dùng được: `np.linalg.pinv` tính $V\,\Sigma^+ U^\top$.

Cửa sổ của một bộ theo dõi luồng quang (optical flow) nằm trên một cạnh (edge) thẳng có một ma trận $A$ như vậy: mọi gradient của nó đều vuông góc với cạnh. Khi đó $A^+ b$ là luồng pháp tuyến (normal flow) của *When the Data Cannot Decide*.

## Tiếp theo

Hiếm khi các máy ảnh nhìn đúng cùng một hướng. Các máy ảnh nhìn gần như cùng một hướng thì hay gặp, và khó xử lý hơn.
