## Một điểm ảnh, nhiều cách đi

Bước thứ ba của bạn cũng là một đường đi dọc theo hai bước đầu, nên ba bước tạo được một vòng kín:

$$
b_3 = {{ k2.third }} \qquad \text{hay} \qquad {{ k2.loop }} = 0
$$

Một bước dọc theo $b_3$ thay được cho $\alpha$ bước dọc theo $b_1$ và $\beta$ bước dọc theo $b_2$. Vậy với ${{ t }}$ bước dọc theo $b_3$, hãy bớt ${{ k2.t }}$ lần $(\alpha, \beta)$ khỏi toạ độ cũ:

$$
r_1 = c_1 - {{ k2.t }}\,\alpha = {{ k2.r_work[0] }} = {{ k2.recipe[0] }} \qquad r_2 = c_2 - {{ k2.t }}\,\beta = {{ k2.r_work[1] }} = {{ k2.recipe[1] }}
$$

Chỗ dễ sai là để nguyên $c_1$ và $c_2$ như cũ: đường đi đó kết thúc ở $q + {{ k2.t }}\,b_3$.

![Hai đường đi từ $o$ tới điểm ảnh $q$ của bạn. Trái: toạ độ ở checkpoint 1. Phải: cách đi của bạn, bắt đầu dọc theo $b_3$.](figure:two_recipes)

Số ${{ t }}$ không có gì đặc biệt. Với mỗi số bước $s$ dọc theo $b_3$ đều có một cách đi:

$$
\begin{bmatrix} r_1 \\ r_2 \\ r_3 \end{bmatrix} = {{ k2.base | tex }} + s\,{{ k2.null | tex }}
$$

Đây chính là đường thẳng nghiệm trong *None, One or a Line of Them*: một nghiệm cộng với [không gian null (null space)](concept:rank-nullspace) của ma trận có các cột $b_1$, $b_2$, $b_3$. Vòng kín của bạn sinh ra không gian null đó.

## Thế nào là một cơ sở

Một bộ các bước cho mỗi điểm đúng một địa chỉ khi nó làm được hai việc.

- **Tới được mọi nơi.** Hai bước nằm trên cùng một đường thẳng thì không: chúng chỉ tới được các điểm của đường thẳng đó.
- **Không tạo được vòng kín.** Nếu có một vòng kín, ta cộng thêm nó vào cách đi nào cũng được, nên mỗi điểm có vô số cách đi.

Một **cơ sở (basis)** của một không gian là một bộ vectơ làm được cả hai việc: chúng độc lập tuyến tính, và các tổ hợp của chúng cho ra cả không gian.

Mọi cơ sở của mặt phẳng đều có đúng hai vectơ: một vectơ thì không tới được hết, còn ba vectơ thì luôn tạo được vòng kín. Con số này là **số chiều (dimension)** của mặt phẳng. Không gian quanh ta có số chiều là 3.

Hai bước bất kỳ trong ba bước của bạn đều là một cơ sở, và mỗi cặp cho điểm ảnh của bạn một bộ toạ độ khác:

$$
q - o = {{ k2.in12 }} = {{ k2.in13 }} = {{ k2.in23 }}
$$

Đổi cơ sở thì vectơ vẫn nằm nguyên chỗ cũ. Chỉ có toạ độ của nó thay đổi.

## Tiếp theo

Checkpoint tiếp theo dùng một cơ sở của không gian ba chiều, và các vectơ của nó không phải là bước trên một tấm bảng: chúng là những ngọn đèn.
