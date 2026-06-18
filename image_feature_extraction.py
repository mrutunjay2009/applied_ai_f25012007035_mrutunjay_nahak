from transformers import AutoImageProcessor, ViTModel
from PIL import Image
import torch

# Load pre-trained ViT model
processor = AutoImageProcessor.from_pretrained(
    "google/vit-base-patch16-224"
)
model = ViTModel.from_pretrained(
    "google/vit-base-patch16-224"
)

# Load image
image = Image.open(r"C:\Users\mrutu\OneDrive\Desktop\Applied ai\PURI.jpg").convert("RGB")

# Preprocess image
inputs = processor(images=image, return_tensors="pt")

# Extract features
with torch.no_grad():
    outputs = model(**inputs)

# Get image feature vector
features = outputs.last_hidden_state[:, 0, :]

print("Feature Vector Shape:", features.shape)
print(features)