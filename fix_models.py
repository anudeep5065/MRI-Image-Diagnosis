import tensorflow as tf
from tensorflow.keras import layers, models
import os

# Create folder
os.makedirs('models', exist_ok=True)

# List of models and sizes from your JSON
models_to_create = {
    "pneumonia_model.keras": (150, 150),
    "brain_tumor_model.keras": (128, 128),
    "malaria_model.keras": (128, 128),
    "tb_model.keras": (128, 128),
    "dental_cavity_detector.keras": (128, 128),
    "diabetic_retinopathy_model.keras": (224, 224)
}

for name, size in models_to_create.items():
    # Build a tiny dummy model
    model = models.Sequential([
        layers.Input(shape=(size[0], size[1], 3)),
        layers.Conv2D(8, 3, activation='relu'),
        layers.Flatten(),
        layers.Dense(10, activation='softmax') # generic size
    ])
    model.save(f"models/{name}")
    print(f"Created dummy: {name}")