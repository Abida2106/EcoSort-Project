# ♻️ EcoSort – AI-Powered Waste Classification

EcoSort is an AI-powered waste classification and detection system designed to identify waste and support better waste segregation using Deep Learning and Computer Vision.

## 🌱 Live Demo

[🌿 Try EcoSort Live](https://ecosort-project-ihpmnbnivtzqqefodmjzzy.streamlit.app/)

## ✨ Features

- **Single Waste Classification:** Identifies waste from an uploaded image.
- **Mixed Waste Detection:** Detects multiple waste objects in an image.
- **12 Waste Categories:** Classifies waste into 12 different categories.
- **Interactive Web Application:** Simple and user-friendly interface built with Streamlit.

## 🗂️ Waste Categories

1. Battery
2. Biological
3. Brown Glass
4. Cardboard
5. Clothes
6. Green Glass
7. Metal
8. Paper
9. Plastic
10. Shoes
11. Trash
12. White Glass

## 🧠 Machine Learning Models

**Waste Classification**
- MobileNetV2
- TensorFlow
- Keras
- Test Accuracy: 93.17%

**Mixed Waste Detection**
- YOLO11
- Ultralytics
- Object detection with classification of detected regions

*Mixed waste detection is an experimental feature.*

## 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- MobileNetV2
- YOLO11
- Streamlit
- NumPy
- Pillow
- Scikit-learn
- Hugging Face

## 📁 Project Structure

```text
AI_Waste_Classification/
│
├── app.py
├── predict.py
├── requirements.txt
│
├── models/
│   └── waste_classifier_v4.keras
│
├── processed_data/
│   └── label_encoder.pkl
│
└── pages/
    ├── Home
    ├── Identify Waste
    ├── Waste Categories
    ├── About EcoSort
    └── Feedback
```

## 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/Abida2106/EcoSort-Project.git
```

Navigate to the project directory:

```bash
cd EcoSort-Project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 🎯 Project Objective

The objective of EcoSort is to make waste identification easier through Artificial Intelligence and encourage effective waste segregation and recycling.

## 👩‍💻 Developer

Developed as an AI and Data Science project.

**EcoSort – Small steps, cleaner planet. 🌍**
