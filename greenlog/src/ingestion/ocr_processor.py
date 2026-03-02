import easyocr
import cv2
import numpy as np
from PIL import Image
from pdf2image import convert_from_path
import os

class OCRAuditor:
    def __init__(self, languages=['en']):
        """
        Initializes the EasyOCR reader.
        :param languages: List of language codes to support.
        """
        self.reader = easyocr.Reader(languages)

    def extract_text_from_image(self, image_path):
        """
        Extracts text from an image file.
        :param image_path: Path to the image file.
        :return: Extracted text as a string.
        """
        result = self.reader.readtext(image_path, detail=0)
        return "\n".join(result)

    def extract_text_from_file(self, file_path):
        """
        Extracts text from a plain text file.
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    def extract_text_from_pdf(self, pdf_path, output_dir='temp_images'):
        """
        Converts PDF pages to images and extracts text from each.
        :param pdf_path: Path to the PDF file.
        :param output_dir: Temporary directory to store images.
        :return: Extracted text as a string.
        """
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        images = convert_from_path(pdf_path)
        full_text = []

        for i, image in enumerate(images):
            image_path = os.path.join(output_dir, f'page_{i}.jpg')
            image.save(image_path, 'JPEG')
            text = self.extract_text_from_image(image_path)
            full_text.append(text)
            os.remove(image_path)
            
        return "\n--- Page Boundary ---\n".join(full_text)

if __name__ == "__main__":
    # Quick test if run directly
    # auditor = OCRAuditor()
    # print(auditor.extract_text_from_image('path/to/invoice.jpg'))
    pass
