## $B = U\,\Sigma\,V^\top$

Mỗi bước là một ma trận. Bước tác động trước đứng cạnh $x$, ở bên phải.

- **Bước cuối** đưa $e_1$ tới $u_1$ và $e_2$ tới $u_2$. Ma trận của nó có những nơi rơi xuống này làm các cột, như trong *Where the Basis Lands*: gọi nó là $U$.
- **Phép kéo giãn** là ma trận đường chéo $\Sigma$, với ${{ b_s1 }}$ và ${{ b_s2 }}$ trên đường chéo.
- **Bước thứ nhất** đi theo chiều ngược lại: nó đưa $v_1$ tới $e_1$. Ma trận $V$ có các cột $v_1$ và $v_2$ thì đưa $e_1$ tới $v_1$, nên bước này là $V^{-1}$. Mà $V$ là [ma trận trực giao (orthogonal matrix)](concept:orthogonal-matrices), nên nghịch đảo (inverse) của nó là chuyển vị (transpose) của nó: $V^\top$, với $v_1$ và $v_2$ là các **hàng**.

$$
B = U\,\Sigma\,V^\top = {{ b_U_tex }} {{ b_S | tex }} \cdot {{ b_Vt_tex }} = {{ b_B | tex }}
$$

![Mảnh ảnh của bạn với $v_1$ và $v_2$; cũng mảnh ảnh đó sau phép quay thứ nhất và phép kéo giãn; và sau bước cuối, khi nó là $B$ nhân với mảnh ảnh. Phần thứ nhất được vẽ to hơn hai phần kia.{% if b_flip %} Từ $v_1$ sang $v_2$ bạn quay trái, từ $\sigma_1u_1$ sang $\sigma_2u_2$ bạn quay phải: $B$ lật mảnh ảnh.{% endif %}](figure:patch_through)

Thử với $v_1$: $V^\top v_1 = e_1$, rồi $\Sigma\,e_1 = {{ b_s1 }}\,e_1$, rồi $U$ đưa nó tới ${{ b_s1 }}\,u_1$. Vậy $B v_1 = \sigma_1 u_1$, như ở checkpoint 2.

Tích này là **phân tích trị kỳ dị (singular value decomposition)** của $B$, gọi tắt là SVD. Ma trận nào cũng có một phân tích như vậy, và bạn đã tìm ra nó cho $A$ rồi: $V$ và các $\sigma$ từ $A^\top A$, sau đó $U$ từ $A v_i = \sigma_i u_i$. Tích này cũng cho thấy vì sao phải tìm trong $A^\top A$:

$$
B^\top B = V\,\Sigma\,U^\top U\,\Sigma\,V^\top = V\,\Sigma^2\,V^\top
$$

$U^\top U = I$, nên bước cuối biến mất. Phần còn lại là $Q \Lambda Q^\top$ của *Two Stretches at Right Angles*: các vectơ riêng (eigenvector) là các $v$, các trị riêng (eigenvalue) là các $\sigma^2$.

Tích còn lại làm mất $V$ theo cách tương tự:

$$
B B^\top = U\,\Sigma\,V^\top V\,\Sigma\,U^\top = U\,\Sigma^2\,U^\top
$$

Nó có cùng các trị riêng, và các vectơ riêng của nó là các $u$.

## Lỗi hay gặp

Nếu viết theo thứ tự mà các bước được kể, tích là $V\,\Sigma\,U^\top = {{ b_Bt | tex }}$. Đó là $B^\top$, một phép biến dạng (warp) khác. Trong code, `U, s, Vt = np.linalg.svd(B)` trả về các thừa số (factor) theo đúng thứ tự của tích. Thừa số cuối đã là $V^\top$: các $v$ là các hàng của nó.

## Tiếp theo

Không bước nào trong ba bước cần ma trận phải vuông. Ma trận tiếp theo có hai hàng và ba cột.
