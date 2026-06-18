from transformers import pipeline
from PIL import Image

# Load image classification pipeline
classifier = pipeline(
    "image-classification",
    model="google/vit-base-patch16-224"
)

# Load image
image = Image.open(r"C:\Users\mrutu\OneDrive\Desktop\Applied ai\PURI.jpg")

# Predict
results = classifier(image)

# Display top predictions
for result in results[:5]:
    print(
        f"Label: {result['label']}, "
        f"Confidence: {result['score']:.4f}"
    )
