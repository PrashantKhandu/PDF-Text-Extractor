from pdf2image import convert_from_path
import sys, io, os
import traceback
import pytesseract
import numpy as np
import cv2

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


def extract_all_text(pdf_path: str, dpi: int = 300):
    pages = convert_from_path(pdf_path, dpi=dpi)
    result_dict = dict()
    result_dict["pdf_text"] = ""
    text_file_path = os.path.join(os.getcwd(), "..", "data", "output")
    text_file = open(f"{text_file_path}/extracted_text_file.txt", "w+", encoding="utf-8")
    for page_no, page in enumerate(pages, start=1):
        img = np.array(page)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # -------- FULL PAGE TEXT --------
        page_text = pytesseract.image_to_string(gray, lang="mar+eng", config="--psm 6")
        result_dict["pdf_text"] += f"\n{page_text}"
        text_file.write(f"\n{page_text}")
    return result_dict
