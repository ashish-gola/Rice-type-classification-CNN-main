# Rice Type Classification (CNN) - Project Documentation

## 1) Project Overview

This project is a Flask web application that predicts rice grain type from an uploaded image using a trained Convolutional Neural Network model.

The model file used at runtime is:
- rice.h5

The application supports the following rice classes:
- arborio
- basmati
- ipsala
- jasmine
- karacadag

Dataset reference:
- https://www.kaggle.com/datasets/muratkokludataset/rice-image-dataset

## 2) Tech Stack

- Python
- Flask
- TensorFlow / Keras
- TensorFlow Hub
- OpenCV
- NumPy
- HTML/CSS/JS (Bootstrap-based UI template)

## 3) Runtime Components

### Backend
- app.py
  - Initializes Flask app
  - Loads model from rice.h5
  - Accepts image upload
  - Preprocesses image
  - Runs inference
  - Renders prediction result

### Frontend Templates
- templates/index.html
  - Home page and project presentation
- templates/details.html
  - Image upload form for prediction
- templates/results.html
  - Prediction output page

### Static Assets
- static/css, static/js, static/vendor
  - Styling, scripts, and vendor UI assets

### Data Directories
- Data/uploads
  - Stores uploaded input images
- Data/val
  - Validation images (dataset related)

## 4) How Prediction Works

1. User opens the Predict page.
2. User uploads an image file.
3. Server validates file extension.
4. Image is saved under Data/uploads.
5. Image is read with OpenCV.
6. Image is resized to 224 x 224.
7. Pixel values are normalized by dividing by 255.0.
8. Batch dimension is added to shape as model input.
9. Model predicts class probabilities.
10. Argmax class index is mapped to one of 5 rice labels.
11. Result page displays predicted rice type.

## 5) Supported File Types

Allowed image extensions:
- png
- jpg
- jpeg
- bmp
- webp

## 6) HTTP Routes

- GET /
  - Renders home page.

- GET /details
  - Renders upload form page.

- GET /result
  - Redirect-style behavior to home template when no POST data is sent.

- POST /result
  - Receives image file in form field named image.
  - Validates and saves file.
  - Performs inference.
  - Returns results template.

## 7) Project Structure (Important Files)

- app.py
- rice.h5
- requirements.txt
- requirement.txt
- templates/index.html
- templates/details.html
- templates/results.html
- static/
- Data/uploads/
- Training/rice-classification-1.ipynb

Note:
Both requirements.txt and requirement.txt currently contain the same dependency list.

## 8) Installation and Local Run

Prerequisites:
- Python 3.10+ recommended
- pip

Steps:
1. Open terminal in project folder.
2. Create virtual environment:
   python -m venv .venv
3. Activate environment (PowerShell):
   .\.venv\Scripts\Activate.ps1
4. Install dependencies:
   pip install -r requirements.txt
5. Run app:
   python app.py
6. Open browser:
   http://127.0.0.1:5000

## 9) Python Dependencies

From requirements.txt:
- Flask==3.0.0
- tensorflow==2.14.0
- tensorflow-hub==0.15.0
- numpy==1.24.0
- opencv-python==4.8.0.74
- h5py==3.10.0

## 10) Configuration Notes

- MODEL_PATH is resolved dynamically in app.py using the current file directory.
- Uploaded files are stored under Data/uploads.
- App runs on host 127.0.0.1 and port 5000 by default.
- PORT environment variable can override the default port.
- debug mode is disabled in production-style run config.

## 11) Error Handling in Current Implementation

The app returns user-friendly text messages for common failure cases:
- No image field in request
- Empty filename
- Unsupported extension
- Unreadable image
- Model load failure

Model loading is wrapped in try/except. If loading fails, prediction route reports that the model failed to load.

## 12) Maintenance Recommendations

1. Keep a single dependency file (prefer requirements.txt).
2. Add maximum upload size validation in Flask config.
3. Add unit tests for route and model pipeline behavior.
4. Consider logging with structured logs for inference errors.
5. Add confidence score display on results page.
6. Add security checks for uploaded image content type and size.

## 13) Known UI/Content Observations

- Contact form points to forms/contact.php, which is static template behavior and not integrated with Flask backend logic.
- Minor text typo in results page header brand string.

## 14) Future Enhancements

- Batch image prediction.
- REST API endpoint for programmatic inference.
- Model versioning and metadata display.
- Docker support for easier deployment.
- Performance optimization with model warm-up and caching.

## 15) Quick Usage Summary

- Start the app.
- Open home page.
- Go to Predict.
- Upload rice grain image.
- View predicted rice type.

This document reflects the current codebase behavior as implemented in app.py and template files.
