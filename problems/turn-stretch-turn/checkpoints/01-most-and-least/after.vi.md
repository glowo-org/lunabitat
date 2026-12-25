## Căn bậc hai của các trị riêng của $A^\top A$

$$
G = A^\top A = {{ w_G | tex }}, \qquad {{ w_poly }} = 0, \qquad \lambda = {{ w_l1 }} \ \text{hoặc} \ {{ w_l2 }}
$$

$$
\sigma_1 = \sqrt{ {{ w_l1 }} } = {{ w_s1 }}, \qquad \sigma_2 = \sqrt{ {{ w_l2 }} } = {{ w_s2 }}
$$

Vì sao lại là $A^\top A$? Muốn chuyển một ma trận sang bên kia của tích vô hướng (dot product) thì phải chuyển vị (transpose) nó, như bài *Points as Rows* đã cho thấy. Hãy chuyển một ma trận $A$ sang:

$$
\lVert Ax \rVert^2 = (Ax) \cdot (Ax) = x \cdot (A^\top A\,x) = x^\top G\,x
$$

Vậy bình phương của hệ số kéo giãn là một dạng toàn phương (quadratic form), và ma trận $G$ của nó đối xứng. Trên các vectơ đơn vị, một dạng như vậy chạy từ trị riêng (eigenvalue) nhỏ nhất tới trị riêng lớn nhất của ma trận của nó. Ở đây, bình phương của hệ số kéo giãn chạy từ ${{ w_l2 }}$ tới ${{ w_l1 }}$, còn chính hệ số kéo giãn chạy từ ${{ w_s2 }}$ tới ${{ w_s1 }}$.

![Đường tròn đơn vị (mảnh, đen) và hình mà $A$ biến nó thành (xám). Hai đường tròn nét đứt có bán kính $\sigma_1 = {{ w_s1 }}$ và $\sigma_2 = {{ w_s2 }}$: không bước nào có độ dài 1 trở nên dài hơn bán kính thứ nhất, hay ngắn hơn bán kính thứ hai.{% if w_s2 == 1 %} Đường tròn nét đứt ở trong nằm trùng với đường tròn đơn vị.{% endif %}](figure:between_circles)

Đường tròn gồm các bước đơn vị trở thành một hình elip. Đó chính là hình elip mà bộ phát hiện (detector) ở phần mở đầu phải tìm, và hai trị kỳ dị (singular value) là bán kính dài nhất và ngắn nhất của nó. Tỉ số của chúng, ở đây là ${{ w_s1 }}$ trên ${{ w_s2 }}$, cho biết ảnh thứ hai làm mảnh ảnh méo đi không đều đến mức nào.

## Không phải trị riêng của $A$

Lỗi hay gặp là tìm các hệ số kéo giãn trong trị riêng của chính $A$. {% if not w_eig %}Ma trận $A$ của bạn không có trị riêng thực nào: ${{ w_eig_poly }} = 0$ có số âm dưới dấu căn. Nó quay mọi hướng ra khỏi đường thẳng của hướng đó, mà vẫn kéo giãn.{% elif w_eig[0] == w_eig[1] %}Ma trận $A$ của bạn chỉ có một trị riêng, ${{ w_eig[0] }}$: không phải ${{ w_s1 }}$, cũng không phải ${{ w_s2 }}$.{% elif w_eig_exact %}Ma trận $A$ của bạn có các trị riêng ${{ w_eig[0] }}$ và ${{ w_eig[1] }}$: không phải ${{ w_s1 }}$ và ${{ w_s2 }}$, dù có bỏ qua dấu.{% else %}Ma trận $A$ của bạn có các trị riêng $\lambda \approx {{ w_eig[0] }}$ và $\lambda \approx {{ w_eig[1] }}$: không phải ${{ w_s1 }}$ và ${{ w_s2 }}$, dù có bỏ qua dấu.{% endif %} Trị riêng thuộc về một hướng mà $A$ giữ nguyên trên đường thẳng của nó. Trị kỳ dị chỉ hỏi $Ax$ dài bao nhiêu, dù nó chỉ về đâu. Với ma trận đối xứng (symmetric matrix), hai thứ này bằng nhau nếu bỏ qua dấu: $\sigma = \lvert \lambda \rvert$.

## Tiếp theo

Bạn đã biết phép biến dạng (warp) của mình kéo giãn nhiều nhất và ít nhất bao nhiêu. Tiếp theo: theo những hướng nào.
