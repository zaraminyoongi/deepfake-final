import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from model import build_model
import os

IMG_SIZE = (64, 64)
BATCH_SIZE = 32
EPOCHS = 1
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=10,
    width_shift_range=0.1,
    height_shift_range=0.1,
    zoom_range=0.1,
    horizontal_flip=True
)
val_datagen = ImageDataGenerator(rescale=1./255)

train_data = train_datagen.flow_from_directory(
    'dataset/train_small',
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='binary'
)

print("Class indices:", train_data.class_indices)

val_data = val_datagen.flow_from_directory(
    'dataset/val',
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='binary'
)

model = build_model()

model.summary()

history = model.fit(
    train_data,
    epochs=EPOCHS,
    validation_data=val_data
)

os.makedirs("models", exist_ok=True)

model.save("models/deepfake_model.keras")

print("Model training complete and saved.")