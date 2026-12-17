import json
import os
import threading
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps

# ==============================
# LOAD TRAINED MODEL
# ==============================

MODEL_PATH = Path(__file__).resolve().parent / "models" / "disease_model.keras"
CLASS_NAMES_PATH = Path(__file__).resolve().parent / "models" / "disease_classes.json"
model = None
class_names = None
inference_function = None
model_input_size = None
_model_lock = threading.Lock()
_prediction_lock = threading.Lock()


def get_model():
    """Load the inference-only model once, safely across concurrent requests."""
    global model, class_names, inference_function, model_input_size
    if model is not None:
        return model

    with _model_lock:
        if model is not None:
            return model

        loaded_model = tf.keras.models.load_model(MODEL_PATH, compile=False)
        loaded_class_names = get_class_names()
        output_count = int(loaded_model.output_shape[-1])
        if output_count != len(loaded_class_names):
            raise RuntimeError(
                f"Model has {output_count} outputs but {len(loaded_class_names)} class labels were loaded."
            )

        model = loaded_model
        class_names = loaded_class_names
        model_input_size = tuple(int(value) for value in model.input_shape[1:3])
        inference_function = tf.function(
            lambda batch: model(batch, training=False),
            reduce_retracing=True,
        )
    return model


def _run_inference(image_batch):
    """Use the pre-traced graph and serialize access to the shared model."""
    get_model()
    tensor = tf.convert_to_tensor(image_batch, dtype=tf.float32)
    with _prediction_lock:
        return inference_function(tensor).numpy()


def warmup_model():
    """Load and trace the model before a farmer submits the first leaf image."""
    get_model()
    warmup_batch = np.zeros((1, *model_input_size, 3), dtype=np.float32)
    _run_inference(warmup_batch)

# ==============================
# CLASS NAMES
# ==============================

LEGACY_CLASS_NAMES = [
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus'
]


def get_class_names():
    """Load labels generated during training, with legacy-model compatibility."""
    if not CLASS_NAMES_PATH.exists():
        return list(LEGACY_CLASS_NAMES)

    labels = json.loads(CLASS_NAMES_PATH.read_text(encoding="utf-8"))
    if not isinstance(labels, list) or not labels or not all(isinstance(label, str) for label in labels):
        raise RuntimeError("Disease class label file is invalid.")
    return labels

# ==============================
# PREDICT DISEASE
# ==============================

def predict_disease(image_source):
    """Predict from a path or a readable uploaded-file stream."""
    get_model()
    with Image.open(image_source) as uploaded_image:
        image = ImageOps.exif_transpose(uploaded_image).convert("RGB")
        model_height, model_width = model_input_size
        image = image.resize((model_width, model_height))
        image_array = np.asarray(image, dtype=np.float32)

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    # Predict
    predictions = _run_inference(image_array)

    # Get highest probability
    predicted_index = np.argmax(predictions[0])

    # Get disease name
    disease = class_names[predicted_index]

    # Get confidence
    confidence = float(predictions[0][predicted_index]) * 100

    return disease, confidence
if __name__ == "__main__":

    image_path = "test_leaf.jpg"

    disease, confidence = predict_disease(image_path)

    print("================================")
    print("Disease:", disease)
    print("Confidence:", round(confidence, 2), "%")
    print("================================")
