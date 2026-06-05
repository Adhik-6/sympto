"""
This file is used for running quick tiny scripts.
"""


import openpyxl
# import pandas as pd
import os
# import json

# Define your file paths
# INPUT_FILE = "../datasets/medical_triage_500.jsonl"   # Replace with your actual jsonl path
# OUTPUT_FILE = "../datasets/medical_triage_output.csv"       # Replace with your desired output path

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Build the precise path to the CSV file relative to this script
# FILE_PATH = os.path.abspath(
#     os.path.join(SCRIPT_DIR, "../datasets/health_train.jsonl")
# )

# --- Configuration ---
INPUT_FILE = SCRIPT_DIR + '\\..\\datasets\\' + 'sympto_master_dataset.xlsx'   # Replace with your actual file name
OUTPUT_FILE = SCRIPT_DIR + '\\..\\datasets\\' + 'updated_sympto_master_dataset.xlsx' # Saves as a new file to protect original data

def merge_excel_sheets():
    # 1. Load the workbook
    print(f"Loading {INPUT_FILE}...")
    wb = openpyxl.load_workbook(INPUT_FILE)
    
    # 2. Identify the master sheet
    master_sheet = wb['master_dataset']
    all_sheet_names = wb.sheetnames
    
    # 3. Loop through the 3rd sheet to the last sheet
    # all_sheet_names[0] is 1st sheet, [1] is 2nd sheet, so [2:] starts at the 3rd sheet
    sheets_to_process = all_sheet_names[2:]
    
    for sheet_name in sheets_to_process:
        # Extra safety check to ensure we skip the specific sheets
        if sheet_name in ['master_dataset', 'er_now-tanglish']:
            continue
            
        current_sheet = wb[sheet_name]
        print(f"Processing sheet: {sheet_name}...")
        
        # 4. Iterate through rows, skipping the 1st row (header)
        # values_only=True ensures we only grab the data, not the cell styling
        for row in current_sheet.iter_rows(min_row=2, values_only=True):
            
            # 5. Check if the row actually has values (ignoring completely empty rows)
            # This checks if at least one cell in the row is not None and not just empty spaces
            if any(cell is not None and str(cell).strip() != '' for cell in row):
                master_sheet.append(row)

    # 6. Save the workbook
    print("Saving updated workbook...")
    wb.save(OUTPUT_FILE)
    
    # 7. Print the final row count in the master dataset
    # Note: max_row includes the header row
    total_rows = master_sheet.max_row
    print(f"\nSuccess! The 'master_dataset' sheet now has {total_rows} total rows (including header).")

if __name__ == "__main__":
    merge_excel_sheets()