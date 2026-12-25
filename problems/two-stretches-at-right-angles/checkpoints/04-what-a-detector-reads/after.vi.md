## Hai con số, ba loại cửa sổ

$$
M_A: \ \lambda = {{ lamsA | join(',\\ ') }} \qquad\qquad M_B: \ \lambda = {{ lamsB | join(',\\ ') }}
$$

Chỉ một gradient $g$ thì có tensor là $g g^\top$. Vậy lớp (layer) $\lambda_1 q_1 q_1^\top$ là tensor của một gradient duy nhất dọc theo $q_1$, dài $\sqrt{\lambda_1}$, và một cửa sổ có cùng $M$ với hai gradient vuông góc với nhau, dài $\sqrt{\lambda_1}$ và $\sqrt{\lambda_2}$.

![Một cửa sổ phẳng, cửa sổ ${{ edge_name }}$ và cửa sổ ${{ corner_name }}$ của bạn. Dưới mỗi cửa sổ là hai gradient vuông góc với nhau có cùng tensor cấu trúc với nó, dài $\sqrt{\lambda_1}$ (xanh dương) và $\sqrt{\lambda_2}$ (cam).{% if edge == 'pure' %} Ở cửa sổ ${{ edge_name }}$, gradient thứ hai có độ dài 0.{% endif %} Cả ba được vẽ cùng một tỉ lệ.](figure:flat_edge_corner)

- **Cả hai trị riêng (eigenvalue) đều nhỏ**: cửa sổ phẳng (flat). Trong đó hầu như không có gì thay đổi, theo bất kỳ hướng nào.
- **Một lớn, một {% if edge_lams[1] == 0 %}bằng 0{% else %}gần bằng 0{% endif %}**: một cạnh (edge), như cửa sổ ${{ edge_name }}$ của bạn. {% if edge_lams[1] == 0 %}Mọi gradient của nó nằm trên cùng một đường thẳng{% else %}Các gradient của nó gần như nằm trên cùng một đường thẳng{% endif %}, nên cửa sổ có thể trượt dọc theo cạnh mà trông vẫn như cũ.
- **Cả hai đều lớn**: một góc (corner), như cửa sổ ${{ corner_name }}$ của bạn. Độ sáng thay đổi theo hai hướng, nên cửa sổ dời đi hướng nào cũng nhận ra được.

Vậy trị riêng nhỏ hơn cho biết có hướng thứ hai hay không. Shi–Tomasi cho cửa sổ ${{ corner_name }}$ điểm ${{ corner_lams[1] }}$, còn cửa sổ ${{ edge_name }}$ chỉ được ${{ edge_lams[1] }}$.

## Harris, không cần trị riêng

Tổng các trị riêng là vết (trace) và tích của chúng là định thức (determinant), như trong *Directions That Stay*, và $R$ chỉ gồm đúng hai thứ này:

$$
R = \det M - k\,(\operatorname{tr} M)^2
$$

$$
R_A = {{ detA }} - \tfrac{1}{20} \cdot {{ trA }}^2 = {{ RA }} \qquad\qquad R_B = {{ detB }} - \tfrac{1}{20} \cdot {{ trB }}^2 = {{ RB }}
$$

$R$ dương và lớn ở góc, âm ở cạnh, và gần 0 trong cửa sổ phẳng. Nó tính được từ bốn phần tử của $M$ mà không cần căn bậc hai, và nhờ vậy đỡ được nhiều phép tính khi mỗi điểm ảnh của bức ảnh có một cửa sổ riêng. *Harris Corner Response* tính chính $R$ này cho cả một bức ảnh.

## Lỗi hay gặp

Trị riêng lớn hơn không dùng làm điểm số được. Cạnh của bạn có $\lambda_1 = {{ edge_lams[0] }}$, còn góc của bạn chỉ có $\lambda_1 = {{ corner_lams[0] }}$: tính theo số đó thì cạnh sẽ thắng. $\lambda_1$ lớn chỉ cho biết là trong cửa sổ có gì đó, không hơn.

## Luyện gì tiếp theo

Một ma trận đối xứng (symmetric matrix) là hai phép kéo giãn vuông góc với nhau, và với tensor cấu trúc (structure tensor), hai hệ số cho biết đó là cửa sổ phẳng, cạnh hay góc. *Bowl, Trough or Saddle* vẽ cũng ma trận đó thành một mặt cong, và cho thấy vì sao trên một cạnh, việc tìm điểm khớp lại kém chính xác theo một hướng.
