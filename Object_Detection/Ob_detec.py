import torch
import cv2
from matplotlib import pyplot as plt

# Load pre-trained YOLOv5 model
model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)

# Ask user for image path
image_path = input("Enter image path: ").strip()

# Load image
img = cv2.imread(image_path)
if img is None:
    print("❌ Image not found!")
    exit()

# Convert BGR to RGB for matplotlib
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Run inference
results = model(img_rgb)

# Print results
print("\nObjects detected:")
for *box, conf, cls in results.xyxy[0]:  # xyxy, confidence, class
    label = results.names[int(cls)]
    print(f"{label} - Confidence: {conf:.2f}")

# Show image with bounding boxes
results.show()
