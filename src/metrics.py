import numpy as np

def calculate_PSNR(original_image, watermarked_image):
    """
    Calculate the Peak Signal-to-Noise Ratio (PSNR) between two images.
    """
    
    mse = np.mean((original_image - watermarked_image) ** 2)
    if mse == 0:
        return float('inf') # No difference implies infinite PSNR
    max_pixel = 255.0
    psnr = 20 * np.log10(max_pixel / np.sqrt(mse))
    return psnr

def calculate_SSIM(original_image, watermarked_image):
    """
    Calculate the Structural Similarity Index (SSIM) between two images.
    This is a simplified version and may not cover all edge cases.
    """
    C1 = (0.01 * 255) ** 2
    C2 = (0.03 * 255) ** 2

    original_image = original_image.astype(np.float64)
    watermarked_image = watermarked_image.astype(np.float64)

    mu_x = np.mean(original_image)
    mu_y = np.mean(watermarked_image)
    sigma_x = np.var(original_image)
    sigma_y = np.var(watermarked_image)
    sigma_xy = np.cov(original_image.flatten(), watermarked_image.flatten())[0][1]

    ssim = ((2 * mu_x * mu_y + C1) * (2 * sigma_xy + C2)) / ((mu_x ** 2 + mu_y ** 2 + C1) * (sigma_x + sigma_y + C2))
    return ssim

def calculate_Bit_Recover_Rate(original_watermark, extracted_watermark):
    """
    Calculate the Bit Error Rate (BER) between two binary watermarks.
    """
    if original_watermark.shape != extracted_watermark.shape:
        raise ValueError("Original and extracted watermarks must have the same dimensions.")
    
    total_bits = original_watermark.size
    error_bits = np.sum(original_watermark != extracted_watermark)
    
    brr = 1 - (error_bits / total_bits)
    return brr*100  # Return as percentage