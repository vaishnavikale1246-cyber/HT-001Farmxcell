"""Train AgriHelper's disease classifier from PlantVillage color images."""

import json
import os
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DATASET_PATH = BASE_DIR / "data" / "plantvillage-source" / "raw" / "color"
DATASET_PATH = Path(os.environ.get("PLANT_DISEASE_DATASET", DEFAULT_DATASET_PATH))
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "disease_model.keras"
TEMP_MODEL_PATH = MODEL_DIR / "disease_model.training.keras"
CLASS_NAMES_PATH = MODEL_DIR / "disease_classes.json"
TRAINING_REPORT_PATH = MODEL_DIR / "disease_training_report.json"

# Keep downloaded ImageNet weights inside the project's ignored data directory.
os.environ.setdefault("KERAS_HOME", str(BASE_DIR / "data" / "keras-cache"))
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

import tensorflow as tf
from tensorflow.keras import layers

IMAGE_SIZE = int(os.environ.get("DISEASE_IMAGE_SIZE", "160"))
BATCH_SIZE = int(os.environ.get("DISEASE_BATCH_SIZE", "32"))
HEAD_EPOCHS = int(os.environ.get("DISEASE_HEAD_EPOCHS", "5"))
FINE_TUNE_EPOCHS = int(os.environ.get("DISEASE_FINE_TUNE_EPOCHS", "2"))
SEED = 123


def load_datasets():
    """Create deterministic training and validation datasets from class folders."""
    if not DATASET_PATH.is_dir():
        raise FileNotFoundError(
            f"PlantVillage color dataset was not found at {DATASET_PATH}."
        )

    common_options = {
        "directory": DATASET_PATH,
        "validation_split": 0.2,
        "seed": SEED,
        "image_size": (IMAGE_SIZE, IMAGE_SIZE),
        "batch_size": BATCH_SIZE,
        "label_mode": "int",
    }
    train_dataset = tf.keras.utils.image_dataset_from_directory(
        subset="training",
        shuffle=True,
        **common_options,
    )
    validation_dataset = tf.keras.utils.image_dataset_from_directory(
        subset="validation",
        shuffle=False,
        **common_options,
    )

    class_names = list(train_dataset.class_names)
    if class_names != list(validation_dataset.class_names):
        raise RuntimeError("Training and validation class labels do not match.")

    # Stream from disk instead of caching 54k images in memory.
    train_dataset = train_dataset.prefetch(1)
    validation_dataset = validation_dataset.prefetch(1)
    return train_dataset, validation_dataset, class_names


def build_model(class_count):
    """Build a compact ImageNet-backed classifier suitable for deployment."""
    augmentation = tf.keras.Sequential(
        [
            layers.RandomFlip("horizontal"),
            layers.RandomRotation(0.08),
            layers.RandomZoom(0.1),
            layers.RandomContrast(0.1),
        ],
        name="leaf_augmentation",
    )
    feature_extractor = tf.keras.applications.MobileNetV2(
        input_shape=(IMAGE_SIZE, IMAGE_SIZE, 3),
        include_top=False,
        weights="imagenet",
    )
    feature_extractor.trainable = False

    inputs = tf.keras.Input(shape=(IMAGE_SIZE, IMAGE_SIZE, 3), name="leaf_image")
    images = augmentation(inputs)
    images = tf.keras.applications.mobilenet_v2.preprocess_input(images)
    features = feature_extractor(images, training=False)
    features = layers.GlobalAveragePooling2D()(features)
    features = layers.Dropout(0.3)(features)
    outputs = layers.Dense(class_count, activation="softmax", name="disease_class")(features)
    model = tf.keras.Model(inputs, outputs, name="agrihelper_plantvillage")
    return model, feature_extractor


def compile_model(model, learning_rate):
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=learning_rate),
        loss="sparse_categorical_crossentropy",
        metrics=[
            "accuracy",
            tf.keras.metrics.SparseTopKCategoricalAccuracy(k=3, name="top3_accuracy"),
        ],
    )


def merge_history(target, history):
    for metric, values in history.history.items():
        target.setdefault(metric, []).extend(float(value) for value in values)


class ProgressLogger(tf.keras.callbacks.Callback):
    """Print occasional progress without emitting one line for every batch."""

    def on_train_batch_end(self, batch, logs=None):
        if (batch + 1) % 100 == 0:
            logs = logs or {}
            print(
                f"  completed batch {batch + 1}: "
                f"accuracy={logs.get('accuracy', 0):.4f}, loss={logs.get('loss', 0):.4f}",
                flush=True,
            )

    def on_epoch_end(self, epoch, logs=None):
        logs = logs or {}
        print(
            f"Epoch {epoch + 1} complete: accuracy={logs.get('accuracy', 0):.4f}, "
            f"val_accuracy={logs.get('val_accuracy', 0):.4f}, "
            f"val_top3={logs.get('val_top3_accuracy', 0):.4f}",
            flush=True,
        )


def main():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    tf.keras.utils.set_random_seed(SEED)

    train_dataset, validation_dataset, class_names = load_datasets()
    print(f"Detected {len(class_names)} classes from {DATASET_PATH}")
    for index, class_name in enumerate(class_names):
        print(f"  {index:02d}: {class_name}")

    model, feature_extractor = build_model(len(class_names))
    compile_model(model, learning_rate=1e-3)

    checkpoint = tf.keras.callbacks.ModelCheckpoint(
        TEMP_MODEL_PATH,
        monitor="val_accuracy",
        mode="max",
        save_best_only=True,
        verbose=1,
    )
    reduce_learning_rate = tf.keras.callbacks.ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.3,
        patience=1,
        min_lr=1e-6,
        verbose=1,
    )
    progress_logger = ProgressLogger()

    combined_history = {}
    head_history = model.fit(
        train_dataset,
        validation_data=validation_dataset,
        epochs=HEAD_EPOCHS,
        callbacks=[checkpoint, reduce_learning_rate, progress_logger],
        verbose=0,
    )
    merge_history(combined_history, head_history)

    if FINE_TUNE_EPOCHS > 0:
        feature_extractor.trainable = True
        for layer in feature_extractor.layers[:-20]:
            layer.trainable = False
        compile_model(model, learning_rate=1e-5)
        fine_tune_history = model.fit(
            train_dataset,
            validation_data=validation_dataset,
            initial_epoch=HEAD_EPOCHS,
            epochs=HEAD_EPOCHS + FINE_TUNE_EPOCHS,
            callbacks=[checkpoint, reduce_learning_rate, progress_logger],
            verbose=0,
        )
        merge_history(combined_history, fine_tune_history)

    if not TEMP_MODEL_PATH.exists():
        raise RuntimeError("Training finished without producing a model checkpoint.")

    # Publish model and labels only after training succeeds.
    TEMP_MODEL_PATH.replace(MODEL_PATH)
    CLASS_NAMES_PATH.write_text(
        json.dumps(class_names, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    try:
        report_dataset_path = str(DATASET_PATH.relative_to(BASE_DIR))
    except ValueError:
        report_dataset_path = str(DATASET_PATH)
    report = {
        "dataset": "PlantVillage raw/color",
        "dataset_path": report_dataset_path,
        "class_count": len(class_names),
        "image_size": IMAGE_SIZE,
        "batch_size": BATCH_SIZE,
        "head_epochs_requested": HEAD_EPOCHS,
        "fine_tune_epochs_requested": FINE_TUNE_EPOCHS,
        "history": combined_history,
    }
    TRAINING_REPORT_PATH.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    best_validation_accuracy = max(combined_history.get("val_accuracy", [0]))
    print("\nTraining completed successfully.")
    print(f"Best validation accuracy: {best_validation_accuracy:.2%}")
    print(f"Model: {MODEL_PATH}")
    print(f"Class labels: {CLASS_NAMES_PATH}")


if __name__ == "__main__":
    main()
