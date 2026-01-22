import cv2
from PIL import Image
import pytesseract
import numpy as np
import os
from core.classify import json_convert
from core.mongo import upload_to_mongo


folder_path = 'data/videos'
pytesseract.pytesseract.tesseract_cmd = r'tesseract.exe'
frame_rate = 480

uri = "mongodb+srv://vishaal19:master19@cluster0.l7uzj3v.mongodb.net/?retryWrites=true&w=majority&dbname=gdsconey"

for filename in os.listdir(folder_path):
    if filename.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
        video_path = os.path.join(folder_path, filename)
        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():
            print(f"Error: Could not open video {filename}.")
            continue

        frame_count = 0
        all_texts = []

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            if frame_count % frame_rate == 0:
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(frame_rgb)

                extracted_text = pytesseract.image_to_string(pil_image, lang='eng+hin+tam')

                all_texts.append(f"Extracted Text from {filename} - Frame {frame_count}:\n{extracted_text}\n{'-' * 50}")

            frame_count += 1

        cap.release()

        combined_text = "\n".join(all_texts)
        data = json_convert(combined_text)
        print(data)
        upload_to_mongo(data,"gdsconey","OcrData")