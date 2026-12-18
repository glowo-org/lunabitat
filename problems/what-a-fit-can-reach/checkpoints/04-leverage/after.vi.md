## Các đòn bẩy của bạn

Các hoành độ của bạn có trung bình $\bar{x} = {{ k4.mean }}$, nên $c = ({{ k4.c | join(',\\ ') }})$ và $S = {{ k4.S_work }} = {{ k4.S }}$.

{% for r in k4.rows -%}
- điểm {{ r.no }}, tại $x = {{ r.x }}$: $\tfrac{1}{4} + {{ r.share }} = {{ r.lev }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Ma trận $P$ của bạn. Đường chéo (xanh dương) chứa bốn đòn bẩy. Khung tím là cột của $P$ ứng với điểm {{ k4.far_no }}: nó cho biết bốn hàng khớp dịch đi bao nhiêu khi hàng của điểm đó dịch đi một điểm ảnh.](figure:hat_cells)

Hàng của điểm {{ k4.far_no }} dịch đi ${{ k4.slip }}$, nên bốn hàng khớp dịch đi ${{ k4.slip }}$ lần cột đó của $P$:

$$
{{ k4.delta_factor }}{{ k4.column | tex }} = {{ k4.move | tex }}
$$

![Các điểm của bạn. Điểm {{ k4.far_no }} dịch từ vòng tròn rỗng đến chấm đặc. Đường thẳng khớp xoay từ đường xám sang đường xanh lá, và các con số cho biết nó dịch đi bao nhiêu tại mỗi hoành độ trong bốn hoành độ của bạn. Hai đường thẳng cắt nhau tại $x = {{ k4.pivot }}$.](figure:two_lines)

Bạn có để ý thứ bạn chưa bao giờ dùng đến không? Các hàng $y_i$ của các điểm của bạn. Các đòn bẩy và các độ dịch chỉ suy ra từ các hoành độ $x_i$. $P$ phụ thuộc vào chỗ bạn đo, chứ không phụ thuộc vào giá trị bạn đo được.

<!-- page -->

## Một đòn bẩy cho bạn biết gì

- **Nó nằm giữa $\tfrac{1}{n}$ và 1.** Một điểm tại trung bình $\bar{x}$ có $c_i = 0$ và có đòn bẩy (leverage) nhỏ nhất có thể, $\tfrac{1}{n}$. Một điểm càng nằm xa trung bình thì $c_i^2$ càng lớn và đòn bẩy của nó càng lớn.
- **Các đòn bẩy cộng lại bằng số ẩn.** Một đường thẳng có hai ẩn, một hệ số góc và một tung độ gốc, và các đòn bẩy của bạn cộng lại bằng ${{ k4.sum_work }} = 2$. Vậy trung bình mỗi điểm trong bốn điểm có $\tfrac{1}{2}$. Điểm {{ k4.far_no }} của bạn có ${{ k4.lev_far }}$, và còn lại rất ít cho ba điểm kia.
- **Một điểm có đòn bẩy lớn che giấu lỗi của chính nó.** Hàng của điểm {{ k4.far_no }} dịch đi ${{ k4.slip }}$, và đường thẳng đi theo một lượng ${{ k4.move_far }}$ ở đó. Phần dư (leftover) của điểm đó chỉ thay đổi một lượng bằng phần còn lại, ${{ k4.hidden }}$. Nếu tìm điểm xấu theo độ lớn phần dư của chúng, điểm này hầu như không lộ ra. Thay vào đó, đường thẳng xoay đi, và điều đó hiện ra thành phần dư ở các điểm tốt.

Đó là lý do một điểm xấu nằm xa các điểm khác làm hỏng một đường thẳng bình phương tối thiểu (least squares), và là lý do bài *Robust Line Fitting* không tin vào các phần dư của một phép khớp đi qua tất cả các điểm. Nó khớp một đường thẳng qua vài điểm mỗi lần và đếm xem bao nhiêu điểm còn lại đồng ý.

## Hai lỗi cần tránh

- **Đường chéo thay cho cột.** Các độ dịch là độ lệch nhân với cột của $P$ ứng với điểm {{ k4.far_no }}, không phải độ lệch nhân với đòn bẩy của riêng từng điểm. Phần tử trên đường chéo cho biết đường thẳng dịch đi bao nhiêu tại chính điểm đó. Cả cột của $P$ cho biết nó dịch đi bao nhiêu tại mọi điểm.
- **Cộng mà không trung tâm hoá.** $\tfrac{1}{4} + \frac{x_i\,x_j}{x^\top x}$ cộng các phép chiếu lên $\mathbf{1}$ và lên $x$, hai cột không trực giao với nhau. Đó lại là lỗi của checkpoint 2. Với điểm {{ k4.far_no }} của bạn, cách này cho ${{ k4.uncentred }}$, không phải ${{ k4.lev_far }}${% if k4.uncentred_above %}. Con số đó lớn hơn 1: đường thẳng sẽ dịch xa hơn cả điểm kéo nó{% endif %}.

## Bốn điều cần nhớ

- Các giá trị khớp là hình chiếu của $b$ lên mặt phẳng của các cột: $p = P\,b$ với $P = A\,(A^\top A)^{-1} A^\top$. Phần dư $b - p$ trực giao với mọi cột.
- $P$ chỉ được tạo từ các cột. Nó đối xứng, và làm hai lần cũng như một lần.
- Với các cột trực chuẩn, $P = Q\,Q^\top$, và phép khớp là hệ tam giác $R\,w = Q^\top b$.
- Đường chéo của $P$ chứa các đòn bẩy: phép khớp đi theo mỗi phép đo đến đâu.

## Nên luyện gì tiếp

- Nếu Gram–Schmidt ở checkpoint 3 còn chậm, hãy quay lại bài *Six Numbers, One Rotation*.
- Nếu hệ phương trình chuẩn hoặc phép trung tâm hoá chưa quen tay, hãy quay lại bài *The Line Nobody Is On*.
- Bài *Template Matching by ZNCC* bỏ trung bình của mọi mảnh ảnh bằng code, tức ma trận $I - P$ của checkpoint 1.
- Bài *Robust Line Fitting* là cách xử lý điểm ở xa khi nó sai.
- Bài *When the Data Cannot Decide*, bài tiếp theo của khối này: các phép khớp trong đó có phương trình được tính nhiều hơn các phương trình khác, và các phép khớp cần được giúp vì dữ liệu để ngỏ một hướng.
