
import pandas as pd
import json
import os
import glob

# --- Configuration ---
EXCEL_FILE = "/Users/arapcheruiyot/Projets/Models/EleWa/raw/DATA/ELECTION-WATCH_TRANSLATIONS.xlsx"
CONVERTED_DIR = "_converted"
HARMONIZED_DIR = "_converted_harmonized"
UNIFIED_FILE = os.path.join(HARMONIZED_DIR, "unified_ng_translations.json")

# --- 1. Conversion from Sheets to individual JSON files ---
os.makedirs(CONVERTED_DIR, exist_ok=True)
converted_files = []
try:
    xls = pd.ExcelFile(EXCEL_FILE)
    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet_name)
        language = sheet_name.strip().lower().replace(" ", "_")
        
        json_data = df.to_dict(orient='records')
        
        output_filename = f"{language}.json"
        output_path = os.path.join(CONVERTED_DIR, output_filename)
        converted_files.append(output_path)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=4, ensure_ascii=False)
            
        print(f"Converted sheet '{sheet_name}' to {output_filename}")

except Exception as e:
    print(f"Error processing {EXCEL_FILE}: {e}")


# --- 2. Unify and Harmonize ---
all_data = []
for file_path in converted_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        # Add language from filename
        language = os.path.basename(file_path).replace(".json", "")
        for item in data:
            item['language'] = language
        all_data.extend(data)

if all_data:
    all_keys = set()
    for item in all_data:
        if isinstance(item, dict):
            all_keys.update(item.keys())

    harmonized_data = []
    for item in all_data:
        if isinstance(item, dict):
            harmonized_item = {key: item.get(key) for key in all_keys}
            harmonized_data.append(harmonized_item)

    # --- 3. Save Unified File ---
    os.makedirs(HARMONIZED_DIR, exist_ok=True)
    with open(UNIFIED_FILE, 'w', encoding='utf-8') as f:
        json.dump(harmonized_data, f, indent=4, ensure_ascii=False)
        
    print(f"\nSuccessfully created unified and harmonized file: {UNIFIED_FILE}")
else:
    print("\nNo data processed, unified file not created.")


print("\nProcessing complete.")
