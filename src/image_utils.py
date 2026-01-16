import cv2
import matplotlib.pyplot as plt

def load_image(path: str) -> cv2.UMat:
    """Load an image from the specified path and convert it to grayscale.
    """
    image = cv2.imread(path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {path}")
    return image

def save_image( image: cv2.UMat) -> None:
    """Save the image to the specified path.
    """
    path = 'output/test/wm_image.jpg'
    cv2.imwrite(path, image)

def save_watermark_comparision(original_watermark: cv2.UMat, extracted_watermark: cv2.UMat) -> None:
    """Save a comparison image showing the original and extracted watermarks side by side.
    """
    _, axes = plt.subplots(1, 2 , figsize=(10, 5))
    axes[0].set_title("Original Watermark")
    axes[0].imshow(original_watermark, cmap='gray')
    axes[1].set_title("Extracted Watermark")
    axes[1].imshow(extracted_watermark, cmap='gray')
    plt.savefig('output/test/watermark_comparison.png')