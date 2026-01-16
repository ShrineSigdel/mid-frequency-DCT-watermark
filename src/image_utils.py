import cv2

def image_loader(path: str) -> cv2.UMat:
    """Load an image from the specified path and convert it to grayscale.
    """
    image = cv2.imread(path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {path}")
    grey_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return grey_image

def image_saver(path: str, image: cv2.UMat) -> None:
    """Save the image to the specified path.
    """
    cv2.imwrite(path, image)