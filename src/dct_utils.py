import cv2
import numpy as np

def block_dct(img):
  """
  Divides image into 8x8 blocks, applies -128 bias, and computes DCT for each.
  """

  h,w = img.shape
  dct_map = np.zeros((h,w), dtype=np.float32)


  img_f = np.float32(img) - 128.0 # for centering the values around zero for cosine

  for i in range(0, h, 8):
    for j in range(0, w, 8):

      block = img_f[i:i+8, j:j+8] # type: ignore[arg-type]
      dct_map[i:i+8, j:j+8] = cv2.dct(block)

  return dct_map

def block_idct(dct_map):
  """
  Applies Inverse DCT to 8x8 blocks and restores +128 bias.
  """

  h,w = dct_map.shape
  reconstructed = np.zeros((h,w), dtype=np.float32)

  for i in range(0, h, 8):
    for j in range(0, w, 8):

      block = dct_map[i:i+8, j:j+8]
      reconstructed[i:i+8, j:j+8] = cv2.idct(block)

  final_img = np.clip(reconstructed + 128.0, 0, 255)
  return final_img.astype(np.uint8)

