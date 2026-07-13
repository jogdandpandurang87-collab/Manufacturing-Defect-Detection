
# 🏭 Manufacturing Defect Detection using Deep Learning

## Overview

This project is a Deep Learning-based image classification system that detects whether a manufacturing product is **Defective** or **Non-Defective** using Transfer Learning with MobileNetV2.

The application provides a simple Streamlit interface where users can upload a product image and receive a prediction.

---

## Features

- Upload product image
- Image preprocessing
- Defect prediction
- Transfer Learning using MobileNetV2
- Streamlit Web Application
- Binary Classification

---

## Technologies Used

- Python
- TensorFlow / Keras
- MobileNetV2
- OpenCV
- NumPy
- Streamlit

---

## Dataset

**Casting Product Image Dataset**

Classes

- Defective
- Non-Defective

Dataset Structure

```
dataset/

├── train/
│      ├── def_front/
│      └── ok_front/
│
└── test/
       ├── def_front/
       └── ok_front/
```

---

## Project Structure

```
Manufacturing_Defect_Detection/

│── app.py
│── train.py
│── predict.py
│── preprocess.py
│── model.py
│── utils.py
│── requirements.txt
│── README.md

├── dataset/

├── models/

└── screenshots/
```

---

## Workflow

```
Product Image
       │
       ▼
Image Preprocessing
       │
       ▼
MobileNetV2
(Transfer Learning)
       │
       ▼
Classification Layer
       │
       ▼
Prediction
       │
       ▼
Defective / Non-Defective
```

---

## Model

- MobileNetV2 (Pretrained on ImageNet)
- Binary Classification
- Sigmoid Activation
- Adam Optimizer
- Binary Crossentropy Loss

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Train Model

```bash
python train.py
```

### Run Application

```bash
streamlit run app.py
```

---

## Skills Demonstrated

- Deep Learning
- Transfer Learning
- Computer Vision
- Image Classification
- TensorFlow
- OpenCV
- Streamlit
- Python

---

## Future Improvements

- Confidence Score
- Defect Localization
- Object Detection using YOLO
- Multi-Class Defect Classification
- Docker Deployment

---

## Author

Pandurang Jogdand
