"""low-rank-approximation: the closest matrix of rank k, from the k largest singular values, and the error the dropped ones leave."""
from draw import matrix, row

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Low-rank approximation", "vi": "Xấp xỉ hạng thấp (low-rank approximation)"}
ALSO = ["truncated SVD", "rank-k approximation", "best rank-k approximation", "closest rank-k matrix", "Eckart-Young theorem",
        "reduced rank"]

TEXT = {
    "en": r"""The **low-rank approximation** of a matrix $A$ is the matrix closest to $A$ among those of a smaller [rank](concept:null-space) $k$.

The [singular value decomposition](concept:svd) $A = U \Sigma V^\top$ gives it. Keep the $k$ largest singular values in $\Sigma$ and set the others to 0. $A$ is a sum of layers, each one column times one row, and you keep the $k$ strongest:

$$
A_k = \sigma_1\,u_1 v_1^\top + \dots + \sigma_k\,u_k v_k^\top
$$

![This $A$ has $\sigma_1 = 3$ and $\sigma_2 = 1$. Its first layer is $A_1$, the closest matrix of rank 1.](figure:layers)

**The error** comes from the dropped singular values alone:

$$
\lVert A - A_k \rVert_F = \sqrt{\sigma_{k+1}^2 + \sigma_{k+2}^2 + \dots}
$$

$\lVert \cdot \rVert_F$, the **Frobenius norm**, is the root of the sum of all squared entries. Here it is $\sqrt{4 \cdot 0.5^2} = 1 = \sigma_2$. No matrix of rank $k$ has a smaller error (Eckart and Young). Measured by the largest stretch of $A - A_k$ (the **spectral norm**), $A_k$ is the closest too, with the error $\sigma_{k+1}$.

**The trap.** $A_k$ has as many entries as $A$. It is cheaper only if you store the $k$ columns and $k$ rows of its layers.""",
    "vi": r"""**Xấp xỉ hạng thấp (low-rank approximation)** của ma trận $A$ là ma trận gần $A$ nhất trong số các ma trận có [hạng (rank)](concept:null-space) $k$ nhỏ hơn.

[Phân tích trị kỳ dị (SVD)](concept:svd) $A = U \Sigma V^\top$ cho ta ma trận đó. Giữ lại $k$ trị kỳ dị (singular value) lớn nhất trong $\Sigma$ và đặt các số còn lại bằng 0. $A$ là tổng của các lớp (layer), mỗi lớp là một cột nhân một hàng, và bạn giữ $k$ lớp mạnh nhất:

$$
A_k = \sigma_1\,u_1 v_1^\top + \dots + \sigma_k\,u_k v_k^\top
$$

![Ma trận $A$ này có $\sigma_1 = 3$ và $\sigma_2 = 1$. Lớp thứ nhất của nó là $A_1$, ma trận hạng 1 gần nó nhất.](figure:layers)

**Sai số** chỉ do các trị kỳ dị bị bỏ đi:

$$
\lVert A - A_k \rVert_F = \sqrt{\sigma_{k+1}^2 + \sigma_{k+2}^2 + \dots}
$$

$\lVert \cdot \rVert_F$, **chuẩn Frobenius (Frobenius norm)**, là căn bậc hai của tổng bình phương mọi phần tử. Ở đây nó bằng $\sqrt{4 \cdot 0.5^2} = 1 = \sigma_2$. Không ma trận hạng $k$ nào có sai số nhỏ hơn (định lý Eckart–Young). Nếu đo bằng độ kéo giãn lớn nhất của $A - A_k$ (**chuẩn phổ, spectral norm**), $A_k$ vẫn là ma trận gần nhất, với sai số $\sigma_{k+1}$.

**Chỗ dễ sai.** $A_k$ có số phần tử đúng bằng $A$. Nó chỉ tốn ít chỗ hơn khi bạn lưu $k$ cột và $k$ hàng của các lớp.""",
}

WORDS = {
    "en": {"kept": "$A_1$, kept", "dropped": "dropped"},
    "vi": {"kept": "$A_1$, giữ lại", "dropped": "bỏ đi"},
}


def figures(p, lang):
    """[[2, 1], [1, 2]] as the sum of its two layers, 3 u1 v1^T and 1 u2 v2^T."""
    w, cell = WORDS[lang], 40
    blue, gray = {(i, j): "blue" for i in range(2) for j in range(2)}, {(i, j): "gray" for i in range(2) for j in range(2)}
    return {"layers": row(
        matrix([[2, 1], [1, 2]], cell=cell),
        matrix([[1.5, 1.5], [1.5, 1.5]], cell=cell, fills=blue),
        matrix([["0.5", "−0.5"], ["−0.5", "0.5"]], cell=cell, fills=gray),
        captions=["$A$", w["kept"], w["dropped"]], between=["=", "+"])}
