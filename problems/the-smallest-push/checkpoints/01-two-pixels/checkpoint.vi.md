---
title: Hai điểm ảnh
label_slopes: "Gradient của $z = {{ show.f }}$ tại $a = {{ show.a }}$ và $b = {{ show.b }}$: độ dốc theo $a$ ở ô trên, độ dốc theo $b$ ở ô dưới"
---
{% if show.stop -%}
Ảnh của bạn chụp một biển báo dừng, và mạng cũng nói vậy: điểm số (score) là ${{ show.z0 }}$.
{%- else -%}
Ảnh của bạn chụp một biển báo, nhưng không phải biển báo dừng, và mạng cũng nói vậy: điểm số (score) là ${{ show.z0 }}$.
{%- endif %} Hãy bắt đầu với chỉ hai điểm ảnh (pixel) của nó. Mọi điểm ảnh khác đều **đứng yên**: chúng giữ nguyên mức xám của mình. Mức xám của hai điểm ảnh này gọi là $a$ và $b$.

![Ảnh của bạn, rộng 32 điểm ảnh và cao 32 điểm ảnh, và hai điểm ảnh được phép thay đổi.](figure:your_photo)

Khi mọi mức xám khác được giữ cố định, điểm số chỉ phụ thuộc vào hai con số. Với mạng này, nó là

$$
z = {{ show.f }}
$$

Mỗi điểm ảnh trong hai điểm này ảnh hưởng nhiều đến đâu? Hãy hỏi từng điểm một. Cho $b$ đứng yên, và chỉ thay đổi $a$. Khi đó điểm số phụ thuộc vào một con số, và nó có một độ dốc (slope) tại mức xám trong ảnh của bạn, như trong *Contrast Is a Slope*. Độ dốc này gọi là **đạo hàm riêng (partial derivative)** của $z$ theo $a$, và được viết là $\frac{\partial z}{\partial a}$.

Điểm ảnh kia có độ dốc của riêng nó, $\frac{\partial z}{\partial b}$. Ở đó $a$ đứng yên, và chỉ $b$ thay đổi.

Ghép hai độ dốc lại thành một mũi tên, bạn có **gradient** của điểm số:

$$
\nabla z = \left( \frac{\partial z}{\partial a},\ \frac{\partial z}{\partial b} \right)
$$

## Cần nộp

Gradient của điểm số tại các mức xám trong ảnh của bạn, $a = {{ show.a }}$ và $b = {{ show.b }}$: độ dốc theo $a$ ở ô trên, độ dốc theo $b$ ở ô dưới. Độ dốc là số âm khi điểm số giảm trong lúc điểm ảnh sáng lên.
