print("Loading datasets...")

from preprocess import load_datasets
from model import build_model

train_data, test_data = load_datasets()
print("Datasets loaded")

print("Building model...")
model = build_model()
print("Model built")

print("Starting training...")

model.fit(
    train_data,
    validation_data=test_data,
    epochs=10
)

print("Training completed")

model.save("models/defect_model.keras")

print("Model Saved")