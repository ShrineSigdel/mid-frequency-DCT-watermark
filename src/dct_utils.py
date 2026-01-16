import cv2
import numpy as np
from scipy.fftpack import dct, idct

def dct2(block):
    """2D DCT transform"""
    return dct(dct(block.T, norm='ortho').T, norm='ortho')

def idct2(block):
    """2D Inverse DCT transform"""
    return idct(idct(block.T, norm='ortho').T, norm='ortho')

def embed_block(block, wm_bit, scale=4):
    """
    Embed watermark bit into a single 8x8 block
    
    Embeds into 5 DCT positions for redundancy:
    (1,5), (2,4), (3,3), (4,2), (5,1) - the 11th to 15th coefficients
    """

    output = np.copy(block).astype(float)
    
    # Transform to DCT domain
    dct_block = dct2(output)
    
    # Embed watermark in 5 positions
    positions = [(0, 4), (1, 3), (2, 2), (3, 1), (4, 0)]
    
    for pos in positions:
        dct_block[pos] = write_watermark_into_dct(dct_block[pos], scale, wm_bit)
    
    # Transform back to spatial domain
    output = idct2(dct_block)
    
    return np.clip(output, 0, 255).astype(np.uint8)


def extract_block(block, scale=4):
    """
    Extract watermark bit from a single 8x8 block
    
    Uses majority voting from 5 positions across 3 channels
    """
    # Transform to DCT domain
    dct_block = dct2(block.astype(float))
    
    # Extract from 5 positions
    positions = [(0, 4), (1, 3), (2, 2), (3, 1), (4, 0)]
    bits = []
    
    for pos in positions:
        bit = read_watermark_from_dct(dct_block[pos], scale)
        bits.append(bit)
    
    # Majority voting: return 1 if more than 2 bits are 1
    return 1 if sum(bits) > 2 else 0


def write_watermark_into_dct(dct_coeff, scale, wm_bit):
    """
    Embed watermark bit into DCT coefficient using quantization
    """
    base = np.floor(dct_coeff / scale) * scale
    offset = wm_bit * scale / 2
    return base + offset

def read_watermark_from_dct(coeff, scale):
    """
    Extract watermark bit from DCT coefficient using quantization
    """
    residual = coeff % scale
    limit = scale / 4
    # Returns 1 if limit < residual < 3*limit, else 0
    return 1 if (limit < residual < limit * 3) else 0

# def block_dct(img):
#   """
#   Divides image into 8x8 blocks, applies -128 bias, and computes DCT for each.
#   """

#   h,w = img.shape
#   dct_map = np.zeros((h,w), dtype=np.float32)


#   img_f = np.float32(img) - 128.0 # for centering the values around zero for cosine

#   for i in range(0, h, 8):
#     for j in range(0, w, 8):

#       block = img_f[i:i+8, j:j+8] # type: ignore[arg-type]
#       dct_map[i:i+8, j:j+8] = cv2.dct(block)

#   return dct_map

# def block_idct(dct_map):
#   """
#   Applies Inverse DCT to 8x8 blocks and restores +128 bias.
#   """

#   h,w = dct_map.shape
#   reconstructed = np.zeros((h,w), dtype=np.float32)

#   for i in range(0, h, 8):
#     for j in range(0, w, 8):

#       block = dct_map[i:i+8, j:j+8]
#       reconstructed[i:i+8, j:j+8] = cv2.idct(block)

#   final_img = np.clip(reconstructed + 128.0, 0, 255)
#   return final_img.astype(np.uint8)

