## Dùng phía nhỏ là đủ

$P^\top P$ có ba hàng, còn $P P^\top$ chỉ có hai. Trang sau checkpoint 3 đã cho thấy cả hai đều chứa bình phương của các trị kỳ dị (singular value), và các vectơ riêng (eigenvector) của $P P^\top$ là các $u$, tức các hướng ở phía đầu ra:

$$
P P^\top = {{ c_PPt | tex }}, \qquad {{ c_poly }} = 0, \qquad \sigma_1 = {{ c_s1 }}, \quad \sigma_2 = {{ c_s2 }}
$$

Vectơ riêng của nó ứng với ${{ c_l1 }}$ là $u_1$, dọc theo $({{ c_u1 | join(', ') }})$: hướng của nét vẽ dài nhất.

$P^\top P$ có cùng hai trị riêng (eigenvalue) đó và thêm một trị riêng thứ ba, bằng 0. Vectơ riêng ứng với 0 nằm dọc theo đường ngắm (line of sight), đường thẳng mà $P$ đưa tới $(0, 0)$. Đường thẳng này vuông góc với cả hai hàng của $P$, nên [tích có hướng (cross product)](concept:cross-product) của hai hàng tìm ra nó:

$$
{{ c_r1 | tex }} \times {{ c_r2 | tex }} = {{ c_cross | tex }}, \qquad P {{ c_look | tex }} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
$$

Vậy $P$ cũng là quay, kéo giãn, quay. Gọi hướng của đường thẳng đó là $v_3$. Quay không gian cho tới khi $v_3$ là trục thứ ba. Kéo giãn trục thứ nhất với hệ số $\sigma_1$ và trục thứ hai với hệ số $\sigma_2$, rồi bỏ trục thứ ba. Sau đó quay ảnh:

$$
P = U\,\Sigma\,V^\top, \qquad \Sigma = {{ c_Sigma | tex }}
$$

![Trái: không gian, nhìn từ phía máy ảnh đứng: đường thẳng $v_3$ mà máy ảnh nhìn theo, và đường tròn gồm các bước đơn vị vuông góc với đường thẳng đó, với $v_1$ (xanh lá) và $v_2$ (tím). Phải: ảnh. Đường tròn được vẽ thành đường viền của hình elip, $v_1$ và $v_2$ thành hai bán trục, và $v_3$ thành chấm đen. Ba mũi tên nhạt là các cột của $P$.](figure:flattened)

Máy ảnh thật có điểm ảnh vuông, đứng xa vật, thì có $\sigma_1 = \sigma_2$: nó vẽ một quả bóng thành một hình tròn.

## Lỗi hay gặp

Cột dài nhất không phải là nét vẽ dài nhất. {% if c_longest | length == 1 %}Trục được vẽ dài nhất của bạn là $P e_{{ c_longest[0] }} = ({{ c_longest_cols[0] | join(', ') }})$, có độ dài ${{ c_longest_len }}${% else %}Hai trục được vẽ dài nhất của bạn, $P e_{{ c_longest[0] }}$ và $P e_{{ c_longest[1] }}$, đều có độ dài ${{ c_longest_len }}${% endif %}. Một bước dọc theo $v_1$ được vẽ dài hơn, $\sigma_1 = {{ c_s1 }}$, và không trục nào trong không gian của bạn chỉ theo hướng đó.

## Luyện gì tiếp theo

Ma trận nào cũng là một phép quay, một phép kéo giãn dọc theo các trục, rồi một phép quay, và một trong hai phép quay có thể kèm phép lật (flip). Các trị kỳ dị cho biết nó kéo giãn bao nhiêu, các $v$ cho biết theo hướng nào, và các $u$ cho biết hướng đó đi tới đâu. Ba bước này cũng viết được thành một tổng, mỗi trị kỳ dị một ma trận đơn giản, số lớn nhất đứng đầu. *A Few Layers Are Enough* bắt đầu từ tổng đó, và chỉ giữ lại những số hạng đầu tiên.
