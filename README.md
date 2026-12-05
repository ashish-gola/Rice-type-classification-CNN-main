# Rice Type Classification Using CNN

## Project overview

Rice Type Classification is a browser-based application for identifying rice varieties from grain images. It brings together a pre-trained Convolutional Neural Network (CNN), a Python Flask application, and an easy-to-use website.

Choose an image, submit it through the **Predict** page, and the application displays the rice type selected by the model. The project is also a practical example of combining computer vision, deep learning, and a web application.

## Rice varieties

The trained model recognizes five classes:

1. Arborio
2. Basmati
3. Ipsala
4. Jasmine
5. Karacadag

## How the application works

```text
Rice image
    ↓
Website upload form
    ↓
Flask receives and prepares the image
    ↓
CNN model analyzes the image
    ↓
Predicted rice variety appears on the results page
```

In more detail:

1. Open the home page and select **Predict**.
2. Choose a rice-grain image (`.png`, `.jpg`, `.jpeg`, `.bmp`, or `.webp`).
3. Flask checks the filename and saves the uploaded image in `Data/uploads/`.
4. OpenCV reads the image and resizes it to **224 x 224** pixels.
5. NumPy scales the pixel values to the **0-1** range and adds the batch dimension expected by the model.
6. TensorFlow and Keras run the image through the trained model in `rice.h5`.
7. The application selects the highest-scoring model class and matches it to a rice variety.
8. The results page presents the predicted variety.

## What result does it give?

The results page displays one predicted rice type from the five supported classes. For example:

```text
Predicted rice type: Basmati
```

This clear label makes it easy to see the model's classification after each image upload.

## What can this project be used for?

- **Rice-image classification:** try the trained model with an image and view the predicted variety.
- **Learning computer vision:** explore a complete image-classification workflow, from image preprocessing to CNN inference.
- **Learning Flask:** see how a Python backend receives an image and renders a result in a web page.
- **Machine-learning demonstrations:** use a visual, interactive example to introduce image recognition and model predictions.
- **Model exploration:** review the training notebook and example images included with the project.

## Installation

### Requirements

- Python **3.12**
- pip
- A terminal (PowerShell on Windows, or a terminal on macOS/Linux)

The trained model and Python packages are included as project files and dependencies. Install the packages from the project root, which is the folder containing `app.py`.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If you already created the virtual environment, activate it and install or update the project dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### macOS or Linux

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Start the website

With the virtual environment activated, run:

```console
python app.py
```

When Flask starts, open <http://127.0.0.1:5000> in your browser. From the home page, select **Predict**, choose an image, and submit it to see the model's result.

The default port is `5000`. To choose another port in Windows PowerShell:

```powershell
$env:PORT = "5001"
python app.py
```

On macOS or Linux:

```bash
PORT=5001 python app.py
```

Stop the local server from its terminal with **Ctrl+C**.

## Main technologies

| Technology | Role in the project |
| --- | --- |
| Python | Application programming language |
| Flask | Web server, routes, image-upload handling, and HTML rendering |
| TensorFlow and Keras | Load and run the trained neural-network model |
| TensorFlow Hub | Support for model layers used by the saved model |
| OpenCV | Read and resize uploaded images |
| NumPy | Prepare image arrays for model input |
| HTML, CSS, and JavaScript | Build and style the browser interface |

The exact package versions are listed in `requirements.txt`.

## Application pages and routes

| Route | What it displays or does |
| --- | --- |
| `/` | Project introduction and link to start a prediction |
| `/details` | Rice-image upload page |
| `/result` | Receives an uploaded image and displays its predicted rice type |

## Project structure

```text
app.py                           Flask routes, image preparation, and model inference
rice.h5                          Trained rice-classification model
requirements.txt                 Python dependencies
templates/
  index.html                     Project home page
  details.html                   Image upload page
  results.html                   Prediction result page
static/
  css/                           Website styling
  js/                            Website interactions
  img/                           Website images
  vendor/                        Front-end libraries and icons
Data/
  val/                           Example rice-grain images
  uploads/                       Images submitted through the website
Training/
  rice-classification-1.ipynb    Model-training notebook
Rice Type Classification.docx    Project report
```

## Dataset and model

The training notebook works with the Rice Image Dataset from Kaggle:
<https://www.kaggle.com/datasets/muratkokludataset/rice-image-dataset>

The pre-trained model is saved as `rice.h5` in the project root and loaded when the Flask application starts. The notebook and example images provide additional material for exploring the project's training data and workflow.

## Dependencies

`requirements.txt` contains the Python packages used by the application:

- Flask 3.0
- TensorFlow 2.16.2
- TensorFlow Hub 0.16.1
- tf-keras 2.16.0
- NumPy 1.26.4
- OpenCV 4.8
- h5py 3.10
- Setuptools below 81
