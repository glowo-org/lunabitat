## Vuông góc với cạnh thì dữ liệu lên tiếng, dọc theo cạnh thì im lặng

Ba gradient của bạn là bội của một hướng vuông góc với cạnh (edge), $n = {{ k2.n_pair }}$. Vì vậy $A^\top A$ và $A^\top b$ chỉ được tạo từ $n$, và ${{ k2.S }}$ là tổng bình phương của các bội số:

$$
A^\top A = {{ k2.S }}{{ k2.outer | tex }} = {{ k2.N | tex }} \qquad A^\top b = {{ k2.T }}{{ k2.n | tex }} = {{ k2.r | tex }}
$$

Cả hai phương trình chuẩn (normal equations) đều là ${{ k2.line }}$. Luồng (flow) ngắn nhất trên đường thẳng này là một bội $c\,n$. Thay vào, ta có $c\,(n \cdot n) = {{ k2.level }}$ với $n \cdot n = {{ k2.q }}$, nên $c = {{ k2.share }}$. Luồng pháp tuyến (normal flow), và luồng có hãm (damped) khi cộng $\lambda = {{ k2.lam }}$ vào đường chéo, là

$$
\text{pháp tuyến: } {{ k2.normal | tex }} \qquad \text{có hãm: } {{ k2.damped | tex }}
$$

![Cửa sổ trên cạnh của bạn. Đường xanh lá nét đứt chứa mọi luồng bình phương tối thiểu. Mũi tên xanh lá là luồng pháp tuyến: nó gặp đường đó theo một góc vuông. Chấm xanh lá trên mũi tên là luồng có hãm của bạn.](figure:edge_damped)

## Các điểm ảnh giả đã quyết định điều gì

**Dọc theo cạnh**, các điểm ảnh thật không nói gì. Ở đó các điểm ảnh giả quyết định một mình, dù $\lambda$ nhỏ đến đâu, và chúng nói là 0. Vì vậy luồng có hãm của bạn không có phần nào dọc theo cạnh, giống hệt luồng pháp tuyến. Cho $\lambda$ nhỏ dần, luồng có hãm tiến về luồng pháp tuyến.

**Vuông góc với cạnh**, cả hai bên đều có tiếng nói. Thay một luồng $c\,n$ vào hệ không hãm và hệ có hãm, mỗi hệ chỉ còn một phương trình cho $c$:

$$
\text{không hãm: } {{ k2.size }}\,c = {{ k2.T }} \qquad \text{có hãm: } ({{ k2.size }} + {{ k2.lam }})\,c = {{ k2.T }}
$$

Dữ liệu kéo với sức ${{ k2.size }}$, tức ${{ k2.S }}\,(n \cdot n)$, còn các điểm ảnh giả ghì lại với sức ${{ k2.lam }}$. Vì vậy luồng có hãm bằng ${{ k2.kept }}$ luồng pháp tuyến.

Lỗi hay gặp là giải trước rồi mới thu ngắn. Luồng pháp tuyến chia cho $1 + \lambda = {{ k2.one_plus }}$ là {{ k2.shrunk_flow }}, quá ngắn: phải so $\lambda$ với ${{ k2.size }}$, không phải với 1.

*Lucas–Kanade Flow* trả lời $(0, 0)$ cho một cửa sổ như của bạn. Làm vậy là bỏ luôn cả phần vuông góc với cạnh, phần mà các điểm ảnh của bạn đo được.

## Tiếp theo

Trên một cạnh, phép hãm đã lấp vào hướng mà dữ liệu không nhìn thấy. Nó cũng làm phần vuông góc với cạnh ngắn đi. Còn với một cửa sổ mà dữ liệu nhìn thấy mọi hướng thì sao?
