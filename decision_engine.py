def audit_decision(cnn_score, fft_score):
    cnn_threshold = 0.5
    if cnn_score >= cnn_threshold and fft_score > 0.6:
        result = "FAKE"
        confidence = (cnn_score + fft_score) / 2
    elif cnn_score >= cnn_threshold:
        result = "SUSPICIOUS"
        confidence = cnn_score
    else:
        result = "REAL"
        confidence = 1 - cnn_score

    return result, confidence