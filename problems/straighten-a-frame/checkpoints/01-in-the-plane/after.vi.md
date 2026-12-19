## Ba bước của bạn

![Trái: $a_2$ của bạn được tách ở bước 2. Thanh tím trên đường thẳng của $a_1$ là phần của nó dọc theo $q_1$, và mũi tên xanh lục $u_2$ là phần còn lại, vuông góc với đường thẳng đó. Khi $a_1$ dài, nó chạy tiếp ra ngoài mép của hình này. Phải: vẫn mặt phẳng đó, phóng to nhiều lần, với đường tròn bán kính 1. $q_1$ nằm trên đường thẳng của $a_1$ (xanh lam nhạt), và $q_2$ chỉ theo hướng của $u_2$.](figure:plane_steps)

**Bước 1.** Độ dài của $a_1$ là $\sqrt{ {{ k1.sq1 }} } = \sqrt{ {{ k1.n1 }} } = {{ k1.t11 }}$, nên

$$
q_1 = {{ k1.q1 | tex }}
$$

**Bước 2.** Tích vô hướng (dot product) là $q_1 \cdot a_2 = {{ k1.dots }} = {{ k1.t12 }}$. Vậy phần của $a_2$ dọc theo $q_1$ là ${{ k1.part_name }}$, và

$$
u_2 = a_2 {{ k1.less }} = {{ k1.u2 | tex }}
$$

**Bước 3.** Độ dài của $u_2$ là $\sqrt{ {{ k1.sq2 }} } = \sqrt{ {{ k1.n2 }} } = {{ k1.t22 }}$, nên

$$
q_2 = {{ k1.q2 | tex }}
$$

Kiểm tra: $q_1 \cdot q_2 = {{ k1.check }} = 0$.

## Vì sao bước 2 không cần phép chia

Trong *Along the Line and Away from It*, phần của $v$ dọc theo một hướng $d$ là

$$
\frac{v \cdot d}{d \cdot d}\, d
$$

Ở đây hướng là $q_1$, và $q_1 \cdot q_1 = 1$. Mẫu của phân số bằng 1, và nó biến mất. Đó là lý do bước 1 đi trước: khi $q_1$ đã dài 1, tích vô hướng với nó chính là con số bạn cần.

Lỗi hay gặp là dùng $a_1$ ở bước 2 mà vẫn không chia. Với các số của bạn, cách đó bỏ đi $(a_1 \cdot a_2)\,a_1 = {{ k1.a1a2 }}\,a_1 = {{ k1.too_much }}$. Như vậy là gấp ${{ k1.n1 }}$ lần mức cần bỏ, và phần còn lại, ${{ k1.bad_rest }}$, không vuông góc với $a_1$.

## $q_2$ đứng về phía nào

Hãy nhìn đường tròn ở hình bên phải. Chỉ có hai mũi tên dài 1 vuông góc với $q_1$: $q_1$ quay một phần tư vòng sang trái, tức là ${{ k1.turned }}$, và mũi tên ngược với nó.

Gram–Schmidt lấy mũi tên ở phía của $a_2$. Bước 2 chỉ bỏ khỏi $a_2$ một thứ nằm dọc theo đường thẳng của $a_1$, nên $u_2$ vẫn ở phía của đường thẳng đó nơi $a_2$ nằm. {% if k1.left %}$a_2$ của bạn nằm bên trái $a_1$, nên $q_2$ của bạn là $q_1$ quay sang trái.{% else %}$a_2$ của bạn nằm bên phải $a_1$, nên $q_2$ của bạn là $q_1$ quay sang phải: mũi tên ngược với ${{ k1.turned }}$.{% endif %}

Hãy thử ở bên dưới. {% if k1.shorter %}Lúc đầu, công cụ kéo thả có $a_2$ của bạn, và có ${{ k1.along }}$ thay cho $a_1$: nó chỉ cùng hướng với $a_1$ và ngắn hơn, nên $q_1$ và phần của $a_2$ dọc theo nó vẫn như cũ.{% else %}Lúc đầu, công cụ kéo thả có $a_1$ và $a_2$ của bạn.{% endif %} Mũi tên tím là phần của $a_2$ dọc theo $a_1$, và đoạn nét đứt từ đầu của nó tới đầu của $a_2$ là $u_2$. Dòng chữ tím bên dưới công cụ, "bóng của a₂ trên a₁", cho con số $q_1 \cdot a_2$.

- Đưa đầu của $a_2$ tới ${{ k1.target }}$. Đó là dịch thêm một đoạn cùng hướng hoặc ngược hướng với $a_1$, nên đầu mũi tên vẫn ở trên một đường thẳng song song với $a_1$. Mũi tên tím dài ra hoặc ngắn lại, còn đoạn nét đứt giữ nguyên độ dài và hướng: $q_2$ không đổi.
- Kéo đầu của $a_2$ sang bên kia đường thẳng của $a_1$. Đoạn nét đứt đổi phía, và $q_2$ đổi theo.
- Đặt đầu của $a_2$ lên đường thẳng của $a_1$. Không còn lại gì, và không có $q_2$. Gram–Schmidt cần hai mũi tên không nằm trên cùng một đường thẳng.

![$a_1$ (xanh lam) và $a_2$ (cam) để kéo, và phần của $a_2$ dọc theo $a_1$ (tím).](figure:drag_plane)

## Mũi tên thứ nhất được tin

![Hai mũi tên của bạn chạy ra khỏi đường tròn thành những đường mảnh. Trái: $a_1$ đi trước, như bạn đã làm, và khung là $q_1$, $q_2$ của bạn. Phải: $a_2$ đi trước: nó giữ hướng của mình (cam), và $a_1$ là mũi tên bị bẻ hướng (xanh lam). Hai khung không giống nhau.](figure:other_order)

Công thức không đối xử với hai mũi tên như nhau. Mũi tên thứ nhất giữ hướng của nó, còn mũi tên thứ hai bị bẻ hướng. Bắt đầu với $a_2$, bạn sẽ được một khung khác: hãy nhìn hình bên phải.

Vậy thứ tự là một lựa chọn. Hãy đặt trước mũi tên mà bạn tin hơn.

## Tiếp theo

Ba bước như vậy cũng dùng được trong không gian. Tiếp theo bạn chạy chúng trên sáu con số của một mạng ước lượng tư thế (pose network).
