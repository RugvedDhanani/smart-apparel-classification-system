import os
import numpy as np
from PIL import Image
import tensorflow as tf
import matplotlib.pyplot as plt

# Load model
model = tf.keras.models.load_model("model/fashion_real_classifier.keras")

# Read class names automatically
dataset_path = "dataset/filtered"
class_names = sorted(
    [folder for folder in os.listdir(dataset_path)
     if os.path.isdir(os.path.join(dataset_path, folder))]
)

print("Detected classes:", class_names)

# Input image
img_path = input("Enter image path: ")

img = Image.open(img_path).convert("RGB")
img = img.resize((224, 224))

img_array = np.array(img)
img_array = np.expand_dims(img_array, axis=0)

# Predict
prediction = model.predict(img_array)[0]

print("\nProbabilities:")
for name, prob in zip(class_names, prediction):
    print(f"{name}: {prob*100:.2f}%")

predicted_class = class_names[np.argmax(prediction)]
confidence = np.max(prediction) * 100

print(f"\nPrediction: {predicted_class}")
print(f"Confidence: {confidence:.2f}%")

plt.imshow(img)
plt.title(f"{predicted_class} ({confidence:.2f}%)")
plt.axis("off")
plt.show()