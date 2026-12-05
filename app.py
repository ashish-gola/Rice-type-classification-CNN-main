import os
import warnings

os.environ["TF_USE_LEGACY_KERAS"] = "1"

import cv2
import numpy as np
import tensorflow_hub as hub
import tensorflow as tf
from flask import Flask, request, render_template
from werkzeug.utils import secure_filename

warnings.filterwarnings('ignore')

# Flask App Initialization
app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'rice.h5')
UPLOAD_DIR = os.path.join(BASE_DIR, 'Data', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'webp'}

LABELS = {
    0: 'arborio',
    1: 'basmati',
    2: 'ipsala',
    3: 'jasmine',
    4: 'karacadag'
}

RESULTS_TEMPLATE = 'results.html'


def _is_allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Model Loading
try:
    model = tf.keras.models.load_model(
        filepath=MODEL_PATH,
        custom_objects={'KerasLayer': hub.KerasLayer},
        safe_mode=False  # Fix for TensorFlow loading issue
    )
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None  # Prevent crashes if the model fails to load

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/details', methods=['GET'])
def pred():
    return render_template('details.html')

@app.route('/result', methods=['GET', 'POST'])
def predict():
    if request.method == "POST":
        if 'image' not in request.files:
            return render_template(RESULTS_TEMPLATE, prediction_text='No image file provided.')

        f = request.files['image']

        if f.filename == '':
            return render_template(RESULTS_TEMPLATE, prediction_text='Please choose an image to upload.')

        filename = secure_filename(f.filename)
        if not _is_allowed_file(filename):
            return render_template(RESULTS_TEMPLATE, prediction_text='Unsupported file format.')

        os.makedirs(UPLOAD_DIR, exist_ok=True)
        filepath = os.path.join(UPLOAD_DIR, filename)
        f.save(filepath)

        # Preprocess the image
        img = cv2.imread(filepath)
        if img is None:
            return render_template(RESULTS_TEMPLATE, prediction_text='Unable to read uploaded image.')

        img = cv2.resize(img, (224, 224))
        img = np.array(img) / 255.0
        img = np.expand_dims(img, axis=0)  # Expand dimensions to match model input

        # Model Prediction
        if model is not None:
            pred = model.predict(img)
            pred = int(pred.argmax())
        else:
            return render_template(RESULTS_TEMPLATE, prediction_text="Model failed to load.")

        prediction = LABELS.get(pred, "Unknown Rice Type")

        return render_template(RESULTS_TEMPLATE, prediction_text=prediction)

    return render_template('index.html')

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=int(os.environ.get('PORT', 5000)), debug=False)
