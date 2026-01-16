# 2D Discrete Cosine Transform (DCT) Overview

## 1. Introduction
The 2D Discrete Cosine Transform (DCT) is a mathematical technique that converts spatial image data into frequency domain representation. Here we perform 2D DCT transform to convert spatial values of each pixel in 8*8 blocks into frequency domain. 

## 2. Mathematical Formulation

### Forward 2D DCT (Spatial → Frequency)
For an $N \times N$ image block $f(x,y)$, the 2D DCT coefficients $C(u,v)$ are computed as:

$$
C(u,v) = \alpha(u)\alpha(v) \sum_{x=0}^{N-1} \sum_{y=0}^{N-1} f(x,y) \cdot \cos\left[\frac{(2x+1)u\pi}{2N}\right] \cdot \cos\left[\frac{(2y+1)v\pi}{2N}\right]
$$

### Inverse 2D DCT (Frequency → Spatial)
The original image can be perfectly reconstructed using:

$$
f(x,y) = \sum_{u=0}^{N-1} \sum_{v=0}^{N-1} \alpha(u)\alpha(v) \cdot C(u,v) \cdot \cos\left[\frac{(2x+1)u\pi}{2N}\right] \cdot \cos\left[\frac{(2y+1)v\pi}{2N}\right]
$$

### Normalization Constants

$$
\alpha(k) = \begin{cases}
\sqrt{\frac{1}{N}} & \text{for } k=0 \\
\sqrt{\frac{2}{N}} & \text{for } k=1,2,\ldots,N-1
\end{cases}
$$

## 3. Matrix Formulation
For computational efficiency, the 2D DCT can be expressed using matrix operations. Let:

- $F$ be the $N \times N$ image matrix (spatial domain)
- $A$ be the $N \times N$ DCT basis matrix
- $C$ be the $N \times N$ coefficient matrix (frequency domain)

### Forward Transform:
$$C = A \cdot F \cdot A^T$$

### Inverse Transform:
$$F = A^T \cdot C \cdot A$$

Where the basis matrix elements are:

$$A_{k,l} = \alpha(k) \cdot \cos\left[\frac{(2l+1)k\pi}{2N}\right]$$

## 4. Interpretation of Coefficients

### DC Coefficient ($C(0,0)$):
- Represents the average intensity of the image block
- Contains most of the image's energy
- Scaled by factor of $\sqrt{N}$

### AC Coefficients ($C(u,v)$ where $u,v \neq 0$):
- Represent various spatial frequency components
- Higher frequency coefficients capture finer image details
- Typically have smaller magnitude values
- Ordered by increasing frequency in zigzag pattern for compression

## 5. Key Properties
- **Energy Compaction**: Most signal energy concentrates in few low-frequency coefficients
- **Separability**: 2D transform can be computed as two 1D transforms (row-wise then column-wise)
- **Orthogonality**: Basis functions are orthogonal, allowing perfect reconstruction
- **Real-valued**: Output coefficients are real numbers (unlike FFT which produces complex numbers)
- **Symmetry**: DCT of real data is real and symmetric

## 6. Computational Example

For a $2 \times 2$ image block:

$$F = \begin{bmatrix} 100 & 50 \\ 20 & 50 \end{bmatrix}$$

The DCT basis matrix for $N=2$:

$$A = \begin{bmatrix} 0.7071 & 0.7071 \\ 0.7071 & -0.7071 \end{bmatrix}$$

The DCT coefficients:

$$C = A \cdot F \cdot A^T = \begin{bmatrix} 110 & 10 \\ 40 & 40 \end{bmatrix}$$

Where:
- $C(0,0) = 110$: DC coefficient (average intensity)
- $C(0,1) = 10$: Horizontal frequency component
- $C(1,0) = 40$: Vertical frequency component
- $C(1,1) = 40$: Diagonal frequency component

---


