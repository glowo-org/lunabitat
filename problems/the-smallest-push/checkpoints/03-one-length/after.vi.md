## {% if show.stop %}Ngược hướng gradient{% else %}Cùng hướng gradient{% endif %}

Tính theo độ dốc (slope), một cú đẩy (push) làm điểm số (score) thay đổi một lượng bằng tích vô hướng (dot product) của nó với gradient. Tích vô hướng là hai độ dài nhân với nhau, rồi nhân với cosin của góc $\theta$ giữa hai mũi tên:

$$
\text{thay đổi của } z = \lVert \nabla z \rVert \cdot {{ show.L }} \cdot \cos\theta, \qquad \lVert \nabla z \rVert = \sqrt{ {{- show.squares -}} } = {{ show.size }}
$$

Cả hai độ dài đều cố định, nên bạn chỉ chọn được góc. {% if show.stop -%}
Điểm số giảm nhiều nhất khi $\cos\theta = -1$: cú đẩy ngược hướng gradient. Vậy hãy quay ngược gradient lại, và cho nó độ dài ${{ show.L }}$:
{%- else -%}
Điểm số tăng nhiều nhất khi $\cos\theta = 1$: cú đẩy cùng hướng gradient. Vậy hãy giữ hướng của gradient, và cho nó độ dài ${{ show.L }}$:
{%- endif %}

$$
\Delta a = {{ show.push_f[0] }} {{ show.push[0] }} \qquad\qquad \Delta b = {{ show.push_f[1] }} {{ show.push[1] }}
$$

![Cú đẩy của bạn (xanh lá) và hướng của gradient (tím). Theo hướng vuông góc với chúng, điểm số giữ nguyên (nét đứt). Điểm rỗng chỉ thay đổi điểm ảnh {{ show.steeper }}.](figure:best_push)

Vậy mũi tên của các độ dốc cho bạn biết ba điều cùng một lúc. Điểm số tăng nhanh nhất khi đi cùng hướng với nó, giảm nhanh nhất khi đi ngược hướng, và giữ nguyên khi đi vuông góc với nó.

## Không chỉ riêng điểm ảnh {{ show.steeper }}

Lỗi hay gặp là dồn cả độ dài vào điểm ảnh (pixel) ảnh hưởng nhiều hơn. Cách đó làm điểm số thay đổi ${{ show.L }} \cdot {{ show.steep }} = {{ show.alone }}$. Cú đẩy của bạn làm nó thay đổi ${{ show.L }} \cdot {{ show.size }} = {{ show.moves }}$. Hãy nhìn đường tròn ở gần điểm rỗng: đi dọc theo nó một đoạn ngắn về phía cú đẩy của bạn, và điểm ảnh {{ show.steeper }} gần như không mất gì, trong khi điểm ảnh kia đã góp sức.

## Tiếp theo

Muốn mạng nói khác đi, điểm số phải {% if show.stop %}giảm từ ${{ show.z0 }}$ xuống 0{% else %}tăng từ ${{ show.z0 }}$ lên 0{% endif %}. Tính theo độ dốc, để làm được vậy, ngay cả cú đẩy tốt nhất cũng cần độ dài $\frac{ {{- show.z -}} }{ {{- show.size -}} } {{ show.need }}$. Điểm ảnh {{ show.steeper }} sẽ phải {% if show.darker %}tối đi{% else %}sáng lên{% endif %} {% if show.about %}khoảng {% endif %}${{ show.large }}$. Mức xám của nó là ${{ show.grey }}$, mà mức xám thì phải nằm từ 0 đến 1. Vậy ảnh của bạn không có đủ chỗ cho cú đẩy này.

Nhưng 1022 điểm ảnh còn lại vẫn đang đứng yên. Bây giờ tất cả đều được phép thay đổi, mỗi điểm chỉ một chút, đến mức không ai nhìn ra.
