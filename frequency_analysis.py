import cv2
import numpy as np
def compute_fft(image_path):
    img = cv2.imread(image_path, 0)
    if img is None:
        raise ValueError(f"Image not found or cannot be read: {image_path}")
    f = np.fft.fft2(img)
    fshift = np.fft.fftshift(f)
    magnitude_spectrum = 20 * np.log(np.abs(fshift) + 1)
    return magnitude_spectrum