import numpy as np
from src.dct_utils import embed_block, extract_block

def create_watermark():
    """ Creates a simple binary watermark of size 64x64 """
    watermark = np.zeros((64, 64), dtype=np.uint8)
    watermark[16:48, 16:48] = 1 # White square in the middle
    return watermark

def embed_watermark(host_image, watermark, scale=4):
    """
    Embed watermark into host image using BRIW-DCT
    
    Args:
        host_image: RGB image (H x W x 3)
        watermark: Pre-processed Binary array (64 x 64)
        scale: Scaling factor

    Returns:
        watermarked: RGB image with embedded watermark
    """
    height, width, channels = host_image.shape
    watermarked = np.copy(host_image)
    
    block_size = 8
    watermark_bits = watermark.flatten()
    
    # We only loop up to 64 (the size of your watermark)
    # This assumes host_image is at least 512x512 (64 blocks * 8 pixels)
    block_idx = 0

    for y in range(0, height, block_size):
        for x in range(0, width, block_size):
            
            if block_idx < len(watermark_bits):
              # Directly use the bit from your 64x64 input
              wm_bit = watermark_bits[block_idx]
              
            # Process each RGB channel
            for c in range(channels):
                block = host_image[y:y+8, x:x+8, c]
                watermarked[y:y+8, x:x+8, c] = embed_block(block, wm_bit, scale)

            block_idx += 1
    return watermarked


def extract_watermark(watermarked_image, watermark_size=(64, 64), scale=4):
    """
    Extract watermark from watermarked image using BRIW-DCT
    
    Args:
        watermarked_image: RGB image with embedded watermark
        watermark_size: Tuple representing (height, width) of the watermark
        scale: Scaling factor used during embedding
        
    Returns:
        extracted_watermark: Binary image array of watermark_size
    """
    height, width, channels = watermarked_image.shape
    block_size = 8
    
    # Calculate total bits to extract
    total_bits = watermark_size[0] * watermark_size[1]
    extracted_bits = []
    
    block_idx = 0

    # Iterate through blocks exactly like the embedding function
    for y in range(0, height, block_size):
        for x in range(0, width, block_size):
            
            if block_idx < total_bits:
                # Extract from each channel (R, G, B)
                channel_bits = []
                for c in range(channels):
                    block = watermarked_image[y:y+8, x:x+8, c]
                    bit = extract_block(block, scale)
                    channel_bits.append(bit)
                
                # Majority voting across channels (2 or more channels must agree)
                # This increases robustness against noise in a specific color channel
                final_bit = 1 if sum(channel_bits) > 1 else 0
                extracted_bits.append(final_bit)
                
                block_idx += 1
            else:
                break # Stop once we've reached the required number of bits
        if block_idx >= total_bits:
            break

    # Reshape the flat list of bits back into the 2D watermark shape
    return np.array(extracted_bits).reshape(watermark_size)



# def embed_watermark(host_dct, watermark_bits, alpha):
#   """
#     host_dct: The 512x512 DCT map of the image
#     watermark_bits: 64x64 binary array (0s and 1s)
#     alpha: Strength of the watermark
#   """
#   u, v = (4,4)
#   watermarked_dct = np.copy(host_dct)
#   h, w = watermarked_dct.shape

#   bits = watermark_bits.flatten()
#   block_idx = 0

#   for i in range(0, h, 8):
#     for j in range(0, w, 8):
#       if block_idx < len(bits):
#         coeff = watermarked_dct[i+u, j+v]
#         # Quantize to even or odd multiples of alpha based on watermark bit
#         if bits[block_idx] == 1:
#           watermarked_dct[i+u, j+v] = round(coeff / alpha) * alpha + alpha/2
#         else:
#           watermarked_dct[i+u, j+v] = round(coeff / alpha) * alpha - alpha/2
#         block_idx += 1
#   return watermarked_dct



# def extract_watermark(watermarked_dct, alpha):
#     extracted_bits = []
#     u, v = (4,4)
    
#     h,w = watermarked_dct.shape
#     for i in range(0, h, 8):
#         for j in range(0, w, 8):
#             coeff = watermarked_dct[i+u, j+v]
#             # Check quantization residual

#             residual = coeff % alpha
#             if residual > alpha/2:
#                 extracted_bits.append(1)
#             else:
#                 extracted_bits.append(0)
                
#     return np.array(extracted_bits).reshape(64, 64)

