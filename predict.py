import tensorflow as tf
import numpy as np
import cv2
import sys

IMG_SIZE = 64  # Must match training size

# Load trained model
model = tf.keras.models.load_model("models/deepfake_model.keras")

def predict_image(image_path):
    img = cv2.imread(image_path)

    if img is None:
        print("Error: Image not found")
        return

    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)[0][0]
    print("Raw output:", prediction)


    if prediction > 0.5:
        print("Prediction: REAL")
        print("Confidence:", round(prediction * 100, 2), "%")
    else:
        print("Prediction: FAKE")
        print("Confidence:", round((1 - prediction) * 100, 2), "%")

# Run from terminal
if __name__ == "__main__":
    image_path = sys.argv[1]
    predict_image(image_path)
