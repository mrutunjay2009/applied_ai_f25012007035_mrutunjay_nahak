from transformers import pipeline
from PIL import Image

# Load image-to-text pipeline
image_to_text = pipeline(
    "image-to-text",
    model="Salesforce/blip-image-captioning-base"
)

# Load image
image = Image.open(r"C:\Users\mrutu\OneDrive\Desktop\Applied ai\PURI.jpg").convert("RGB")

# Generate text
result = image_to_text(image)

print("Generated Text:")
print(result[0]["generated_text"])