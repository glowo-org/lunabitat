## Mỗi trị kỳ dị cho một phần của luồng

Hai cột của $A$ độc lập tuyến tính, nên chỉ có một luồng (flow) khớp tốt nhất, và nó là nghiệm của hệ phương trình chuẩn (normal equations) $A^\top A\,f = A^\top b$. Chuyển $A^\top A$ sang vế kia:

$$
A^+ = (A^\top A)^{-1} A^\top = \frac{1}{ {{ k3.det }} } {{ k3.adj | tex }} A^\top = {{ k3.Ap | tex }} \qquad f = A^+ b = {{ k3.f | tex }}
$$

Với cạnh (edge) thì công thức này không dùng được: $A_1^\top A_1$ có định thức (determinant) bằng 0, và cả một đường thẳng gồm toàn những luồng khớp tốt như nhau. Phân tích trị kỳ dị (singular value decomposition) thì vẫn dùng được. $A_1 = \sigma_1\,u_1 v_1^\top$ đưa $v_1$ tới $\sigma_1 u_1$. Vậy giả nghịch đảo (pseudo-inverse) của nó dẫn ngược từ $u_1$ về $\frac{1}{\sigma_1} v_1$, và đưa mọi thứ vuông góc với $u_1$ về 0:

$$
f_1 = \frac{u_1 \cdot b}{\sigma_1}\, v_1 = \frac{(A\,v_1) \cdot b}{\sigma_1^2}\, v_1 = \frac{ {{ k3.c }} }{ {{ k3.n }} \cdot {{ k3.l1 }} } {{ k3.w1 | tex }} = {{ k3.f1 | tex }}
$$

![Xanh lá: luồng $f$ của cửa sổ của bạn. Nét đứt: mọi luồng bình phương tối thiểu của cạnh. Tím: luồng ngắn nhất trong số đó, $f_1$, trên đường thẳng của $v_1$ (xanh dương).](figure:two_flows)

Hai đáp án này có liên hệ với nhau. $A^+$ có hai phần, $\frac{1}{\sigma_1} v_1 u_1^\top + \frac{1}{\sigma_2} v_2 u_2^\top$, và $A_1^+$ là phần thứ nhất. Vậy $f_1$ là phần của $f$ dọc theo $v_1$: cái bóng của nó trên đường xanh dương. Dọc theo $v_2$, cạnh không đọc được gì, và ở đó đáp án của nó là 0. Đây là luồng pháp tuyến (normal flow) của *When the Data Cannot Decide*.

Lỗi hay gặp ở đây là chỉ chia cho $\sigma_1$ một lần. $A\,v_1$ là $\sigma_1 u_1$, một vectơ có độ dài $\sigma_1$ chứ không phải 1, nên luồng $\frac{(A\,v_1) \cdot b}{\sigma_1}\, v_1$ dài gấp $\sigma_1$ lần: khoảng ${{ k3.once }}$ điểm ảnh, trong khi $f_1$ chỉ dài khoảng ${{ k3.right }}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *The Nearest Thing to an Inverse*.

## Tiếp theo

Bộ theo dõi (tracker) có một cửa sổ thứ hai, ở một điểm khác của ảnh.
