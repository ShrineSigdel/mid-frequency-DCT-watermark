# Mid-Frequency DCT Watermarking Research

This project implements a robust digital image watermarking technique using the Discrete Cosine Transform (DCT). By embedding watermark information into the mid-frequency coefficients of image blocks, we achieve a balance between imperceptibility (invisibility) and robustness against compression.

## 1. Understanding DCT (The Foundation)

The **2D Discrete Cosine Transform (DCT)** is a mathematical technique that converts spatial image data (pixels) into a frequency domain representation. It is the core foundation of JPEG compression.

### Key Concepts
*   **Spatial to Frequency**: It transforms an 8x8 block of pixels into an 8x8 block of frequency coefficients.
*   **Energy Compaction**: The most significant visual information (low frequencies) is concentrated in the top-left corner.
*   **High Frequencies**: The bottom-right corner contains fine details and noise, which are often discarded during compression.

By using DCT, we can separate the "essential" parts of the image from the "detail" parts, allowing us to hide information in the sweet spot between them.

## 2. The Watermarking Pipeline

Our approach targets the **Mid-Frequency** coefficients. 
*   **Low Frequencies (DC)**: Too sensitive. modifying these causes visible distortion.
*   **High Frequencies**: Too unstable. These are removed by JPEG compression.
*   **Mid Frequencies**: The ideal location. They are robust enough to survive compression but less perceptually significant than low frequencies.

![Mid-Frequency Coefficients](screenshots/dct_middle_coef.png)
*Figure 1: The 8x8 DCT block. The highlighted area represents the mid-frequency range suitable for watermarking.*

### 2.1 Embedding Process
1.  **Block Division**: The host image (RGB) is split into non-overlapping $8 \times 8$ pixel blocks.
2.  **Forward DCT**: We apply the 2D DCT to each block to obtain frequency coefficients.
3.  **Coefficient Selection**: We target specific mid-frequency coordinates (e.g., $u=4, v=4$) where the watermark will be hidden.
4.  **Embedding**: The selected coefficients are quantized (modified) based on the watermark bits. Scaling factor ($\alpha$) controls the strength.
5.  **Inverse DCT**: The modified frequency blocks are transformed back to the spatial domain to create the watermarked image.

### 2.2 Extraction Process
1.  **Block Division**: The watermarked image is split into $8 \times 8$ blocks.
2.  **Forward DCT**: 2D DCT is applied to reveal the frequency coefficients.
3.  **Bit Recovery**: We inspect the mid-frequency coefficients. Based on their values relative to the quantization step, we determine if a '0' or '1' was embedded.
4.  **Reconstruction**: The recovered bits are reassembled to form the extracted watermark.

## 3. Experimental Results

We evaluated the performance of the system with a scaling factor of **4** (no attacks applied).

| Metric | Result | Interpretation |
| :--- | :--- | :--- |
| **PSNR** | **49.81 dB** | Validates high imperceptibility. The watermarked image is visually indistinguishable from the original (Reference: >35 dB is considered good). |
| **SSIM** | **0.9999** | Structural Similarity Index is close to 1, indicating near-perfect structural fidelity. |
| **Bit-Recovery**| **99.8%** | Almost perfect extraction of the watermark payload. |

### Configuration
*   **Method**: Mid-Frequency Block DCT
*   **Block Size**: $8 \times 8$
*   **Scale ($\alpha$)**: 4
