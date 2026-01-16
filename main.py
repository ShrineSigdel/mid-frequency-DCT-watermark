import cv2
import numpy as np
from src.image_utils import image_loader, image_saver
from src.dct_utils import block_dct, block_idct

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

    
     
    # Mid frequency coefficient watermark embedding
    # Apply inverse 2D DCT to each block
    # Watermarked image reconstruction
    # Attacks (JPEG Compression, Gaussian Noise, Cropping)
    # Blind watermark extraction from attacked images
    # Evaluate extraction performance (PISNR, SSIM, BER)

    # Final image ( Testing purpose )
    final_img = block_idct(dct_blocks)
    image_saver('output/test/wm_saved.jpg', final_img)
    print("Watermarking process completed.")

if __name__ == "__main__":
    main()