from transformers import pipeline
from PIL import Image
import matplotlib.pyplot as plt

# Load image segmentation pipeline
segmenter = pipeline(
    task="image-segmentation",
    model="nvidia/segformer-b0-finetuned-ade-512-512"
)

# Load image
image_path = r"C:\Users\mrutu\OneDrive\Desktop\Applied ai\PURI.jpg"
image = Image.open(image_path)

# Perform segmentation
results = segmenter(image)

# Print detected segments
for segment in results:
    print(segment["label"], segment["score"])