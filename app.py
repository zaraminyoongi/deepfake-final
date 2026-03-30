from flask import Flask, render_template, request
import os
from predict2 import predict_image
app = Flask(_name_)
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']
    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)
        result = predict_image(filepath)
        return render_template("result.html", result=result, image=filepath)

if _name_ == '_main_':
    app.run(debug=True)