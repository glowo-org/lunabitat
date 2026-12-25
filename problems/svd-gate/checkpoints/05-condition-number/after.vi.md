## Thêm một điểm ảnh, nhiễu làm luồng dời đi ít hơn

Từ checkpoint 4, $B^\top B$ có các trị riêng (eigenvalue) ${{ k5.m1 }}$ và ${{ k5.m2 }}$. Căn bậc hai của chúng là các trị kỳ dị (singular value) của $B$:

$$
\kappa(B) = \sqrt{\frac{ {{ k5.m1 }} }{ {{ k5.m2 }} }}{{ k5.kB }}
$$

Điểm ảnh thứ tư, có gradient $g$, cộng thêm $g\,g^\top$ vào ma trận đó:

$$
B_4^\top B_4 = {{ k4.H | tex }} + {{ k5.outer | tex }} = {{ k5.G4 | tex }} \qquad {{ k5.poly }} = {{ k5.factored }}
$$

$$
\kappa(B_4) = \sqrt{\frac{ {{ k5.n1 }} }{ {{ k5.n2 }} }}{{ k5.k4 }}
$$

**Nhiễu (noise).** Luồng bình phương tối thiểu (least-squares flow) của một cửa sổ $M$ là $M^+ b$, nên nhiễu làm nó thay đổi một lượng $\delta f = M^+ \delta b$. Giả nghịch đảo (pseudo-inverse) chia phần của $\delta b$ dọc theo mỗi $u_i$ cho $\sigma_i$. Vậy $\delta f$ dài nhất khi cả $\delta b$ nằm dọc theo $u_i$ ứng với trị kỳ dị nhỏ nhất, và khi đó độ dài của nó là $1 / \sigma_{\min}$: ${{ k5.worst[0] }}$ điểm ảnh với $B$, và ${{ k5.worst[1] }}$ với $B_4$.

![Mọi luồng mà một nhiễu có độ dài 1 có thể cộng thêm vào đáp án của cửa sổ: trái với ba điểm ảnh, phải với bốn điểm ảnh, cùng một tỉ lệ. Cam: hướng mà cửa sổ đọc yếu nhất. Xanh dương: hướng mà nó đọc mạnh nhất.](figure:noise_reach)

Điểm ảnh mới đọc tốt luồng $d$ của checkpoint 4: $(g \cdot d)^2 = {{ k5.sees }}{{ k5.sees_dec }}$, trong khi bình phương của ba số đọc (reading) cũ cộng lại chỉ bằng ${{ k5.m2 }}$. {% if k5.same_weakest %}Dọc theo $d$, bình phương của các số đọc giờ cộng lại bằng ${{ k5.along }}$. Đó là trị riêng nhỏ nhất mới: $d$ vẫn là luồng được đọc yếu nhất, nhưng nó không còn bị bỏ mặc cho nhiễu nữa.{% else %}Dọc theo $d$, bình phương của các số đọc giờ cộng lại bằng {% if not k5.along_exact %}khoảng {% endif %}${{ k5.along }}$. Giờ một luồng khác là luồng được đọc yếu nhất, nhưng ngay cả với luồng đó, chúng cũng cộng lại bằng ${{ k5.n2 }}$, trị riêng nhỏ nhất mới.{% endif %}

**$\kappa$ so sánh điều gì.** Gọi $b = M f$ là các số đọc chính xác của một luồng $f$, không có nhiễu. Chúng dài nhiều nhất là $\sigma_{\max} \lVert f \rVert$, và nhiễu $\delta b$ làm luồng thay đổi nhiều nhất là $\lVert \delta b \rVert / \sigma_{\min}$. Ghép hai điều này lại:

$$
\frac{\lVert \delta f \rVert}{\lVert f \rVert} \le \kappa\,\frac{\lVert \delta b \rVert}{\lVert b \rVert}
$$

Trong trường hợp xấu nhất, sai số một phần trăm ở các số đọc trở thành $\kappa$ phần trăm ở luồng. Cửa sổ thứ nhất của bạn, ở một góc (corner), có $\kappa(A) = \sqrt{ {{ k5.a1 }} / {{ k5.a2 }} }{{ k5.kA }}$.

Lỗi hay gặp ở đây là lấy các trị riêng của $B^\top B$ làm trị kỳ dị. Tỉ số của chúng, ${{ k5.m1 }} / {{ k5.m2 }}{% if k5.squared %} = {{ k5.squared }}{% endif %}{{ k5.squared_dec }}$, là $\kappa(B)^2$. Đó cũng là một số điều kiện (condition number): số điều kiện của $B^\top B$, ma trận của hệ phương trình chuẩn (normal equations).

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *How Much an Error Grows*.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *The singular value decomposition*.

Tiếp nối từ đây là khối *Covariance and principal components* của lộ trình xác suất, tức hiệp phương sai và các thành phần chính, bắt đầu với bài *The Shape of a Cloud*. Hãy nhìn lại đầu mũi tên của ba gradient trong cửa sổ thứ nhất, như một đám điểm trong mặt phẳng. $A^\top A$ cho biết đám điểm đó trải rộng bao nhiêu theo mỗi hướng: nhiều nhất dọc theo $v_1$, nơi tổng bình phương bằng $\sigma_1^2$, và ít nhất dọc theo $v_2$. Khối đó hỏi đúng điều này với một đám điểm bất kỳ. Nó đo từ trung bình của đám điểm, và lấy trung bình của các bình phương chứ không phải tổng của chúng.
