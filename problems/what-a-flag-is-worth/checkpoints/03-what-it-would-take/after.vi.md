## Bắt đầu từ số cờ bạn muốn có

Lại lấy 10 000 ảnh được đăng lên. Bộ lọc (filter) mới gắn cờ (flag) {{ three.right }} trong {{ one.generated }} ảnh do AI tạo, như trước. Nó càng gắn cờ nhiều ảnh thật thì tỉ lệ cờ đúng càng nhỏ. Vậy ở mức giới hạn, {{ three.right }} ảnh này chiếm chính xác {{ want }}% tổng số cờ:

$$
\frac{ {{- three.m.right -}} }{ {{- three.m.want -}} } = {{ three.m.flags }} \text{ cờ} \qquad {{ three.m.flags }} - {{ three.m.right }} = {{ three.m.wrong }} \text{ cờ trên ảnh thật}
$$

Có {{ one.real }} ảnh thật, nên trong mỗi 1 000 ảnh thật, số ảnh mà bộ lọc được phép gắn cờ là

$$
1000 \cdot \frac{ {{- three.m.wrong -}} }{ {{- one.m.real -}} } = {{ three.m.need }} {{ three.m.need_is }}
$$

![Trên trang thứ nhất, một cờ đáng tin đến đâu khi bộ lọc gắn cờ ít hay nhiều ảnh thật hơn. Xám: bộ lọc cũ. Xanh lá: bộ lọc mới.](figure:worth_by_mistakes)

Hãy đi theo đường cong từ bên trái. Khi bộ lọc không nhầm lần nào, mọi cờ đều đúng. Nhưng chỉ cần nhầm vài ảnh trong mỗi 1 000 ảnh thật là đường cong đã tụt xuống, vì gần như mọi ảnh được đăng lên đều là ảnh thật.

Hay là để bộ lọc tìm ra nhiều ảnh do AI tạo hơn? Nếu nó tìm ra tất cả {{ one.generated }} ảnh đó, và vẫn nhầm nhiều như bộ lọc cũ, thì tỉ lệ cờ đúng là ${{ one.m.generated }} / ({{ one.m.generated }} + {{ one.m.wrong }}) {{ three.m.all_found_is }}$. Như vậy vẫn nhỏ hơn {{ three.want }}. **Khi bạn tìm một thứ hiếm, chính những lần nhầm trên mọi thứ khác quyết định một dấu hiệu (sign) đáng tin đến đâu.**

## {{ three.may }}% của cái gì?

Điều kiện cho phép {{ three.may }}% số cờ bị sai. Lỗi hay gặp là để bộ lọc gắn cờ {{ three.may }}% số ảnh thật, tức là {{ three.slip }} ảnh trong mỗi 1 000 ảnh. Nhưng tỉ lệ thứ nhất tính trên {{ three.flags }} ảnh có cờ, còn tỉ lệ thứ hai tính trên {{ one.real }} ảnh thật.

## Tiếp theo

Đến giờ, dấu hiệu đến từ một chương trình, và có hai nguyên nhân (cause) có thể xảy ra. Bây giờ nó đến từ con người, và có ba nguyên nhân.
