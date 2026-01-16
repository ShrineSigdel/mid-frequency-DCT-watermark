import cv2
import numpy as np
from src.image_utils import image_loader, image_saver
from src.dct_utils import block_dct, block_idct
from src.watermark import create_watermark, embed_watermark, extract_watermark

def main():

    print("Starting watermarking process...")

    path = 'data/images/img2.jpg'

    # Load the image
    grey_img = image_loader(path)


    # Apply 2D DCT to in 8*8 blocks
    dct_blocks = block_dct(grey_img)

    print(dct_blocks[0][:20])
    print(f"Total DCT blocks: {len(dct_blocks)}")
    print(dct_blocks.shape)

    
    # Create a binary watermark
    watermark = create_watermark()

    # Mid frequency coefficient watermark embedding
    watermarked_dct = embed_watermark(dct_blocks, watermark, alpha=10)
    
    # Apply inverse 2D DCT to each block
    watermarked_img = block_idct(watermarked_dct)

    # Save watermarked image
    image_saver('output/test/wm_image.jpg', watermarked_img)


    # Watermarked image reconstruction
    # Attacks (JPEG Compression, Gaussian Noise, Cropping)
    # Blind watermark extraction from attacked images
    # Evaluate extraction performance (PISNR, SSIM, BER)

if __name__ == "__main__":
    main()