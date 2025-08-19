import cv2
import numpy as np
from PIL import Image
import pytesseract
import json
import os

# Set path for Tesseract executable (only needed on Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Path to your image (replace with actual file path)
filename = "011.jpg"   # Example: put your file name here

# Load and preprocess image
image = cv2.imread(filename)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply thresholding to enhance text clarity
_, thresh = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)

# Save processed image for preview (optional)
cv2.imwrite("processed_receipt.png", thresh)

# Extract text using pytesseract
custom_config = r'--oem 3 --psm 6'
text = pytesseract.image_to_string(thresh, config=custom_config)
print("Extracted Text:\n", text)

# Convert to JSON
data = {
    "extracted_text": text
}

# Save as JSON file locally
output_file = "extracted_text.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print(f"\n✅ Extracted text saved to {output_file}")
