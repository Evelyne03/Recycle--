import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.models import Model
import os

# --- CONFIGURATION ---
DATA_DIR = os.path.join('dataset', 'garbage_classification')
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 30
MODEL_NAME = 'ecosort_model.h5'

def train():
    if not os.path.exists(DATA_DIR):
        print(f"ERROR: Dataset not found at {DATA_DIR}. Please unzip the Kaggle dataset there.")
        return

    print("Loading and augmenting data...")
    
    # Data Augmentation
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        validation_split=0.2
    )

    train_generator = train_datagen.flow_from_directory(
        DATA_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training'
    )

    val_generator = train_datagen.flow_from_directory(
        DATA_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation'
    )

    # Save class names to a text file so app.py can read them
    class_names = list(train_generator.class_indices.keys())
    with open('classes.txt', 'w') as f:
        f.write('\n'.join(class_names))
    print(f"Classes detected: {class_names}")

    # --- BUILD MODEL ---
    print("Building MobileNetV2 model...")
    base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    base_model.trainable = False  # Freeze base layers

    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(128, activation='relu')(x)
    predictions = Dense(len(class_names), activation='softmax')(x)

    model = Model(inputs=base_model.input, outputs=predictions)
    
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

    # --- TRAIN ---
    print("Starting training...")
    model.fit(train_generator, validation_data=val_generator, epochs=EPOCHS)

    # --- SAVE ---
    model.save(MODEL_NAME)
    print(f"Success! Model saved to {MODEL_NAME}")

if __name__ == "__main__":
    train()