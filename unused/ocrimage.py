from PIL import Image
import pytesseract
import os
# from data.classify import json_convert
# from data.mongo import upload_to_mongo
from core.classify import json_convert
from core.mongo import upload_to_mongo
from core.dict_coordinates import add_coordinates_to_disaster_info


def ocr_image(profile='weatherindia'):
    folder_path = 'data/images'

    pytesseract.pytesseract.tesseract_cmd = r'tesseract.exe'

    # Check if the folder exists
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
    else:
        for filename in os.listdir(folder_path):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.tiff', '.bmp')):  # Adjust extensions as needed
                image_path = os.path.join(folder_path, filename)
                print(f'READING{image_path}')
                
                try:
                    img = Image.open(image_path)
                    extracted_text = pytesseract.image_to_string(img, lang='eng+hin+tam')
                    
                    print(f"Extracted Text from {filename}:")
                    data = json_convert(extracted_text)
                    print("-" * 50)
                    if data['news_source'] == '-':
                        data['news_source'] = profile
                    for key in data:
                        print_colored_text(f'{key} : {data[key]}')
                    encoded_data = str(data).encode()
                    # data = add_coordinates_to_disaster_info(data)
                    upload_to_mongo(data, "gdsconey", "OcrData")
                    print("-" * 50)
                except Exception as e:
                    print(f"Error processing {filename}: {e}")

def print_colored_text(text, r=255, g=0, b=255):

    print(f"\033[38;2;{r};{g};{b}m{text}\033[0m")

ocr_image()