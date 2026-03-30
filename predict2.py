import numpy as np
import cv2
import tensorflow as tf

from frequency_analysis import compute_fft
from decision_engine import audit_decision

model = tf.keras.models.load_model("models/deepfake_model.keras")


def preprocess_image(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (64, 64))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img


def cnn_predict(image_path):
    img = preprocess_image(image_path)
    prediction = model.predict(img)[0][0]
    return float(prediction)


def fft_score(image_path):
    spectrum = compute_fft(image_path)
    score = np.mean(spectrum) / 255
    return float(score)


def predict_image(image_path):

    cnn_score = cnn_predict(image_path)
    freq_score = fft_score(image_path)

    result, confidence = audit_decision(cnn_score, freq_score)

    if result == "FAKE":
        message = "Manipulation likely detected"
    elif result == "SUSPICIOUS":
        message = "Further verification required"
    else:
        message = "Media appears authentic"

    return {
        "cnn": cnn_score,
        "freq": freq_score,
        "result": result,
        "confidence": confidence,
        "message": message
    }