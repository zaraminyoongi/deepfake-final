from frequency_analysis import compute_fft
import matplotlib.pyplot as plt

image = "dataset/test/REAL/real_018_f0.png"

fft_img = compute_fft(image)

plt.imshow(fft_img, cmap='gray')
plt.title("FFT Spectrum")
plt.show()