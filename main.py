import cv2
from src.image_utils import load_image, save_image_comparison, save_watermark_comparision
from src.dct_watermark import create_watermark, embed_watermark, extract_watermark
from src.metrics import calculate_PSNR, calculate_SSIM, calculate_Bit_Recover_Rate



def main():

    print("Starting watermarking process...")

    path = 'data/images/img2.jpg'

    # Load the image
    bgr_image = load_image(path)
    
    # Create a binary watermark
    watermark = create_watermark()

    # Embed watermark into the host image
    watermarked_image = embed_watermark(bgr_image, watermark, scale=4)
    
    # Attacks (JPEG Compression, Gaussian Noise, Cropping)
    # To be implemented as needed

    # Blind watermark extraction from attacked images
    extracted_watermark = extract_watermark(watermarked_image, scale=4)

    # Save results
    save_watermark_comparision(watermark, extracted_watermark)
    save_image_comparison(bgr_image, watermarked_image)


    # Evaluate extraction performance (PISNR, SSIM, Bit-Recovery Rate)
    psnr = calculate_PSNR(bgr_image, watermarked_image)
    ssim = calculate_SSIM(bgr_image, watermarked_image)
    brr = calculate_Bit_Recover_Rate(watermark, extracted_watermark)

    # Print evaluation metrics
    print(f"PSNR between original and watermarked image: {psnr:.2f} dB")
    print(f"SSIM between original and watermarked image: {ssim:.4f}")
    print(f"Bit-Recovery Rate between original and extracted watermark: {brr:.2f}%")

if __name__ == "__main__":
    main()