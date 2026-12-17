## Từng bước một

Bạn có thể đọc định thức của mỗi bước từ việc bước đó làm gì với ô vuông đơn vị.

{% for s in chain.steps -%}
{% if s.kind == "turn" -%}
- **Phép quay $R$: $1$.** Phép quay di chuyển tờ giấy mà không kéo giãn và không lật nó, dù góc là bao nhiêu. Tính bằng số: ma trận của phép quay một góc $\theta$ có định thức $\cos^2\theta + \sin^2\theta = 1$. Bạn chưa bao giờ phải tra ${{ s.deg }}^\circ$.
{% elif s.kind == "zoom" -%}
- **Phép phóng $Z$: ${{ s.det }}$.** Mọi độ dài được nhân với ${{ s.factor_tex }}$, và một diện tích chứa hai độ dài. Ô vuông đơn vị thành một hình vuông cạnh ${{ s.factor_tex }}$, nên diện tích của nó là ${{ s.factor_tex }} \cdot {{ s.factor_tex }} = {{ s.det }}$. Chỉ đếm hệ số một lần là lỗi dễ mắc nhất trên trang này.
{% elif s.kind == "mirror" -%}
- **Phép đối xứng $F$: $-1$.** Phép đối xứng không đổi độ dài hay diện tích nào, và nó lật tờ giấy. {% if s.line == "left-right" %}Ma trận của nó có $-1$ và $1$ trên đường chéo và các số 0 ở chỗ khác.{% elif s.line == "up-down" %}Ma trận của nó có $1$ và $-1$ trên đường chéo và các số 0 ở chỗ khác.{% else %}Tính bằng số: ma trận của phép đối xứng qua đường thẳng nghiêng góc $\varphi$ có định thức $-\cos^2 2\varphi - \sin^2 2\varphi = -1$, dù đường thẳng là đường nào.{% endif %}
{% elif s.kind == "shear" -%}
- **Phép trượt $S$: $1$.** Ma trận của nó là ${{ s.matrix | tex }}$, với định thức ${% if s.axis == "x" %}1 \cdot 1 - {{ "(" ~ s.factor_tex ~ ")" if s.factor[0] < 0 else s.factor_tex }} \cdot 0{% else %}1 \cdot 1 - 0 \cdot {{ "(" ~ s.factor_tex ~ ")" if s.factor[0] < 0 else s.factor_tex }}{% endif %} = 1$. Ô vuông đơn vị thành một hình bình hành có cùng đáy và cùng chiều cao. Hệ số ${{ s.factor_tex }}$ cho biết mọi thứ trượt đi bao xa, không phải chúng to lên bao nhiêu.
{% else -%}
- **Ánh xạ $B$: ${{ s.det }}$.** Ở đây bạn chỉ đọc được từ các phần tử: ${{ s.det_work }} = {{ s.det }}$.
{% endif -%}
{% endfor %}

![Chuỗi xử lý từng bước một: những gì tất cả các bước cho đến lúc đó đã tạo ra từ ô vuông đơn vị và chữ F, mỗi khung một tỉ lệ riêng. Ô vuông màu xanh dương khi định thức tính đến đó còn dương, và màu đỏ khi nó âm. Một số hình có thể rất mảnh, nên chữ F nhỏ ở góc mỗi khung cho biết bức ảnh trông thế nào sau các bước đó: bình thường, hay bị lật.](figure:pipeline_running)

Cho cả chuỗi:

$$
\det M = {{ chain.show.det_names }} = {{ chain.show.det_values }} = {{ chain.show.det }}
$$

Các con số được nhân, không phải cộng. Tổng của chúng, ${{ chain.show.sum_work }} = {{ chain.show.sum }}$, chẳng có nghĩa gì.

## Thứ tự không làm thay đổi điều gì

Đặt cùng các bước đó theo một thứ tự khác thì $M$ là một ma trận khác: *Order of Composition* nói về đúng điều đó. Nhưng định thức của nó vẫn giữ nguyên, vì các con số có thể nhân theo thứ tự nào cũng được:

$$
\det(AB) = \det A \cdot \det B = \det(BA) \qquad \text{dù} \qquad AB \ne BA
$$

Dù {{ chain.steps | length }} bước của bạn đến theo thứ tự nào, chuỗi xử lý vẫn nhân diện tích với ${{ chain.show.size }}$ và {% if chain.show.negative %}lật bức ảnh{% else %}không lật bức ảnh{% endif %}.

## Một hệ số đứng trước ma trận

Phép phóng là ma trận $c\,I$ với $c = {{ chain.show.zoom }}$. Và $c\,I$ nhân với bất kỳ ma trận $A$ nào cũng là $c\,A$: mọi phần tử được nhân với $c$. Nên định thức của phép phóng cho ta một quy tắc về hệ số:

$$
\det(c\,A) = c^2 \det A \qquad \text{với hai hàng và hai cột}
$$

Mỗi cột trong hai cột đều mang hệ số đó, nên hình bình hành dựng trên chúng lớn lên theo cả hai hướng. Với $c = -1$, quy tắc nói $\det(-I) = 1$, không phải $-1$. Đúng vậy: $-I$ là phép quay nửa vòng, và phép quay không lật gì cả.

## Hình elip

Hình tròn có diện tích $\pi \cdot {{ chain.r }}^2 = {{ chain.show.disc_before }}\,\pi$. Ảnh của nó có diện tích

$$
\lvert \det M \rvert \cdot {{ chain.show.disc_before }}\,\pi = {{ chain.show.disc_tex }}
$$

![Hình tròn của bạn, với một chữ F bên trong, và hình elip mà chuỗi xử lý tạo ra từ cả hai. Cạnh hình elip, hình tròn được vẽ lại (nét đứt) theo cùng tỉ lệ: cạnh một hình elip dài, nó có thể chỉ là một vòng nhỏ ở tâm. Chữ F nhỏ ở góc cho biết hình bên trong trông thế nào: {% if chain.show.negative %}bị lật trong hình elip, đó là dấu trừ của $\det M${% else %}bình thường ở cả hai{% endif %}.](figure:disc_to_ellipse)

Hình elip không có đỉnh nào để đưa qua ma trận, và bạn cũng không bao giờ phải tìm các trục của nó hướng về đâu. Định thức nhân diện tích của mọi hình, vì hình nào cũng ghép từ những ô vuông nhỏ.

Diện tích trên giấy không có dấu, nên ở đây chỉ độ lớn của định thức là quan trọng. {% if chain.show.negative %}Dấu trừ của $\det M$ không hiện ra ở đường viền của hình elip. Nó hiện ra ở hình bên trong, vốn bị lật.{% else %}$\det M$ của bạn dương: phép đối xứng đã lật bức ảnh, và ánh xạ $B$ lật nó thêm một lần nữa. Sau hai lần lật, hình bên trong hình elip lại đọc được bình thường.{% endif %}

<!-- page -->

## Thị giác máy tính đọc được gì từ con số này

**Có phải phép đối xứng không?** Ghép các điểm trên một vật thể ở hai khung hình, rồi tìm phép quay khớp nhất giữa chúng. Cách làm thông thường trả về một ma trận giữ nguyên mọi độ dài và mọi góc, và đôi khi ma trận đó có định thức $-1$. Khi đó nó là một phép đối xứng, không phải phép quay: không chuyển động thật nào của một vật rắn tạo ra được nó. Chuyện này xảy ra khi các cặp điểm ghép kém, hoặc khi các điểm gần như thẳng hàng. Vì vậy code kiểm tra dấu định thức của mọi "phép quay" (rotation) mà nó ước lượng, và sửa hoặc loại bỏ những cái bị lật.

**Nó có thu nhỏ không?** Chuỗi xử lý của bạn nhân diện tích với ${{ chain.show.size }}$. {% if chain.show.shrinks -%}
Vậy một pixel của ảnh ra phải đại diện cho ${{ chain.show.per_output }}$ pixel của ảnh nguồn. Một phép biến dạng đọc ảnh nguồn tại một điểm cho mỗi pixel ra sẽ bỏ sót phần lớn số đó, và các hoa văn mịn hiện ra thành những hoa văn chưa từng có (aliasing). Cách chữa là làm mờ ảnh nguồn trước, để mỗi điểm được đọc đã là trung bình của các điểm xung quanh. *Gaussian Pyramid* đã làm vậy cho phép phóng với hệ số $\tfrac{1}{2}$, có định thức $\tfrac{1}{4}$: bốn pixel cho một.
{%- else -%}
Vậy một pixel của ảnh nguồn được trải ra trên ${{ chain.show.size }}$ pixel của ảnh ra, và phép nội suy (interpolation) lấp đầy chúng: không mất gì, mà cũng chẳng được thêm gì. Những chuỗi nguy hiểm là những chuỗi có $\lvert \det M \rvert < 1$. Ở đó một pixel của ảnh ra đại diện cho nhiều pixel của ảnh nguồn, một phép biến dạng đọc ảnh nguồn tại một điểm cho mỗi pixel ra sẽ bỏ sót một số, và ảnh nguồn phải được làm mờ trước. *Gaussian Pyramid* đã làm vậy cho phép phóng với hệ số $\tfrac{1}{2}$, có định thức $\tfrac{1}{4}$: bốn pixel cho một.
{%- endif %}

## Tiếp theo

Một ánh xạ phóng to bao nhiêu mới là một nửa câu chuyện. Vòng lặp tô ảnh ra cần đường quay về.
