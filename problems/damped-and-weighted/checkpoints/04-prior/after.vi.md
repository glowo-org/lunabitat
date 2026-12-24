## Tiên nghiệm lấp vào chỗ dữ liệu không nhìn thấy

Đường chéo được cộng $\lambda = {{ k4.lam }}$, và vế phải được cộng $\lambda\,f_0$:

$$
{{ k4.Np | tex }} f = {{ k4.rp | tex }} \qquad f = {{ k4.flow | tex }}
$$

![Cửa sổ trên cạnh của bạn. Đường xanh lá nét đứt chứa các luồng khớp nhất với những điểm ảnh thật. Đoạn thẳng màu xám hạ vuông góc từ tiên nghiệm $f_0$ xuống đường đó, và kết thúc ở vòng tròn rỗng. Luồng của bạn, chấm xanh lá, nằm trên đoạn này.](figure:edge_prior_path)

Hãy tách luồng (flow) của bạn như ở checkpoint 2, với $n = {{ k4.n_pair }}$ vuông góc với cạnh (edge) và ${{ k4.t_pair }}$ dọc theo cạnh.

**Dọc theo cạnh**, chỉ tiên nghiệm (prior) có tiếng nói. Lấy tích vô hướng của ${{ k4.t_pair }}$ với tiên nghiệm, rồi với luồng của bạn:

$$
{{ k4.along_prior_work }} = {{ k4.along_prior }} \qquad {{ k4.along_flow_work }} = {{ k4.along_flow }}
$$

Hai kết quả bằng nhau. Các điểm ảnh thật không nhìn thấy hướng này, nên đáp án ở đây hoàn toàn do tiên nghiệm quyết định, dù $\lambda$ nhỏ đến đâu.

**Vuông góc với cạnh**, cả hai bên đều có tiếng nói. Các điểm ảnh thật muốn $n \cdot f = {{ k4.level }}$, còn tiên nghiệm có $n \cdot f_0 = {{ k4.across_prior }}$. Luồng của bạn cho trung bình có trọng số (weight) của hai số đó, với trọng số ${{ k4.size }}$ cho dữ liệu, như ở checkpoint 2, và $\lambda = {{ k4.lam }}$ cho tiên nghiệm:

$$
n \cdot f = {{ k4.across_work }} = {{ k4.across_flow }}
$$

Vậy ở hướng này, $\lambda$ cho biết bạn tin tiên nghiệm đến đâu so với dữ liệu. Với $\lambda$ rất nhỏ, luồng tiến về vòng tròn rỗng. Với $\lambda$ rất lớn, nó tiến về tiên nghiệm: bộ theo dõi (tracker) lặp lại đáp án trước của nó và không nhìn vào khung hình mới.

Lỗi hay gặp là cộng thẳng $f_0$ vào vế phải. Trọng số của một hàng nhân cả vào $b$ của hàng đó, nên phải cộng $\lambda\,f_0$. Với $A^\top b + f_0$, luồng sẽ là {{ k4.once_flow }}.

**Luồng quang học (optical flow) Horn–Schunck** làm điều này cho mọi điểm ảnh của bức ảnh. Tiên nghiệm của mỗi điểm ảnh là luồng trung bình của các điểm ảnh xung quanh, nhờ đó chuyển động ở các góc (corner) lan dọc theo những cạnh nối chúng.

## Một hệ cho tất cả

$$
(A^\top W A + \lambda I)\,f = A^\top W b + \lambda\,f_0
$$

Trọng số nhân số hạng của một phương trình trong cả hai tổng. Phép hãm (damping) thêm cho mỗi ẩn một phương trình giả có trọng số $\lambda$. Gộp lại, các phương trình giả nói $f = f_0$. Cả hai đều là bình phương tối thiểu (least squares) thông thường trên một hệ đã thay đổi.

Bài tiếp theo của khối này là *A Fit That Must Not Square*: bình phương tối thiểu bằng code, và điều gì hỏng khi lập $A^\top A$ từ những cột gần như song song.
