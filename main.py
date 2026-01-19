from pymongo import MongoClient
import traceback
import json
import sys
import os

sys.path.append(os.getcwd())

from src.extract_pdf_text import extract_all_text
from src.extract_table_text import *

mongo_client = MongoClient("localhost", 27017)

sys.path.append(os.getcwd())


def get_files()-> list:
    current_path = os.getcwd()
    pdf_folder_path = os.path.join(current_path, "data", "input")
    # print(current_path)
    # print(pdf_folder_path)
    files = list()
    for file in os.listdir(pdf_folder_path):
        file = os.path.join(pdf_folder_path, file)
        # print(file)
        files.append(file)
    return files


def main():
    try:
        files = get_files()
        print(f"Found {len(files)} pdf files.")
        for file in files:
            result_dict = extract_all_text(file)
            result_dict = extract_table_text(file, result_dict)
            result_dict["file_name"] = str(file)
            with open(f"{str(file).replace("pdf", "json")}", "w", encoding="utf-8") as f:
                json.dump(result_dict, f)
            mongo_client["police"]["fir_data"].insert_one(result_dict)
    except Exception as e:
        print("Error : ", e)
        print(traceback.format_exc())

if __name__ == "__main__":
    print("Program execution started")
    try:
        main()
        print("Program execution completed")
    except Exception as e:
        print("Program execution failed due to ", e)
        print(traceback.format_exc())
