import os
import re

import cv2
import pytesseract

# Tesseract must be installed on the system. Set TESSERACT_CMD when the
# binary is not on PATH (e.g. on Windows:
# C:\Program Files\Tesseract-OCR\tesseract.exe).
_tesseract_cmd = os.getenv("TESSERACT_CMD")
if _tesseract_cmd:
    pytesseract.pytesseract.tesseract_cmd = _tesseract_cmd

class PlateOCR:

    def read_plate(self, image):
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        gray = cv2.bilateralFilter(gray, 11, 17, 17)
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

        text = pytesseract.image_to_string(
            thresh,
            config="--psm 8 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        )

        text = re.sub(r'[^A-Z0-9]', '', text)

        return text


