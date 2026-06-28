# Vehicle Detection System using YOLOv8

## Overview

This project is a Multi-Class Vehicle Detection System built using YOLOv8 and Computer Vision techniques.

The model detects and classifies multiple vehicle categories from traffic images, including:

* Car
* Bus
* Truck
* Pickup
* Motorcycle

---

## Features

* Vehicle Detection
* Vehicle Classification
* Vehicle Counting
* Confidence Scores
* Streamlit Web Application
* Real-Time Inference Ready

---

## Dataset

The dataset contains annotated traffic images in COCO format and was converted to YOLO format for training.

Classes:

| Class ID | Class Name |
| -------- | ---------- |
| 0        | cars       |
| 1        | Bus        |
| 2        | Car        |
| 3        | Motorcycle |
| 4        | Pickup     |
| 5        | Truck      |

---

## Model

* YOLOv8
* PyTorch
* OpenCV

---

## Results

The model was trained on a custom vehicle dataset and successfully detects multiple vehicle types in traffic scenes.

---

## Project Structure

Vehicle-Detection-System/

├── app.py

├── best.pt

├── requirements.txt

├── README.md

├── screenshots/

└── training.ipynb

---

## Technologies Used

* Python
* YOLOv8
* OpenCV
* Streamlit
* PyTorch

---

## Demo

Upload an image and the system will:

1. Detect vehicles
2. Draw bounding boxes
3. Display confidence scores
4. Count detected vehicles

---

## Future Improvements

* Real-time video detection
* Traffic density estimation
* Vehicle tracking
* Smart traffic analytics dashboard

---
## Sample Results

![Detection Result](screenshots/detection1.png)

![Detection Result](screenshots/detection2.png)

## Author

Youssef Yasser
