import numpy as np
import tensorflow as tf
import pickle
import streamlit as st

from pathlib import Path
from PIL import Image


# =====================================
# PROJECT PATHS
# =====================================

ROOT_DIR = Path(__file__).resolve().parent

MODEL_PATH = ROOT_DIR / "models" / "waste_classifier_v4.keras"

ENCODER_PATH = ROOT_DIR / "processed_data" / "label_encoder.pkl"


# =====================================
# LOAD MODEL
# =====================================

@st.cache_resource
def load_model():

    model = tf.keras.models.load_model(
        MODEL_PATH,
        compile=False
    )

    return model


# =====================================
# LOAD LABEL ENCODER
# =====================================

@st.cache_resource
def load_label_encoder():

    with open(ENCODER_PATH, "rb") as file:
        encoder = pickle.load(file)

    return encoder


# =====================================
# IMAGE PREDICTION
# =====================================

def predict_image(image_input):

    model = load_model()
    label_encoder = load_label_encoder()

    if isinstance(image_input, Image.Image):
        image = image_input.convert("RGB")
    else:
        image = Image.open(image_input).convert("RGB")

    image = image.resize((128, 128))

    image_array = np.array(image, dtype=np.float32)

    image_array = image_array / 255.0

    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(
        image_array,
        verbose=0
    )[0]

    predicted_index = np.argmax(predictions)

    predicted_class = label_encoder.inverse_transform(
        [predicted_index]
    )[0]

    confidence = float(predictions[predicted_index] * 100)

    return predicted_class, confidence