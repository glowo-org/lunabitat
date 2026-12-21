## Luồng có trọng số của bạn

Số hạng của điểm ảnh {{ k1.heavy_no }} được cộng vào {{ k1.times }}. Chẳng hạn, ở phần tử trên cùng bên trái, tổng là ${{ k1.n11_work }} = {{ k1.N[0][0] }}$. Tất cả gộp lại:

$$
A^\top W A = {{ k1.N | tex }} \qquad A^\top W b = {{ k1.r | tex }} \qquad f = {{ k1.flow | tex }}
$$

Một cách khác dẫn tới cùng các số này là bắt đầu từ các tổng thường, trong đó mỗi điểm ảnh được tính một lần:

$$
A^\top A = {{ k1.N0 | tex }} \qquad A^\top b = {{ k1.r0 | tex }}
$$

Điểm ảnh {{ k1.heavy_no }} phải được cộng thêm {{ k1.more }} lần nữa. Gradient của nó là $g = ({{ k1.heavy_g | join(',\\ ') }})$, và $b$ của nó là ${{ k1.heavy_b }}$. Vì vậy bạn cộng ${{ k1.more_g }}$ vào ma trận và ${{ k1.more_b }}$ vào vế phải:

$$
{{ k1.more_g }} = {{ k1.extra | tex }} \qquad {{ k1.more_b }} = {{ k1.extra_r | tex }}
$$

Với mọi trọng số (weight) bằng 1, các tổng thường cho luồng (flow) ${{ k1.plain_pair }}$. Đó là vòng tròn rỗng màu xanh lá trong hình. Trọng số của bạn đưa nó tới ${{ k1.flow_pair }}$.

![Lại là cửa sổ của bạn. Vòng tròn rỗng xanh lá là luồng khi mọi trọng số bằng 1, chấm tròn là luồng của bạn. Đường xanh lá cho thấy luồng khi trọng số của điểm ảnh {{ k1.heavy_no }} tăng từ 1 lên mãi. Nó kết thúc trên đường đậm, ở vòng tròn rỗng màu xám.](figure:corner_pull)

Hãy nhìn các phần dư (leftover) $e = b - A\,f$ của luồng của bạn: ${{ k1.left_weighted | join('$, $') }}$.

Ở điểm ảnh {{ k1.heavy_no }}, phần dư là ${{ k1.heavy_left_weighted }}$. Với mọi trọng số bằng 1, nó là ${{ k1.heavy_left_plain }}$, nên giờ độ lớn của nó nhỏ hơn. Đổi lại, hai điểm ảnh kia khớp kém hơn: tổng bình phương các phần dư của chúng lớn hơn trước. Tổng bình phương thường, $\sum_i e_i^2$, chỉ có thể tăng khi bạn rời luồng thường. Tổng có trọng số, $\sum_i w_i\,e_i^2 = {{ k1.wsum_weighted_work }} = {{ k1.wsum_weighted }}$, mới là tổng mà luồng của bạn làm cho nhỏ nhất.

<!-- page -->

## Trọng số là gì

- **Trọng số là một núm vặn.** Ở mức 0, điểm ảnh hoàn toàn không có trong cửa sổ. Ở mức 1, nó là một trong ba điểm ảnh. Tăng trọng số lên, và luồng đi dọc theo đường xanh lá về phía đường thẳng của điểm ảnh đó. Với một trọng số rất lớn, luồng nằm trên đường thẳng ấy, và hai điểm ảnh kia chỉ còn chọn vị trí trên đó: ${{ k1.limit_pair }}$ với cửa sổ của bạn.
- **Chỉ tỉ lệ giữa các trọng số là quan trọng.** Nhân mọi trọng số với cùng một số, và cả hai vế của $A^\top W A\,f = A^\top W b$ đều được nhân với số đó. Luồng không thay đổi. Vì vậy các trọng số của một cửa sổ có cộng lại bằng 1 hay không cũng không sao.
- **Trọng số co giãn một phương trình.** Nhân cả hai vế phương trình của điểm ảnh {{ k1.heavy_no }} với một số $s$. Trong mặt phẳng luồng không có gì xảy ra: vẫn là đường thẳng đó. Nhưng phần dư của nó giờ lớn gấp $s$ lần, và bình phương phần dư lớn gấp $s^2$ lần. Vậy nhân một hàng với $s$ là cho nó trọng số $s^2$. Để cho một điểm ảnh trọng số $w$, hãy nhân hàng của nó với $\sqrt{w}$: với bạn là ${{ k1.root }}$.

Ý cuối cùng là cách code làm việc này. Code có sẵn một hàm giải bình phương tối thiểu (least squares) thường, và nó đưa cho hàm đó các hàng đã nhân:

```python
s = np.sqrt(w)                                    # one weight for each row
f = np.linalg.lstsq(A * s[:, None], b * s, rcond=None)[0]
```

Nhiều bộ theo dõi (tracker) lấy trọng số từ một hàm Gauss có tâm ở giữa cửa sổ. Các trọng số này giảm dần đều đặn khi ra xa tâm, giống các số của bài *Gaussian Kernel*. Những bộ theo dõi khác tính mỗi điểm ảnh một lần.

## Hai lỗi cần tránh

- **Trọng số chỉ ở một vế.** $A^\top W A\,f = A^\top b$ là phép khớp của một cửa sổ khác: cửa sổ mà $b$ của điểm ảnh {{ k1.heavy_no }} bị chia cho ${{ k1.w }}$. Đường thẳng của điểm ảnh đó đã dịch đi. Với cửa sổ của bạn, nó cho {{ k1.one_side_flow }}. Trọng số thuộc về cả phương trình của điểm ảnh, nên nó có mặt trong cả hai tổng.
- **Nhân hàng với $w$.** Nhân hàng của điểm ảnh {{ k1.heavy_no }} với ${{ k1.w }}$ chứ không phải với ${{ k1.root }}$, và điểm ảnh sẽ có trọng số ${{ k1.square }}$. Khi đó luồng sẽ là {{ k1.squared_flow }}.

## Tiếp theo

Ba điểm ảnh của bạn có gradient theo ba hướng, nên các đường thẳng của chúng cắt nhau, và trọng số chỉ phải dàn xếp một bất đồng nhỏ. Cửa sổ tiếp theo nằm trên một cạnh (edge) thẳng. Các đường thẳng của nó không hề cắt nhau.
