## Tích vô hướng, và không gì khác

Mỗi toạ độ là tích vô hướng của mảnh ảnh của bạn với một mẫu. Mẫu cho các dấu, và $\tfrac12$ của nó đứng phía trước:

$$
\begin{aligned} c_1 &= {{ k4.work[0] }} \\ c_2 &= {{ k4.work[1] }} \\ c_3 &= {{ k4.work[2] }} \\ c_4 &= {{ k4.work[3] }} \end{aligned}
$$

![Mảnh ảnh của bạn dưới dạng công thức pha trộn của nó. Cộng bốn hình vuông theo từng điểm ảnh và bạn được mảnh ảnh.](figure:your_recipe)

Bạn không giải hệ phương trình nào cả. Với các mẫu đặt vào các cột của một ma trận $H$ bốn hàng bốn cột, công thức pha trộn là $x = Hc$, và bốn tích vô hướng là $c = H^\top x$. Vậy $H^\top$ hoàn tác $H$: lại là checkpoint 1, $H^\top H = I$, với bốn cột thay cho ba cột của một phép quay trong không gian.

Thừa số $\tfrac12$ quan trọng. Các mẫu gồm $+1$ và $-1$ vẫn vuông góc với nhau, nhưng chúng có độ dài 2, và các tích vô hướng với chúng ra $({{ k4.raw | join(", ") }})$: lớn gấp đôi. Một cơ sở có các vectơ vuông góc với nhau nhưng không có độ dài 1 gọi là cơ sở trực giao (orthogonal), và nó cần chia cho bình phương độ dài ở mỗi toạ độ. Chỉ một cơ sở trực chuẩn mới cho các toạ độ dưới dạng những tích vô hướng đơn thuần.

## Hai toạ độ

Hai toạ độ có độ lớn lớn nhất là $c_1 = {{ k4.kept[0] }}$ và $c_{{ k4.keep }} = {{ k4.kept[1] }}${% if k4.kept[1] < 0 %}, và $c_{{ k4.keep }}$ được giữ lại dù nó âm{% endif %}. Vậy mảnh ảnh được dựng từ mẫu phẳng và mẫu {{ k4.kept_name }}:

$$
{{ k4.built_combo }} = {{ k4.built | tex }}
$$

Ví dụ, điểm ảnh trên bên trái của nó là ${{ k4.first_pixel }}$.

Hãy nhìn xem mảnh ảnh này là gì. Trong nó, {{ k4.means }}: {{ k4.lost }}.

![Mảnh ảnh dựng từ hai toạ độ, cộng với phần bị bỏ đi, cho mảnh ảnh của bạn.](figure:kept_and_left_out)

## Cái gì bị mất

Phần bị bỏ đi là phần còn lại của công thức pha trộn:

$$
{{ k4.rest_combo }} = {{ k4.rest | tex }}
$$

Tính từ các điểm ảnh của nó, bình phương độ dài của nó là ${{ k4.rest_work }}$. Tính từ hai toạ độ mà bạn đặt bằng không, ${{ k4.e2_work }}$. Đó là cùng một số, và vì thế độ dài là

$$
{{ k4.error_shown }}{% if not k4.error_whole %} \approx {{ k4.error_dec }}{% endif %}
$$

Đây không phải chuyện ngẫu nhiên. Với một tổ hợp của các vectơ trực chuẩn, bình phương độ dài là tổng bình phương các hệ số: mọi tích chéo đều biến mất, vì các vectơ vuông góc với nhau, và mỗi bình phương được tính đúng một lần, vì chúng có độ dài 1. Đó là định lý Pythagoras với nhiều hơn hai cạnh. Hãy để ý rằng các bình phương cộng lại, chứ không phải các độ lớn: ${{ k4.added }}$ sẽ là quá nhiều.

Vậy bạn không bao giờ phải dựng một mảnh ảnh để biết một toạ độ bị bỏ đi tốn bao nhiêu. Chính các toạ độ nói lên điều đó. Đó là lý do quy tắc "bỏ những toạ độ nhỏ nhất" là quy tắc đúng: nó mất ít độ dài nhất với số toạ độ bạn giữ lại.

<!-- page -->

## Độ dài được giữ nguyên

Điều tương tự đúng cho cả mảnh ảnh. Tính từ các điểm ảnh, bình phương độ dài của mảnh ảnh của bạn là

$$
{{ k4.energy_x }}
$$

và tính từ các toạ độ thì nó là

$$
{{ k4.energy_c }}
$$

Đổi sang cơ sở các mẫu là nhân với ma trận trực giao $H^\top$, và một ma trận trực giao giữ nguyên độ dài. Ở checkpoint 2, hướng $d$ giữ nguyên độ dài khi tư thế quay nó, và ở đây một mảnh ảnh giữ nguyên độ dài khi bạn viết nó theo các mẫu. Trong bình phương độ dài đó, hai toạ độ bạn giữ lại chiếm ${{ k4.kept_energy }}$, tức khoảng {{ k4.share }} phần trăm.

## JPEG, ở kích thước đầy đủ

JPEG cắt một bức ảnh thành các khối tám nhân tám điểm ảnh. Mỗi khối là một vectơ có 64 phần tử, và JPEG viết nó trong một cơ sở gồm 64 mẫu tạo từ các hàm cosin: một mẫu phẳng, các sóng chậm, các sóng nhanh. Phép đổi cơ sở đó là **biến đổi cosin rời rạc (discrete cosine transform)**. Các mẫu của nó trực chuẩn, nên các toạ độ là 64 tích vô hướng, và khối được dựng lại bằng ma trận chuyển vị.

Trong một bức ảnh, phần lớn các khối đều mịn: một vài toạ độ của các mẫu chậm thì lớn, và rất nhiều toạ độ của các mẫu nhanh gần bằng không. JPEG lưu những toạ độ nhỏ một cách thô hoặc không lưu chúng. Cái giá của việc đó chính là thứ bạn đã tính ở đây: các bình phương của phần bị bỏ đi.

## Một ma trận, bốn công dụng

Một ma trận trực giao qua được phép thử $Q^\top Q = I$, và mọi thứ trong bài này đều đến từ dòng đó:

- các cột của nó là một cơ sở trực chuẩn, và ma trận chuyển vị của nó là ma trận nghịch đảo;
- nên một tư thế được đảo ngược mà không cần giải gì, và một máy ảnh đứng ở $-R^\top t$;
- tích của các phép quay là một phép quay, dẫn từ máy ảnh này sang máy ảnh kia;
- và toạ độ trong một cơ sở trực chuẩn là các tích vô hướng, với độ dài được giữ nguyên.

## Nên luyện gì tiếp theo

Các cơ sở trong bài này được trao cho bạn sẵn. Bài tiếp theo của khối này, *Six Numbers, One Rotation*, bắt đầu từ những vectơ không trực chuẩn và tạo ra một cơ sở trực chuẩn từ chúng. Đó cũng là cách một phép quay đã trôi, như phép quay ở checkpoint 1, được sửa lại.

Nếu tích có hướng ở checkpoint 1 làm bạn chậm, *Normals, Areas and Lines Through Points* luyện nó. Nếu thứ tự các ma trận ở checkpoint 3 khó quyết định, hãy quay lại *Order of Composition*. Và *Same Map, Other Axes* có phép đổi cơ sở với một ma trận $P$ tổng quát, nơi ma trận nghịch đảo phải được tính ra.
