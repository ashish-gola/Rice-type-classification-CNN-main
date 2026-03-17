# Rice Type Classification (CNN)

This project is a Flask web application that predicts rice type from an uploaded grain image using a trained CNN model (`rice.h5`).

## Supported Classes

- arborio
- basmati
- ipsala
- jasmine
- karacadag

## Dataset

Kaggle dataset: https://www.kaggle.com/datasets/muratkokludataset/rice-image-dataset

## Tech Stack

- Python
- Flask
- TensorFlow / Keras
- OpenCV

## Run Locally

1. Create and activate a virtual environment.
2. Install dependencies:

	```
	pip install -r requirements.txt
	```

3. Start the app:

	```
	python app.py
	```

4. Open:

	```
	http://127.0.0.1:5000
	```

## Notes

- Model file path is configured in `app.py`.
- Uploaded images are stored under `Data/uploads/`.
