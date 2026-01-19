"""
Docstring for extract_table_text
    -- Extracts and returns full PDF text
    -- Detects tables → bolds table lines (in-memory) → extracts text
    -- Extracts table text using cell-based logic (best accuracy)
    -- Returns output in dict format
    -- Supports Marathi + English
    -- No file I/O except reading PDF
"""
from pdf2image import convert_from_path
import sys, os, io
import traceback
import numpy as np
import cv2

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

sys.path.append(os.getcwd())

from pdf_utils import split_tables_cells, bold_table_lines


def extract_table_text(pdf_path: str, result_dict:dict, dpi: int = 300)-> dict:
    pages = convert_from_path(pdf_path, dpi=dpi)
    result_dict["tables_text"] = []

    for page_no, page in enumerate(pages, start=1):
        img = np.array(page)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # -------- TABLE DETECTION --------
        thresh = cv2.adaptiveThreshold(gray, 255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,15, 3)
        horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (60, 1))
        vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 60))

        horizontal = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, horizontal_kernel, iterations=2)
        vertical = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, vertical_kernel, iterations=2)

        table_mask = cv2.add(horizontal, vertical)
        contours, _ = cv2.findContours(table_mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        table_idx = 1
        for cnt in contours:
            x, y, w, h = cv2.boundingRect(cnt)
            if w < 700 or h < 200:
                continue
            table_img = img[y:y+h, x:x+w]
            bold_img = bold_table_lines(table_img)
            table_dict = split_tables_cells(bold_img)
            if not len(table_dict):
                continue
            if len(table_dict):
                result_dict["tables_text"].append(table_dict)
                table_idx += 1
        result_dict["total_tables"] = table_idx
    return result_dict


if __name__ == "__main__":
    # text_extractor_fir()
    pass
