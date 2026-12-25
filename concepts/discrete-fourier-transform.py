"""fourier-transform: a row or an image as a sum of waves, one complex number per frequency, and the indices that wrap round."""
import cmath
import math

from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Fourier transform", "vi": "Biến đổi Fourier (Fourier transform)"}
ALSO = ["FFT", "DFT", "fast Fourier transform", "discrete Fourier transform", "np.fft.fft2", "Fourier spectrum"]

TEXT = {
    "en": r"""The **Fourier transform** writes a row of numbers, or an image, as a sum of waves. Each wave has a **frequency** (how often it repeats over the row), an **amplitude** (how strong it is) and a **phase** (where its peaks are).

![The row 3, 1, 4, 2 is the sum of three waves, place by place.](figure:waves)

It holds one complex number per frequency $k$: its size, divided by $N$, gives the amplitude, its angle the phase.

$$
X[k] = \sum_{n=0}^{N-1} x[n] \, e^{-2\pi i k n / N}
$$

Here $X = [10, \; -1 + i, \; 4, \; -1 - i]$. The first entry, frequency 0, is the sum of all values. The last, frequency $-1$, is the other half of the wave of frequency 1.

In an image, a wave has two frequencies: down and across. The **FFT** is the fast way to compute this: `np.fft.fft2`, and back `np.fft.ifft2` (take its `.real`).

**The trap.** Indices wrap round: $N - 1$ stands for $-1$, $N - 2$ for $-2$. The last frequencies are the negative ones. Positions wrap too, as if the image repeated.""",
    "vi": r"""**Biến đổi Fourier** viết một dãy số, hoặc một ảnh, thành tổng của các sóng. Mỗi sóng có **tần số (frequency)** (nó lặp lại bao nhiêu lần trên cả dãy), **biên độ (amplitude)** (nó mạnh đến đâu) và **pha (phase)** (các đỉnh của nó nằm ở đâu).

![Dãy 3, 1, 4, 2 là tổng của ba sóng, cộng theo từng vị trí.](figure:waves)

Kết quả có một số phức cho mỗi tần số $k$: độ lớn của nó chia cho $N$ cho biết biên độ, góc của nó cho biết pha.

$$
X[k] = \sum_{n=0}^{N-1} x[n] \, e^{-2\pi i k n / N}
$$

Ở đây $X = [10, \; -1 + i, \; 4, \; -1 - i]$. Số đầu tiên, tần số 0, là tổng của mọi giá trị. Số cuối cùng, tần số $-1$, là nửa còn lại của sóng có tần số 1.

Trong ảnh, mỗi sóng có hai tần số: theo chiều dọc và theo chiều ngang. **FFT** là cách tính nhanh biến đổi này: `np.fft.fft2`, và biến đổi ngược lại bằng `np.fft.ifft2` (lấy phần thực `.real` của kết quả).

**Chỗ dễ sai.** Chỉ số quay vòng: $N - 1$ là $-1$, $N - 2$ là $-2$. Các tần số cuối cùng là các tần số âm. Vị trí cũng quay vòng, như thể ảnh lặp lại mãi.""",
}

WORDS = {
    "en": {"wave": "frequency {}", "sum": "their sum"},
    "vi": {"wave": "tần số {}", "sum": "tổng"},
}

ROW = [3, 1, 4, 2]


def figures(p, lang):
    """The waves of four numbers under each other, all at one scale, and their sum."""
    words, n = WORDS[lang], len(ROW)
    left, step, unit = 104, 66, 15
    X = [sum(v * cmath.exp(-2j * math.pi * k * i / n) for i, v in enumerate(ROW)) for k in range(n)]
    waves = [  # frequency 1 is the pair of indices 1 and -1
        lambda t: X[0].real / n,
        lambda t: 2 * abs(X[1]) / n * math.cos(2 * math.pi * t / n + cmath.phase(X[1])),
        lambda t: X[2].real / n * math.cos(math.pi * t),
    ]
    rows = [(words["wave"].format(k), w, "blue") for k, w in enumerate(waves)]
    rows.append((words["sum"], lambda t: sum(w(t) for w in waves), "green"))
    f = canvas(344, 316)
    for (name, wave, ink), base, sign in zip(rows, (62, 116, 194, 302), ("", "+", "+", "=")):
        f.segment((left - 14, base), (left + (n - 1) * step + 22, base), "light", width=1.2, dashed=True)
        f.label((8, base - 8), sign, "ink")
        f.note((20, base - 8), name, ink, anchor="start")
        at = lambda t: (left + t * step, base - wave(t) * unit)
        ts = [i / 16 for i in range((n - 1) * 16 + 1)]
        for a, b in zip(ts, ts[1:]):
            f.segment(at(a), at(b), ink, width=1.6)
        for i in range(n):
            v = wave(i)
            f.point(at(i), color=ink, r=3.6)
            f.label(at(i), f"{v:g}" if abs(v - round(v)) < 1e-9 else f"{v:.1f}", ink, offset=(0, 14 if v < 0 else -13))
    return {"waves": f}
