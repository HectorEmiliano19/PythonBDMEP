import cv2
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from PIL import Image
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def preprocess_image(r'C:\Users\hecto\OneDrive\Imagens\Capturas de tela\Captura de tela 2025-04-01 171617.png'):
    img = cv2.imread(r'C:\Users\hecto\OneDrive\Imagens\Capturas de tela\Captura de tela 2025-04-01 171617.png')
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    _, thresh = cv2.threshold(enhanced, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    denoised = cv2.medianBlur(thresh, 3)
    return denoised

def extract_list_from_image(image_path, lang='por'):
    processed_img = preprocess_image(image_path)
    custom_config = r'--oem 3 --psm 6'
    text = pytesseract.image_to_string(processed_img, config=custom_config, lang=lang)
    item_list = [item.strip() for item in text.split('\n') if item.strip()]
    return item_list

def process_extracted_list(item_list):
    processed_data = []
    for item in item_list:
        processed_item = {
            'original': item,
            'length': len(item),
            'is_numeric': item.replace('.', '').replace(',', '').isdigit(),
            'uppercase': item.upper()
        }
        processed_data.append(processed_item)
    return processed_data


image_path = 'lista.png'
extracted_list = extract_list_from_image(image_path)
processed_data = process_extracted_list(extracted_list)

print("Itens extraídos:")
for idx, item in enumerate(extracted_list, 1):
    print(f"{idx}. {item}")

print("\nDados processados:")
for data in processed_data:
    print(data)

