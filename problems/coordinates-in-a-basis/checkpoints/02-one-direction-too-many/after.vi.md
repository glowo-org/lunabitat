## Bước thứ ba, viết qua hai bước đầu

Phương trình $\alpha\,b_1 + \beta\,b_2 = b_3$ lại là hệ của checkpoint 1, với $b_3$ ở chỗ của $q - o$:

$$
{{ k2.eq_x }} \qquad {{ k2.eq_y }}
$$

Nghiệm của nó là $\alpha = {{ k2.dep[0] }}$ và $\beta = {{ k2.dep[1] }}$. Vậy $\alpha$ và $\beta$ là toạ độ của $b_3$ trong cơ sở $b_1$, $b_2$, và ba bước của bạn cho phép vòng kín này:

$$
{{ k2.loop }} = 0
$$

![Vòng kín của ba bước của bạn: dọc theo $b_1$, dọc theo $b_2$, rồi một bước lùi dọc theo $b_3$, và đường đi quay về $o$.{% if k2.parts %} Mũi tên ngắn là một phần của một bước.{% endif %}](figure:your_loop)

## Một điểm ảnh, nhiều cách đi

Mỗi bước dọc theo $b_3$ bằng đúng $\alpha$ bước dọc theo $b_1$ và $\beta$ bước dọc theo $b_2$. Vậy với ${{ t }}$ bước dọc theo $b_3$, hãy bớt ${{ k2.t }}$ lần $(\alpha, \beta)$ khỏi toạ độ cũ:

$$
r_1 = c_1 - {{ k2.t }}\,\alpha = {{ k2.r_work[0] }} = {{ k2.recipe[0] }} \qquad r_2 = c_2 - {{ k2.t }}\,\beta = {{ k2.r_work[1] }} = {{ k2.recipe[1] }}
$$

![Hai đường đi từ $o$ tới điểm ảnh $q$ của bạn. Trái: toạ độ của checkpoint 1, chỉ dọc theo $b_1$ và $b_2$. Phải: cách đi của bạn, đi dọc theo $b_3$ trước, rồi dọc theo $b_1$ và $b_2$.](figure:two_recipes)

Số ${{ t }}$ không có gì đặc biệt. Với mỗi số bước $s$ dọc theo $b_3$ có một cách đi:

$$
\begin{bmatrix} r_1 \\ r_2 \\ r_3 \end{bmatrix} = {{ k2.base | tex }} + s\,{{ k2.null | tex }}
$$

Bạn đã thấy dạng này rồi. Đặt ba bước cạnh nhau làm các cột của một ma trận. Khi đó một cách đi là một nghiệm của một hệ có hai phương trình và ba ẩn:

$$
\begin{bmatrix} b_1 & b_2 & b_3 \end{bmatrix} r = q - o
$$

*None, One or a Line of Them* đã tìm ra rằng các nghiệm của một hệ như vậy là một nghiệm cộng với không gian null (null space) của ma trận. Ở đây ma trận có ba cột và hạng 2, nên không gian null của nó là một đường thẳng. Vectơ $({{ k2.null | join(', ') }})$ sinh ra đường thẳng đó, và nó chính là vòng kín của bạn: đi theo nó, bạn quay về đúng chỗ xuất phát.

## Điều gì làm nên một cơ sở

Một bộ các bước phải làm được hai việc thì mỗi điểm mới có đúng một địa chỉ.

- **Tới được mọi nơi.** Quá ít bước thì hỏng việc này. Hai vectơ trên cùng một đường thẳng chỉ tới được đường thẳng đó, như bạn đã thấy khi kéo hai mũi tên chập vào nhau.
- **Không cho phép vòng kín nào.** Quá nhiều bước thì hỏng việc này. Một vòng kín có thể cộng thêm vào bất kỳ cách đi nào, nên mỗi điểm có vô số cách đi.

Một **cơ sở (basis)** của một không gian là một bộ vectơ làm được cả hai: các vectơ độc lập tuyến tính, và các tổ hợp của chúng cho ra cả không gian. Các con số trong cách đi duy nhất của một vectơ là **toạ độ (coordinates)** của nó trong cơ sở đó.

Với mặt phẳng, mọi cơ sở có đúng hai vectơ. Một vectơ thì tới được quá ít, còn ba vectơ thì luôn cho phép một vòng kín. Con số này là **số chiều (dimension)** của mặt phẳng. Không gian có số chiều 3. Không gian null ở trên, một đường thẳng, có số chiều 1: một vectơ là một cơ sở của nó.

Bỏ đi một trong ba bước của bạn, phần còn lại lại là một cơ sở, vì không có hai bước nào của bạn nằm trên cùng một đường thẳng. Mỗi cặp như vậy cho điểm ảnh của bạn một bộ toạ độ khác:

$$
q - o = {{ k2.in12 }} = {{ k2.in13 }} = {{ k2.in23 }}
$$

Lần nào điểm ảnh cũng vẫn là nó. Chỉ có lưới thay đổi.

## Hai chỗ dễ sai

- **Các bước dọc theo $b_3$ được cộng vào, thay vì bớt đi.** Cách đi $c + {{ k2.t }}\,(\alpha, \beta)$, với ${{ t }}$ là số thứ ba, dẫn tới điểm $({{ k2.plus_end | join(', ') }})$. Nó lệch khỏi $q$ một đoạn $2 \cdot {{ k2.t }}\,b_3$.
- **Toạ độ cũ được giữ nguyên.** Cách đi $({{ k1.c | join(', ') }}, {{ t }})$ đi tới $q$ rồi đi tiếp dọc theo $b_3$: nó kết thúc ở $({{ k2.same_end | join(', ') }})$.

Trong cả hai trường hợp, đi xuôi theo cách đi là thấy ngay chỗ sai.

## Tiếp theo

Trong mặt phẳng, bạn nhìn là thấy các bước có tạo thành một cơ sở hay không. Checkpoint tiếp theo dùng một cơ sở của không gian, và các vectơ của nó không phải là bước trên một cái bảng: chúng là những ngọn đèn.
