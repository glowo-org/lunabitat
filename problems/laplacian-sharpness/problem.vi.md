Bức ảnh này có nét không? Bộ lấy nét tự động (autofocus) hỏi câu này trong lúc ống kính di chuyển. Một chương trình sắp xếp ảnh của bạn cũng hỏi đúng câu đó, để bỏ đi những tấm bị mờ. Cả hai đều cần một con số cho mỗi ảnh: lớn khi ảnh nét, nhỏ khi ảnh mờ.

**Hãy nhìn một cạnh (edge).** Bên trái, tối chuyển sang sáng ngay từ một pixel sang pixel kế tiếp. Bên phải là chính cạnh đó sau khi bị làm mờ (blur), và sự thay đổi trải ra trên vài pixel.

![Một hàng pixel cắt ngang một cạnh; các hàng phía trên và phía dưới cũng giống hệt. Dưới mỗi pixel là đáp ứng của nó với Laplacian. Hai pixel ở hai đầu không có đáp ứng, vì thiếu một pixel kề.](figure:one_edge)

**Laplacian** là một bộ lọc (filter) nhỏ, so sánh mỗi pixel với các pixel kề nó. Ở cạnh nét, **đáp ứng** (response) của nó là một số dương lớn ở phía tối và một số âm cũng lớn như vậy ở phía sáng. Ở cạnh mờ, các đáp ứng nhỏ hơn ba lần.

Vậy ảnh nét có một số đáp ứng nằm xa 0, còn ở ảnh mờ thì mọi đáp ứng đều gần 0. **Phương sai** (variance) đo độ phân tán này: với sáu đáp ứng trong hình, nó bằng $0.12$ ở bên trái và khoảng $0.013$ ở bên phải. Trung bình thì không giúp được gì ở đây: số dương và số âm triệt tiêu nhau, nên nó bằng 0 với cả hai cạnh.

**Đáp ứng.** Cộng bốn pixel kề của một pixel (trên, dưới, trái, phải), rồi trừ đi chính pixel ở giữa bốn lần:

$$
r = \text{up} + \text{down} + \text{left} + \text{right} - 4 \cdot \text{centre}
$$

Cũng phép tính đó, viết thành một kernel 3×3, gọi là **kernel Laplacian**, với số $-4$ đặt lên pixel đang xét:

$$
\begin{bmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{bmatrix}
$$

Đáp ứng bằng 0 khi pixel bằng trung bình của bốn pixel kề nó.

![Kernel đặt ở ba chỗ, với đáp ứng ghi bên dưới. Bốn pixel kề (xanh dương) được cộng vào, pixel ở giữa (cam) bị trừ đi bốn lần, còn các góc không được tính.](figure:three_places)

Chỗ phẳng cho 0. Chỗ dốc đều cũng cho 0: pixel kề bên trái tối hơn bao nhiêu thì pixel kề bên phải sáng hơn bấy nhiêu. Sát một bước nhảy, một pixel kề sáng hơn hẳn mà không có pixel kề nào tối hơn, nên đáp ứng khác 0: $0.2 + 0.2 + 0.2 + 0.8 - 4 \cdot 0.2 = 0.6$.

**Chỉ lấy các pixel bên trong.** Một pixel ở biên ảnh bị thiếu pixel kề. Đừng đệm (pad) thêm cho ảnh: chỉ dùng các pixel **bên trong** (interior), tức là các hàng $1, \dots, H-2$ và các cột $1, \dots, W-2$. Như vậy mỗi ảnh có $N = (H-2)(W-2)$ đáp ứng $r_1, \dots, r_N$.

**Phương sai nào.** Với mỗi ảnh, trả về **phương sai tổng thể** (population variance) của các đáp ứng, tức là chia cho số lượng $N$, không phải cho $N - 1$:

$$
\frac{1}{N} \sum_{k=1}^{N} (r_k - \bar r)^2, \qquad \bar r = \frac{1}{N} \sum_{k=1}^{N} r_k
$$

Ảnh 3×3 chỉ có một đáp ứng, nên phương sai của nó bằng 0.

## Nhiệm vụ

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` có kích thước `(B, H, W)`, giá trị trong $[0, 1]$, $1 \le B \le 50$, $3 \le H, W \le 1024$.
- Trả về một mảng `(B,)`: phương sai Laplacian của từng ảnh.

## Ví dụ

```python
flat = np.full((5, 5), 0.5)
checker = (np.indices((5, 5)).sum(0) % 2).astype(float)
solve(np.stack([flat, checker]))   # [0, 15.802…]
```

Mọi đáp ứng của `flat` đều bằng 0, nên phương sai của nó bằng 0. Ảnh thứ hai, `checker`, thay đổi ở từng pixel:

![Bên trái là `checker`, các pixel bên trong nằm trong khung. Bên phải là đáp ứng của chúng: năm số $+4$ và bốn số $-4$.](figure:interior_of_example)

Trung bình của các đáp ứng là $\bar r = (5 \cdot 4 - 4 \cdot 4)/9 = 4/9$, không phải 0. Mọi $r_k^2$ đều bằng 16, và phương sai bằng trung bình của các bình phương trừ đi bình phương của trung bình: $16 - (4/9)^2 = 15.802\ldots$

## Ghi chú

Bạn không cần vòng lặp. Tất cả pixel kề phía trên của các pixel bên trong, gộp lại, là một lát cắt (slice) của ảnh, lệch đi một hàng; ba hướng còn lại cũng tương tự. Bốn lát cắt có cùng kích thước với phần bên trong, nên bạn có thể kết hợp trực tiếp cả năm, cho cả batch cùng một lúc.

Con số này còn phụ thuộc vào cảnh chụp: một bức ảnh nét chụp bức tường trơn có ít cạnh nên điểm thấp. Vì vậy hãy so sánh các ảnh chụp cùng một cảnh, như autofocus vẫn làm.
