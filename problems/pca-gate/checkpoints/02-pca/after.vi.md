## Đường thẳng mà dọc theo đó cụm trải rộng nhất

Phương sai (variance) của các số đo (score) dọc theo một vectơ đơn vị $d$ là $d^\top C\,d$. Nó lớn nhất dọc theo vectơ riêng (eigenvector) đơn vị của $C$ ứng với trị riêng (eigenvalue) lớn nhất, và ở đó nó bằng chính trị riêng ấy. Ma trận $C$ của bạn có

$$
\det(C - \lambda I) = \lambda^2 - {{ sh.tr }}\lambda + {{ sh.det }} = (\lambda - {{ sh.l1 }})(\lambda - {{ sh.l2 }})
$$

$$
\lambda_1 = {{ sh.l1 }}, \ q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ sh.l2 }}, \ q_2 = {{ sh.q2 }}
$$

Tổng phương sai (total variance) là tổng các phần tử trên đường chéo của $C$, và hai trị riêng cộng lại cũng được đúng số đó, ${{ sh.total }}$. Vậy

$$
\text{tỉ lệ của } q_1 = \frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{ {{ sh.l1 }} }{ {{ sh.total }} }{% if sh.share_reduced %} = {{ sh.share }}{% endif %} {% if sh.percent_exact %}={% else %}\approx{% endif %} {{ sh.percent }}\%
$$

Nhìn từ trung bình, điểm ảnh của bạn nằm ở $p - \mu = {{ sh.off }}$. Số đo của nó là tích vô hướng (dot product) của vectơ này với $q_1$, và điểm ảnh dựng lại là trung bình cộng với số đo nhân $q_1$:

$$
z = q_1 \cdot (p - \mu) = {{ sh.z }} \qquad \hat p = \mu + z\,q_1 = {{ sh.mean }} {% if sh.along < 0 %}-{% else %}+{% endif %} {{ sh.step_size }} {{ sh.t_col }} = {{ sh.back }}
$$

![Đường thẳng qua $\mu$ dọc theo $q_1$, điểm ảnh $p$ của bạn (hình vuông) và điểm ảnh dựng lại $\hat p$ (điểm rỗng). Đoạn thẳng nối hai điểm là phần mà số đo không giữ được.](figure:rebuilt)

Với bộ theo dõi (tracker), chỉ một con số ${{ sh.z_said }}$ đứng thay cho cả điểm ảnh: nó cho biết điểm ảnh nằm ở đâu dọc theo cụm. Phần bị mất là phần của $p - \mu$ dọc theo $q_2$, ở đây dài ${{ sh.err }}$ đơn vị sắc độ (chroma). Tính trên cả cụm, phần bị mất đó có phương sai $\lambda_2 = {{ sh.l2 }}$, còn các số đo giữ được {% if not sh.percent_exact %}khoảng {% endif %}${{ sh.percent }}\%$ của tổng.

Lỗi hay gặp ở đây là dùng luôn vectơ riêng vừa giải ra từ hệ phương trình, $({{ sh.t | join(', ') }})$, trong khi nó có độ dài ${{ sh.root }}$ chứ không phải 1. Khi đó tích vô hướng và bước đi dọc theo đường thẳng đều dài gấp ${{ sh.root }}$ lần mức đúng, và điểm ảnh dựng lại rơi vào ${{ sh.far }}$: cách trung bình xa gấp ${{ sh.times }}$ lần mức đúng.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Fewer Numbers per Point*.

## Tiếp theo

Vẫn cụm đó, và hai điểm ảnh của một khung hình mới. Điểm ảnh nào trong hai điểm đó là của vật?
