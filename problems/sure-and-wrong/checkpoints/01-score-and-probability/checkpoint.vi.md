---
title: Điểm số và xác suất
label_z: "Điểm số $z$ của ảnh thứ nhất, khi $p = {{ show.p0 }}$"
label_p2: "Xác suất mà ảnh thứ nhất nhận được sau khi điểm số của nó tăng thêm $\ln {{ k0 }}$"
label_grow: "Điểm số của ảnh thứ hai phải tăng thêm bao nhiêu để xác suất của nó đi từ ${{ show.start }}$ đến ${{ show.goal }}$"
---
Mạng cho một bức ảnh điểm số (score) $z$. **Hàm sigmoid**, viết là $\sigma$, biến nó thành xác suất có chim:

$$
p = \sigma(z) = \frac{1}{1 + e^{-z}}
$$

Ở đây $e \approx 2.718$, và $e^{-z} = \frac{1}{e^z}$ luôn lớn hơn 0. Vì vậy $p$ luôn nằm giữa 0 và 1, dù điểm số là bao nhiêu.

![Hàm sigmoid. Đường nét đứt nằm ở mức xác suất của ảnh thứ nhất.](figure:your_probability)

Đôi khi bạn biết xác suất, và muốn tìm điểm số. Để đi ngược lại, bạn cần **logarit tự nhiên (natural logarithm)** $\ln$. Nó là phép ngược của hàm mũ, và nó biến tích thành tổng:

$$
\ln(e^x) = x \qquad e^{\ln a} = a \qquad \ln(a \cdot b) = \ln a + \ln b
$$

Vậy $\ln 100$ là số mũ biến $e$ thành 100: $e^{4.605} \approx 100$, nên $\ln 100 \approx 4.605$.

## Hai bức ảnh

- Với ảnh thứ nhất, mạng cho xác suất ${{ show.p0 }}$. Sau đó mạng được huấn luyện thêm một chút, và điểm số của ảnh này tăng thêm $\ln {{ k0 }}$.
- Ảnh thứ hai có chim, nhưng mạng chỉ cho nó xác suất ${{ show.start }}$. Sau khi huấn luyện thêm, xác suất đó phải là ${{ show.goal }}$.

## Cần nộp

- Điểm số của ảnh thứ nhất, trước khi nó tăng.
- Xác suất của ảnh thứ nhất, sau khi điểm số của nó tăng thêm $\ln {{ k0 }}$.
- Điểm số của ảnh thứ hai phải tăng thêm bao nhiêu để đưa xác suất của nó từ ${{ show.start }}$ đến ${{ show.goal }}$.

Bạn có thể gõ logarit như `ln(7/20)`.

<!-- hints -->
Với ảnh thứ nhất, $e^{-z}$ bằng bao nhiêu?

<!-- hint -->
Điểm số tăng thêm $\ln {{ k0 }}$: $e^{-z}$ thay đổi ra sao?
<!-- /hints -->
