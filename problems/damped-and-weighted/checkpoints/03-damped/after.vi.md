## Luồng có hãm của bạn

Với $\lambda = {{ k3.lam }}$ trên đường chéo:

$$
{{ k3.Nd | tex }} f = {{ k3.r0 | tex }} \qquad f = {{ k3.damped | tex }}
$$

Các phần dư (leftover) $e = b - A\,f$ của hai luồng (flow), theo từng điểm ảnh:

$$
\text{thường: } {{ k3.left_plain | tex }} \qquad \text{có hãm: } {{ k3.left_damped | tex }}
$$

Tổng bình phương của chúng, trước là của luồng thường, sau là của luồng có hãm (damped):

$$
{{ k3.sse_plain_work }} = {{ k3.sse_plain }}{% if not k3.sse_plain_whole %} \approx {{ k3.sse_plain_about }}{% endif %}
$$

$$
{{ k3.sse_damped_work }} = {{ k3.sse_damped }}{% if not k3.sse_damped_whole %} \approx {{ k3.sse_damped_about }}{% endif %}
$$

Phép khớp kém đi, và điều đó là tất yếu. Không luồng nào có tổng nhỏ hơn luồng thường.

Luồng có hãm tốt nhất theo một thước đo khác, thước đo mà nó được tạo ra để tối ưu: tổng bình phương các phần dư cộng với $\lambda\,(u^2 + v^2)$. Theo thước đo đó, luồng có hãm của bạn có ${{ k3.sse_damped }} + {{ k3.penalty }} = {{ k3.with_penalty }}$. Luồng thường có ${{ k3.plain_total }}$, vì nó dài hơn.

![Cửa sổ của bạn. Vòng tròn rỗng là luồng thường, $\lambda = 0$. Đường xanh lá cho thấy luồng có hãm khi $\lambda$ tăng: nó kết thúc ở gốc toạ độ. Chấm xanh lá là luồng của bạn. Chấm đỏ là luồng thường chia cho $1 + \lambda$: nó nằm trên đường thẳng nét đứt về gốc toạ độ, và nó không phải luồng của bạn.](figure:corner_damped)

## Không chỉ là thu ngắn

Hãy nhìn đường xanh lá trong hình. Nó không phải đường thẳng từ luồng thường về gốc toạ độ. Luồng có hãm không chỉ ngắn đi. Nó còn đổi hướng.

Một cửa sổ không nhìn thấy mọi hướng rõ như nhau. Ba gradient của bạn cho biết về một hướng nhiều hơn về hướng vuông góc với nó. Hãm lấy đi một tỉ lệ nhỏ hơn ở phần của luồng mà cửa sổ nhìn rõ, và một tỉ lệ lớn hơn ở phần mà nó nhìn kém. Cửa sổ trên cạnh (edge) của bạn là trường hợp cực đoan: một hướng được nhìn thấy, hướng kia thì hoàn toàn không.

Vì vậy "giải rồi chia cho $1 + \lambda$" ở đây cũng sai. Cách đó cho {{ k3.shrunk_flow }}, chấm đỏ, chứ không phải ${{ k3.damped_pair }}$. Và nó khớp kém hơn luồng có hãm của bạn: tổng bình phương của nó là khoảng ${{ k3.shrunk_sse_about }}$.

<!-- page -->

## Bạn được gì khi khớp kém đi

Lấy điểm ảnh {{ k3.noisy_no }}, điểm ảnh mà nhiễu của nó làm luồng thường dịch đi nhiều nhất. Giả sử khi đo, $I_t$ của nó thấp đi 1 đơn vị, nên $b$ của nó tăng 1 đơn vị. Lệch một mức sáng là một sai số nhỏ đối với máy ảnh. Đáp án dịch đi bao xa?

- Luồng thường dịch đi ${{ k3.move_plain }}$: khoảng ${{ k3.move_plain_length }}$ điểm ảnh.
- Luồng có hãm dịch đi ${{ k3.move_damped }}$: khoảng ${{ k3.move_damped_length }}$ điểm ảnh.

Trong hai luồng, luồng có hãm ổn định hơn. Điều này đúng với mọi điểm ảnh và mọi cửa sổ: các điểm ảnh giả không bao giờ có nhiễu, và chúng luôn kéo về cùng một phía.

Đó là sự đánh đổi của phép hãm. Bạn khớp kém đi một chút với dữ liệu đang có, và nhận lại một đáp án ít phụ thuộc vào nhiễu trong dữ liệu đó hơn. Thống kê gọi đây là đánh đổi giữa độ chệch và phương sai (bias–variance). Trong học máy, cùng $\lambda$ này được gọi là weight decay.

## $\lambda$ nên lớn bao nhiêu?

Hãy so nó với các số trên đường chéo của $A^\top A$, ở đây là ${{ k3.diagonal }}$. Chúng cho biết các điểm ảnh thật kéo mạnh đến đâu. Một $\lambda$ nhỏ hơn chúng nhiều thì gần như không thay đổi gì. Một $\lambda$ lớn hơn chúng nhiều thì gần như không còn để lại luồng nào.

Đó cũng là lý do một $\lambda$ không hợp với mọi cửa sổ: một $\lambda$ nhỏ đối với cửa sổ có gradient mạnh lại là lớn đối với cửa sổ có gradient yếu. Phương pháp Levenberg–Marquardt, phương pháp giải nhiều bài toán khớp trong thị giác máy tính, thay đổi $\lambda$ trong lúc chạy: lớn hơn sau một bước làm kết quả tệ đi, nhỏ hơn sau một bước có ích.

## Hai lỗi cần tránh

- **$\lambda$ ở mọi phần tử.** $\lambda I$ chỉ cộng vào đường chéo. Cộng $\lambda$ vào cả bốn phần tử của $A^\top A$ là phép khớp với một điểm ảnh giả khác, có gradient $(1, 1)$, và điểm ảnh đó chỉ nhìn thấy một hướng.
- **Tính cái giá như một phần dư.** Tổng mà checkpoint hỏi chỉ chứa ba điểm ảnh thật. Cộng thêm $\lambda\,(u^2 + v^2)$ thì nó là ${{ k3.with_penalty }}$, con số mà luồng có hãm làm cho nhỏ nhất. Con số đó không cho biết luồng khớp với khung hình tốt đến đâu.

## Tiếp theo

Cho tới giờ các điểm ảnh giả nói "không có gì chuyển động". Một bộ theo dõi (tracker) thường biết nhiều hơn thế.
