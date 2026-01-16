import numpy as np

def create_watermark():
    """ Creates a simple binary watermark of size 64x64 """
    watermark = np.zeros((64, 64), dtype=np.uint8)
    watermark[16:48, 16:48] = 1 # White square in the middle
    return watermark


def embed_watermark(host_dct, watermark_bits, alpha = 10):
  """
    host_dct: The 512x512 DCT map of the image
    watermark_bits: 64x64 binary array (0s and 1s)
    alpha: Strength of the watermark
  """
  u, v = (4,4)
  watermarked_dct = np.copy(host_dct)
  h, w = watermarked_dct.shape

  bits = watermark_bits.flatten()
  block_idx = 0


  for i in range(0, h, 8):
    for j in range(0, w, 8):
      if block_idx < len(bits):
        if bits[block_idx] == 1:
          watermarked_dct[i+u, j+v] += alpha
        else:
          watermarked_dct[i+u, j+v] -= alpha
        block_idx += 1

  return watermarked_dct

def extract_watermark(watermarked_dct, alpha=10):
    extracted_bits = []
    u, v = (4,4)
    
    h,w = watermarked_dct.shape
    for i in range(0, h, 8):
        for j in range(0, w, 8):
            coeff = watermarked_dct[i+u, j+v]
            if coeff > 0: 
                extracted_bits.append(1)
            else:
                extracted_bits.append(0)
                
    return np.array(extracted_bits).reshape(64, 64)