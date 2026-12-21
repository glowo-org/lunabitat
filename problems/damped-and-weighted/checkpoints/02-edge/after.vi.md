## Luồng pháp tuyến của bạn

Ba gradient của bạn là các bội của $n = {{ k2.n_pair }}$:

{% for m in k2.multiples -%}
- điểm ảnh {{ m.no }}: ${{ m.g }} = {{ m.kn }}$, nên đường thẳng của nó là ${{ m.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
Khi đó mọi phần tử của $A^\top A$ và của $A^\top b$ đều chứa cùng hai tổng. Một là tổng bình phương các bội số, ${{ k2.S_work }} = {{ k2.S }}$. Hai là ${{ k2.T_work }} = {{ k2.T }}$, mỗi bội số nhân với $b_i$ của nó:

$$
A^\top A = {{ k2.S }}{{ k2.outer | tex }} = {{ k2.N | tex }} \qquad A^\top b = {{ k2.T }}{{ k2.n | tex }} = {{ k2.r | tex }}
$$

Cả hai phương trình chuẩn (normal equations) đều nói cùng một điều:

$$
{{ k2.line }}
$$

Đó là đường nét đứt trong hình bên dưới, đường thẳng của mọi luồng (flow) bình phương tối thiểu (least squares) của bạn. Luồng ngắn nhất trên nó là một bội $c\,n$ của hướng vuông góc với cạnh (edge). Thay vào phương trình: $c\,(n \cdot n) = {{ k2.level }}$, và $n \cdot n = {{ k2.q_work }} = {{ k2.q }}$. Vậy $c = {{ k2.share }}$, và luồng pháp tuyến (normal flow) là

$$
{{ k2.share }}\,n = {{ k2.normal | tex }}
$$

![Cửa sổ trên cạnh của bạn. Đường xanh lá nét đứt chứa mọi luồng bình phương tối thiểu. Mũi tên xanh lá là luồng pháp tuyến: nó gặp đường thẳng đó theo một góc vuông. Chấm tròn trên mũi tên là luồng có hãm của bạn. Điểm ảnh 1 màu xanh dương, điểm ảnh 2 màu cam, điểm ảnh 3 màu xanh ngọc.](figure:edge_damped)

## Luồng có hãm của bạn

Với $\lambda = {{ k2.lam }}$ trên đường chéo:

$$
{{ k2.Nd | tex }} f = {{ k2.r | tex }} \qquad f = {{ k2.damped | tex }}
$$

Hãy so nó với luồng pháp tuyến. Nó chỉ cùng một hướng, vuông góc với cạnh, và ngắn hơn: dài ${{ k2.damped_length }}$ điểm ảnh, trong khi luồng pháp tuyến dài ${{ k2.normal_length }}$. Luồng có hãm (damped) của bạn bằng đúng ${{ k2.kept }}$ luồng pháp tuyến.

Phân số đó có lý do của nó. Hãy thử một luồng $c\,n$ trong hệ phương trình có hãm. $A^\top A$ biến $n$ thành ${{ k2.size }}\,n$, vì ${{ k2.S }} \cdot (n \cdot n) = {{ k2.size }}$. Vậy hệ này đòi hỏi $({{ k2.size }} + {{ k2.lam }})\,c = {{ k2.T }}$, trong khi hệ thường đòi hỏi ${{ k2.size }}\,c = {{ k2.T }}$. Dữ liệu kéo với sức ${{ k2.size }}$, các điểm ảnh giả giữ lại với sức ${{ k2.lam }}$, và luồng giữ được $\tfrac{ {{ k2.size }} }{ {{ k2.size }} + {{ k2.lam }} } = {{ k2.kept }}$ độ dài của nó.

<!-- page -->

## Các điểm ảnh giả đã quyết định điều gì

Hãy tách một luồng thành phần vuông góc với cạnh và phần dọc theo cạnh.

- **Vuông góc với cạnh**, các điểm ảnh thật có điều để nói, và chúng nặng hơn các điểm ảnh giả, ${{ k2.size }}$ so với ${{ k2.lam }}$. Các điểm ảnh giả lấy đi ${{ k2.lost }}$ của luồng.
- **Dọc theo cạnh**, các điểm ảnh thật không nói gì cả. Ở đó các điểm ảnh giả quyết định một mình, dù $\lambda$ nhỏ đến đâu, và chúng nói là 0.

Vậy hãm không bịa ra một chuyển động dọc theo cạnh. Nó chọn đáp án không có chuyển động đó. Cho $\lambda$ nhỏ dần, và luồng có hãm tiến về luồng pháp tuyến. Vì vậy một mức hãm rất nhỏ là một cách để nói "luồng ngắn nhất trong mọi luồng bình phương tối thiểu".

Bài *Lucas–Kanade Flow* trả lời $(0, 0)$ cho một cửa sổ như của bạn. Làm vậy là vứt bỏ cả phần vuông góc với cạnh, phần mà các điểm ảnh của bạn đã đo ba lần.

## Gradient mạnh được tính nhiều hơn

Ba đường thẳng của bạn là $n \cdot f = {{ k2.multiples[0].offset }}$, ${{ k2.multiples[1].offset }}$ và ${{ k2.multiples[2].offset }}$. Đường thẳng của các luồng bình phương tối thiểu là $n \cdot f = {{ k2.level }}$. Đó không phải trung bình cộng thường của chúng, vốn là ${{ k2.mean }}$.

Hãy nhớ lại ý cuối về trọng số (weight) ở checkpoint 1: nhân một hàng với $s$ là cho nó trọng số $s^2$. Hàng của điểm ảnh $i$ bằng $k_i$ lần hàng $n$. Vì vậy bình phương tối thiểu lấy ba đường thẳng với các trọng số $k_i^2$: {% for m in k2.multiples %}${{ m.weight }}${{ ", " if not loop.last else "" }}{% endfor %}. Một điểm ảnh có gradient mạnh được tính nhiều hơn, dù không ai yêu cầu. Điều đó hợp lý: ở chỗ độ sáng thay đổi nhanh, một chuyển động nhỏ cũng dễ đo.

## Hai lỗi cần tránh

- **Giải trước, thu ngắn sau.** Ta dễ muốn chia luồng pháp tuyến cho $1 + \lambda = {{ k2.one_plus }}$. Cách đó cho {{ k2.shrunk_flow }}, ngắn hơn nhiều so với đáp án đúng. $\lambda$ được cộng vào $A^\top A$, nên tác dụng của nó phụ thuộc vào việc $A^\top A$ lớn đến đâu: ở đây là ${{ k2.lam }}$ so với ${{ k2.size }}$, không phải so với 1. Chia cho $1 + \lambda$ chỉ đúng nếu $A^\top A$ là ma trận đơn vị (identity).
- **$\lambda$ bị bình phương.** Các điểm ảnh giả có trọng số $\lambda$. Viết thành các hàng đã nhân, chúng là $\sqrt{\lambda}\,(1, 0)$ và $\sqrt{\lambda}\,(0, 1)$. Nếu nhân chúng với chính $\lambda$, đường chéo sẽ được cộng $\lambda^2 = {{ k2.lam_squared }}$: khi đó luồng sẽ là {{ k2.squared_flow }}.

## Tiếp theo

Trên một cạnh, hãm đã lấp vào hướng mà dữ liệu không nhìn thấy. Nó cũng làm phần vuông góc với cạnh ngắn đi. Nó làm gì với một cửa sổ mà dữ liệu nhìn thấy mọi hướng? Hãy quay lại cửa sổ của checkpoint 1.
