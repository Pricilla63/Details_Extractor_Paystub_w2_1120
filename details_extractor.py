
# import json
# from pathlib import Path
# from typing import Dict, List, Any


# # ------------------------------------------------------------
# # 🔍 Utility function: Recursively extract a field from JSON
# # ------------------------------------------------------------
# def extract_field_from_json(data: Any, field_names: List[str]) -> str:
#     """Recursively search through nested JSON for matching label names."""
#     if not data or not isinstance(data, (dict, list)):
#         return ""
    
#     if isinstance(data, list):
#         for item in data:
#             result = extract_field_from_json(item, field_names)
#             if result:
#                 return result
    
#     if isinstance(data, dict):
#         # Check if this has LabelName and Values
#         if "LabelName" in data and data["LabelName"] in field_names:
#             if "Values" in data and len(data["Values"]) > 0:
#                 value = data["Values"][0].get("Value", "")
#                 if value and value.strip():
#                     return value.strip()
        
#         # Check ChildLabels
#         if "ChildLabels" in data:
#             result = extract_field_from_json(data["ChildLabels"], field_names)
#             if result:
#                 return result
        
#         # Recurse through all keys
#         for key, value in data.items():
#             result = extract_field_from_json(value, field_names)
#             if result:
#                 return result
    
#     return ""


# # ------------------------------------------------------------
# # 🧾 PAYSTUB extraction
# # ------------------------------------------------------------
# def extract_paystub_data(json_data: Dict, filename: str) -> Dict[str, str]:
#     """Extract relevant fields from a paystub JSON file."""
#     return {
#         "filename": filename,
#         "employee_name": extract_field_from_json(
#             json_data, 
#             ["Employee Name", "Borrower Name", "EmployeeName", "Name"]
#         ),
#         "employer_name": extract_field_from_json(
#             json_data, 
#             ["Employer Name", "EmployerName", "Company Name"]
#         ),
#         "pay_period_start_date": extract_field_from_json(
#             json_data, 
#             ["Pay Period Start Date", "PayPeriodStartDate", "Period Start Date"]
#         ),
#         "pay_period_end_date": extract_field_from_json(
#             json_data, 
#             ["Pay Period End Date", "PayPeriodEndDate", "Period End Date", "Pay Date", "PayDate"]
#         ),
#         "ytd_earnings": extract_field_from_json(
#             json_data, 
#             ["Year to Date Earnings", "YTD Earnings", "YTDEarnings", "YTD Gross Pay"]
#         )
#     }


# def process_paystub_files(input_folder: str) -> List[Dict]:
#     """Process all paystub JSON files and identify duplicates."""
#     paystubs = []
    
#     input_path = Path(input_folder)
#     if not input_path.exists():
#         print(f"⚠️  Folder not found: {input_folder}")
#         return []
    
#     json_files = list(input_path.glob("*.json"))
    
#     if not json_files:
#         print(f"⚠️  No JSON files found in {input_folder}")
#         return []
    
#     print(f"\n📂 Processing PAYSTUB files from: {input_folder}")
#     print(f"Found {len(json_files)} JSON files")
    
#     # Extract data from each file
#     for json_file in json_files:
#         try:
#             with open(json_file, 'r', encoding='utf-8') as f:
#                 data = json.load(f)
#                 paystub_data = extract_paystub_data(data, json_file.name)
#                 paystubs.append(paystub_data)
#                 print(f"  ✓ Processed: {json_file.name}")
#         except Exception as e:
#             print(f"  ✗ Error processing {json_file.name}: {str(e)}")
#             continue
    
#     # Group by matching fields
#     groups = {}
#     for stub in paystubs:
#         key = "|".join([
#             stub["employee_name"].lower().strip(),
#             stub["employer_name"].lower().strip(),
#             stub["pay_period_start_date"].lower().strip(),
#             stub["pay_period_end_date"].lower().strip(),
#             stub["ytd_earnings"].lower().strip()
#         ])
        
#         if key not in groups:
#             groups[key] = []
#         groups[key].append(stub)
    
#     # Mark first as original, rest as duplicates
#     final_paystubs = []
#     duplicate_info = []
    
#     for group in groups.values():
#         group.sort(key=lambda x: x["filename"])
        
#         for idx, stub in enumerate(group):
#             status = "original" if idx == 0 else "duplicate"
#             if status == "duplicate":
#                 duplicate_info.append(f"  ⚠️  '{stub['filename']}' is duplicate of '{group[0]['filename']}'")
            
#             final_paystubs.append({
#                 "document_type": "paystub",
#                 "filename": stub["filename"],
#                 "employee_name": stub["employee_name"],
#                 "employer_name": stub["employer_name"],
#                 "pay_period_start_date": stub["pay_period_start_date"],
#                 "pay_period_end_date": stub["pay_period_end_date"],
#                 "ytd_earnings": stub["ytd_earnings"],
#                 "status": status
#             })
    
#     if duplicate_info:
#         print("\n  Duplicates found:")
#         for info in duplicate_info:
#             print(info)
    
#     originals = sum(1 for p in final_paystubs if p["status"] == "original")
#     duplicates = sum(1 for p in final_paystubs if p["status"] == "duplicate")
#     print(f"\n📊 Paystubs Summary:")
#     print(f"  Total documents: {len(final_paystubs)}")
#     print(f"  Originals: {originals}")
#     print(f"  Duplicates: {duplicates}")
    
#     return final_paystubs


# # ------------------------------------------------------------
# # 🧮 W2 extraction
# # ------------------------------------------------------------
# def extract_w2_data(json_data: Dict, filename: str) -> Dict[str, str]:
#     """Extract relevant fields from a W2 JSON file."""
#     return {
#         "filename": filename,
#         "employee_name": extract_field_from_json(
#             json_data, 
#             ["Employee Name", "Borrower Name", "EmployeeName", "Name"]
#         ),
#         "employer_name": extract_field_from_json(
#             json_data, 
#             ["Employer Name", "EmployerName", "Company Name"]
#         ),
#         "year": extract_field_from_json(
#             json_data, 
#             ["Tax Year", "Year", "W2 Year", "Wage Year"]
#         )
#     }


# def process_w2_files(input_folder: str) -> List[Dict]:
#     """Process all W2 JSON files and identify duplicates."""
#     w2s = []
    
#     input_path = Path(input_folder)
#     if not input_path.exists():
#         print(f"⚠️  Folder not found: {input_folder}")
#         return []
    
#     json_files = list(input_path.glob("*.json"))
    
#     if not json_files:
#         print(f"⚠️  No JSON files found in {input_folder}")
#         return []
    
#     print(f"\n📂 Processing W2 files from: {input_folder}")
#     print(f"Found {len(json_files)} JSON files")
    
#     for json_file in json_files:
#         try:
#             with open(json_file, 'r', encoding='utf-8') as f:
#                 data = json.load(f)
#                 w2_data = extract_w2_data(data, json_file.name)
#                 w2s.append(w2_data)
#                 print(f"  ✓ Processed: {json_file.name}")
#         except Exception as e:
#             print(f"  ✗ Error processing {json_file.name}: {str(e)}")
#             continue
    
#     groups = {}
#     for w2 in w2s:
#         key = "|".join([
#             w2["employee_name"].lower().strip(),
#             w2["employer_name"].lower().strip(),
#             w2["year"].lower().strip()
#         ])
        
#         if key not in groups:
#             groups[key] = []
#         groups[key].append(w2)
    
#     final_w2s = []
#     duplicate_info = []
    
#     for group in groups.values():
#         group.sort(key=lambda x: x["filename"])
        
#         for idx, w2 in enumerate(group):
#             status = "original" if idx == 0 else "duplicate"
#             if status == "duplicate":
#                 duplicate_info.append(f"  ⚠️  '{w2['filename']}' is duplicate of '{group[0]['filename']}'")
            
#             final_w2s.append({
#                 "document_type": "w2",
#                 "filename": w2["filename"],
#                 "employee_name": w2["employee_name"],
#                 "employer_name": w2["employer_name"],
#                 "year": w2["year"],
#                 "status": status
#             })
    
#     if duplicate_info:
#         print("\n  Duplicates found:")
#         for info in duplicate_info:
#             print(info)
    
#     originals = sum(1 for w in final_w2s if w["status"] == "original")
#     duplicates = sum(1 for w in final_w2s if w["status"] == "duplicate")
#     print(f"\n📊 W2s Summary:")
#     print(f"  Total documents: {len(final_w2s)}")
#     print(f"  Originals: {originals}")
#     print(f"  Duplicates: {duplicates}")
    
#     return final_w2s


# # ------------------------------------------------------------
# # 🏢 1120 extraction
# # ------------------------------------------------------------
# def extract_1120_data(json_data: Dict, filename: str) -> Dict[str, str]:
#     """Extract relevant fields from a 1120 JSON file."""
#     return {
#         "filename": filename,
#         "company_name": extract_field_from_json(
#             json_data,
#             ["Name", "Company Name", "Corporation Name", "Business Name", "Taxpayer Name"]
#         ),
#         "tax_year": extract_field_from_json(
#             json_data,
#             ["Tax Year", "Year", "Filing Year", "Return Year","1120 Year"]
#         ),
#         "beginning_date": extract_field_from_json(
#             json_data,
#             ["Beginning Date of Tax Year", "Start Date", "Tax Year Begin Date","Beginning Date Of Tax Year"]
#         ),
#         "end_date": extract_field_from_json(
#             json_data,
#             ["End Date of Tax Year", "Tax Year End Date", "Closing Date","Ending Date Of Tax Year"]
#         ),
#     }


# def process_1120_files(input_folder: str) -> List[Dict]:
#     """Process all 1120 JSON files and identify duplicates."""
#     forms_1120 = []

#     input_path = Path(input_folder)
#     if not input_path.exists():
#         print(f"⚠️  Folder not found: {input_folder}")
#         return []

#     json_files = list(input_path.glob("*.json"))
#     if not json_files:
#         print(f"⚠️  No JSON files found in {input_folder}")
#         return []

#     print(f"\n📂 Processing 1120 files from: {input_folder}")
#     print(f"Found {len(json_files)} JSON files")

#     for json_file in json_files:
#         try:
#             with open(json_file, 'r', encoding='utf-8') as f:
#                 data = json.load(f)
#                 form_data = extract_1120_data(data, json_file.name)
#                 forms_1120.append(form_data)
#                 print(f"  ✓ Processed: {json_file.name}")
#         except Exception as e:
#             print(f"  ✗ Error processing {json_file.name}: {str(e)}")
#             continue

#     groups = {}
#     for form in forms_1120:
#         key = "|".join([
#             form["company_name"].lower().strip(),
#             form["tax_year"].lower().strip(),
#             form["beginning_date"].lower().strip(),
#             form["end_date"].lower().strip()
#         ])
#         if key not in groups:
#             groups[key] = []
#         groups[key].append(form)

#     final_forms = []
#     duplicate_info = []

#     for group in groups.values():
#         group.sort(key=lambda x: x["filename"])
#         for idx, form in enumerate(group):
#             status = "original" if idx == 0 else "duplicate"
#             if status == "duplicate":
#                 duplicate_info.append(f"  ⚠️  '{form['filename']}' is duplicate of '{group[0]['filename']}'")

#             final_forms.append({
#                 "document_type": "1120",
#                 "filename": form["filename"],
#                 "company_name": form["company_name"],
#                 "tax_year": form["tax_year"],
#                 "beginning_date": form["beginning_date"],
#                 "end_date": form["end_date"],
#                 "status": status
#             })

#     if duplicate_info:
#         print("\n  Duplicates found:")
#         for info in duplicate_info:
#             print(info)

#     originals = sum(1 for f in final_forms if f["status"] == "original")
#     duplicates = sum(1 for f in final_forms if f["status"] == "duplicate")

#     print(f"\n📊 1120 Summary:")
#     print(f"  Total documents: {len(final_forms)}")
#     print(f"  Originals: {originals}")
#     print(f"  Duplicates: {duplicates}")

#     return final_forms


# # ------------------------------------------------------------
# # 🚀 MAIN ENTRY POINT
# # ------------------------------------------------------------
# def main():
#     """Main function to run the deduplication process."""
#     input_base = Path("input_docs")
#     paystub_folder = input_base / "Pay_stubs"
#     w2_folder = input_base / "w2"
#     form1120_folder = input_base / "1120"
#     output_file = "output.json"
    
#     if not input_base.exists():
#         print(f"❌ Error: '{input_base}' folder not found!")
#         print("   Please create the folder structure:")
#         print("   input_docs/")
#         print("   ├── Pay_stubs/")
#         print("   ├── w2/")
#         print("   └── 1120/")
#         return 1
    
#     try:
#         paystubs = process_paystub_files(str(paystub_folder))
#         w2s = process_w2_files(str(w2_folder))
#         forms_1120 = process_1120_files(str(form1120_folder))
        
#         if not paystubs and not w2s and not forms_1120:
#             print("\n⚠️  No documents processed. Output file not created.")
#             return 1
        
#         result = {
#             "finalisation": {
#                 "Paystubs": paystubs,
#                 "W2": w2s,
#                 "1120": forms_1120
#             }
#         }
        
#         with open(output_file, 'w', encoding='utf-8') as f:
#             json.dump(result, f, indent=2, ensure_ascii=False)
        
#         print(f"\n✅ Extraction complete! Output saved to: {output_file}")
#         return 0
        
#     except Exception as e:
#         print(f"\n❌ Error: {str(e)}")
#         return 1


# if __name__ == "__main__":
#     exit(main())



# import json
# from pathlib import Path
# from typing import Any, Dict, List
# from datetime import datetime
# import re


# # ------------------------------------------------------------
# # 🗓️ Date Normalizer with Invalid Date Marking
# # ------------------------------------------------------------
# def normalize_date(date_str: str) -> str:
#     """Convert detected date formats into MM/DD/YYYY format or mark invalid."""
#     if not date_str:
#         return ""

#     date_str = date_str.strip().replace(",", "").replace("  ", " ")

#     # Common date formats
#     date_formats = [
#         "%Y-%m-%d", "%d-%m-%Y", "%m-%d-%Y",
#         "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d",
#         "%b %d %Y", "%B %d %Y",
#         "%d %b %Y", "%d %B %Y",
#         "%Y.%m.%d", "%d.%m.%Y", "%m.%d.%Y",
#     ]

#     for fmt in date_formats:
#         try:
#             parsed_date = datetime.strptime(date_str, fmt)
#             return parsed_date.strftime("%m/%d/%Y")
#         except ValueError:
#             continue

#     # Handle YYYY-MM or MM/YYYY formats
#     match = re.match(r"(\d{4})[-/](\d{1,2})$", date_str)
#     if match:
#         year, month = match.groups()
#         try:
#             parsed_date = datetime(int(year), int(month), 1)
#             return parsed_date.strftime("%m/%d/%Y")
#         except Exception:
#             pass

#     # Try extracting numeric parts manually
#     digits = re.findall(r"\d{1,4}", date_str)
#     if len(digits) == 3:
#         digits_sorted = sorted(digits, key=len, reverse=True)
#         year = int(digits_sorted[0])
#         try:
#             month = int(digits_sorted[1])
#             day = int(digits_sorted[2])
#             parsed_date = datetime(year, month, day)
#             return parsed_date.strftime("%m/%d/%Y")
#         except Exception:
#             pass

#     # If none of the formats match, mark as invalid
#     return f"INVALID_DATE({date_str})"


# # ------------------------------------------------------------
# # 🔍 Recursive field extractor
# # ------------------------------------------------------------
# def extract_field_from_json(data: Any, field_names: List[str]) -> str:
#     """Search through nested JSON for given LabelNames."""
#     if not data:
#         return ""

#     if isinstance(data, list):
#         for item in data:
#             val = extract_field_from_json(item, field_names)
#             if val:
#                 return val

#     if isinstance(data, dict):
#         if data.get("LabelName") in field_names:
#             values = data.get("Values", [])
#             if values and values[0].get("Value"):
#                 return values[0]["Value"].strip()

#         if "ChildLabels" in data:
#             val = extract_field_from_json(data["ChildLabels"], field_names)
#             if val:
#                 return val

#         for v in data.values():
#             val = extract_field_from_json(v, field_names)
#             if val:
#                 return val

#     return ""


# # ------------------------------------------------------------
# # 🧭 Detect document type based on SkillName
# # ------------------------------------------------------------
# def detect_document_type(json_data: Dict) -> str:
#     """Detect type from SkillName (IC - Paystubs / IC - W2 / IC - 1120)."""
#     for section in json_data.get("Summary", []):
#         skill = section.get("SkillName", "").lower()
#         if "paystub" in skill:
#             return "paystub"
#         elif "w2" in skill:
#             return "w2"
#         elif "1120" in skill:
#             return "1120"
#     return "unknown"


# # ------------------------------------------------------------
# # 🧾 PAYSTUB extraction
# # ------------------------------------------------------------
# def extract_paystub_data(json_data: Dict, filename: str) -> Dict[str, str]:
#     start_date = extract_field_from_json(json_data, ["Pay Period Start Date", "PayPeriodStartDate", "Period Start Date"])
#     end_date = extract_field_from_json(json_data, ["Pay Period End Date", "PayPeriodEndDate", "Period End Date", "Pay Date"])

#     return {
#         "filename": filename,
#         "document_type": "paystub",
#         "employee_name": extract_field_from_json(json_data, ["Employee Name", "Borrower Name", "EmployeeName", "Name"]),
#         "employer_name": extract_field_from_json(json_data, ["Employer Name", "EmployerName", "Company Name"]),
#         "pay_period_start_date": normalize_date(start_date),
#         "pay_period_end_date": normalize_date(end_date),
#         "ytd_earnings": extract_field_from_json(json_data, ["YTD Earnings", "Year to Date Earnings", "YTD Gross Pay"]),
#     }


# # ------------------------------------------------------------
# # 🧮 W2 extraction — skip date normalization
# # ------------------------------------------------------------
# def extract_w2_data(json_data: Dict, filename: str) -> Dict[str, str]:
#     """W2 only has year, not full date — keep as-is."""
#     year = extract_field_from_json(json_data, ["Tax Year", "Year", "W2 Year", "Wage Year"])
#     year = year.strip() if year else ""

#     # Keep only 4-digit numeric year
#     match = re.match(r"^\d{4}$", year)
#     if not match:
#         year = f"INVALID_YEAR({year})" if year else ""

#     return {
#         "filename": filename,
#         "document_type": "w2",
#         "employee_name": extract_field_from_json(json_data, ["Employee Name", "Borrower Name", "EmployeeName", "Name"]),
#         "employer_name": extract_field_from_json(json_data, ["Employer Name", "EmployerName", "Company Name"]),
#         "year": year,
#     }


# # ------------------------------------------------------------
# # 🏢 1120 extraction
# # ------------------------------------------------------------
# def extract_1120_data(json_data: Dict, filename: str) -> Dict[str, str]:
#     beginning_date = extract_field_from_json(json_data, ["Beginning Date Of Tax Year"])
#     end_date = extract_field_from_json(json_data, ["Ending Date Of Tax Year", "Tax Year End Date", "Closing Date"])

#     return {
#         "filename": filename,
#         "document_type": "1120",
#         "company_name": extract_field_from_json(json_data, ["Name", "Company Name", "Corporation Name", "Business Name", "Taxpayer Name"]),
#         "tax_year": extract_field_from_json(json_data, ["Tax Year", "Year", "Filing Year", "Return Year", "1120 Year"]),
#         "beginning_date": normalize_date(beginning_date),
#         "end_date": normalize_date(end_date),
#     }


# # ------------------------------------------------------------
# # 🧩 Process folder
# # ------------------------------------------------------------
# def process_input_folder(input_folder: str):
#     input_path = Path(input_folder)
#     if not input_path.exists():
#         print(f"❌ Input folder '{input_folder}' not found.")
#         return None

#     paystubs, w2s, forms_1120 = [], [], []

#     print(f"\n📂 Scanning folder: {input_path}\n")
#     for json_file in input_path.glob("*.json"):
#         try:
#             with open(json_file, encoding="utf-8") as f:
#                 data = json.load(f)

#             doc_type = detect_document_type(data)
#             if doc_type == "paystub":
#                 paystubs.append(extract_paystub_data(data, json_file.name))
#                 print(f"  ✓ {json_file.name} → PAYSTUB")
#             elif doc_type == "w2":
#                 w2s.append(extract_w2_data(data, json_file.name))
#                 print(f"  ✓ {json_file.name} → W2")
#             elif doc_type == "1120":
#                 forms_1120.append(extract_1120_data(data, json_file.name))
#                 print(f"  ✓ {json_file.name} → 1120")
#             else:
#                 print(f"  ⚠️ Unknown type: {json_file.name}")

#         except Exception as e:
#             print(f"  ✗ Error in {json_file.name}: {e}")

#     return {"Paystubs": paystubs, "W2s": w2s, "1120": forms_1120}


# # ------------------------------------------------------------
# # 🧩 Duplicate detection
# # ------------------------------------------------------------
# def detect_duplicates(data: Dict[str, List[Dict]]) -> Dict[str, List[Dict]]:
#     """Mark duplicates within each document type."""
#     unique = {"Paystubs": [], "W2s": [], "1120": []}
#     seen = {"Paystubs": set(), "W2s": set(), "1120": set()}

#     # Paystub duplicates (by employee, employer, end_date)
#     for item in data["Paystubs"]:
#         key = (item.get("employee_name", "").lower(),
#                item.get("employer_name", "").lower(),
#                item.get("pay_period_end_date", "").lower())
#         if key not in seen["Paystubs"]:
#             seen["Paystubs"].add(key)
#             item["status"] = "original"
#         else:
#             item["status"] = "duplicate"
#             print(f"  ⚠️ Duplicate Paystub: {item['filename']}")
#         unique["Paystubs"].append(item)

#     # W2 duplicates (by employee, employer, year)
#     for item in data["W2s"]:
#         key = (item.get("employee_name", "").lower(),
#                item.get("employer_name", "").lower(),
#                item.get("year", "").lower())
#         if key not in seen["W2s"]:
#             seen["W2s"].add(key)
#             item["status"] = "original"
#         else:
#             item["status"] = "duplicate"
#             print(f"  ⚠️ Duplicate W2: {item['filename']}")
#         unique["W2s"].append(item)

#     # 1120 duplicates (by company_name, tax_year, start, end)
#     for item in data["1120"]:
#         key = (item.get("company_name", "").lower(),
#                item.get("tax_year", "").lower(),
#                item.get("beginning_date", "").lower(),
#                item.get("end_date", "").lower())
#         if key not in seen["1120"]:
#             seen["1120"].add(key)
#             item["status"] = "original"
#         else:
#             item["status"] = "duplicate"
#             print(f"  ⚠️ Duplicate 1120: {item['filename']}")
#         unique["1120"].append(item)

#     return unique


# # ------------------------------------------------------------
# # 🚀 MAIN
# # ------------------------------------------------------------
# def main():
#     input_folder = "input_docs"  # 👈 Folder containing your JSONs
#     output_file = "output.json"

#     print("\n🚀 Starting extraction...")
#     extracted = process_input_folder(input_folder)
#     if not extracted:
#         return

#     print("\n🔁 Checking for duplicates...")
#     final = detect_duplicates(extracted)

#     result = {"finalisation": final}

#     with open(output_file, "w", encoding="utf-8") as f:
#         json.dump(result, f, indent=2, ensure_ascii=False)

#     print(f"\n✅ Extraction completed! Saved to '{output_file}'")
#     print(f"📊 Summary → Paystubs: {len(final['Paystubs'])}, W2s: {len(final['W2s'])}, 1120: {len(final['1120'])}")


# if __name__ == "__main__":
#     main()


import json
from pathlib import Path
from typing import Any, Dict, List
from datetime import datetime


# ------------------------------------------------------------
# 🔍 Recursive field extractor
# ------------------------------------------------------------
def extract_field_from_json(data: Any, field_names: List[str]) -> str:
    """Search through nested JSON for given LabelNames."""
    if not data:
        return ""

    if isinstance(data, list):
        for item in data:
            val = extract_field_from_json(item, field_names)
            if val:
                return val

    if isinstance(data, dict):
        # Match on LabelName
        if data.get("LabelName") in field_names:
            values = data.get("Values", [])
            if values and values[0].get("Value"):
                return values[0]["Value"].strip()

        # Explore child structures
        if "ChildLabels" in data:
            val = extract_field_from_json(data["ChildLabels"], field_names)
            if val:
                return val

        for v in data.values():
            val = extract_field_from_json(v, field_names)
            if val:
                return val

    return ""


# ------------------------------------------------------------
# 📅 Date formatter
# ------------------------------------------------------------
def format_date(date_str: str) -> str:
    """Normalize various date formats into mm/dd/yyyy. If invalid, mark as invalid."""
    if not date_str:
        return ""

    # Common date formats to try
    formats = ["%m/%d/%Y", "%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%b %d, %Y", "%B %d, %Y"]

    for fmt in formats:
        try:
            parsed = datetime.strptime(date_str.strip(), fmt)
            return parsed.strftime("%m/%d/%Y")
        except ValueError:
            continue

    # Invalid date
    return f"{date_str} (invalid date)"


# ------------------------------------------------------------
# 🧭 Detect document type
# ------------------------------------------------------------
def detect_document_type(json_data: Dict) -> str:
    for section in json_data.get("Summary", []):
        skill = section.get("SkillName", "").lower()
        if "paystub" in skill:
            return "paystub"
        elif "w2" in skill:
            return "w2"
        elif "1120" in skill:
            return "1120"
    return "unknown"


# ------------------------------------------------------------
# 🧾 PAYSTUB extraction
# ------------------------------------------------------------
def extract_paystub_data(json_data: Dict, filename: str) -> Dict[str, str]:
    data = {
        "filename": filename,
        "document_type": "paystub",
        "employee_name": extract_field_from_json(json_data, ["Employee Name", "Borrower Name", "EmployeeName", "Name"]),
        "employer_name": extract_field_from_json(json_data, ["Employer Name", "EmployerName", "Company Name"]),
        "pay_period_start_date": format_date(extract_field_from_json(json_data, ["Pay Period Start Date", "PayPeriodStartDate", "Period Start Date"])),
        "pay_period_end_date": format_date(extract_field_from_json(json_data, ["Pay Period End Date", "PayPeriodEndDate", "Period End Date", "Pay Date"])),
        "ytd_earnings": extract_field_from_json(json_data, ["YTD Earnings", "Year to Date Earnings", "YTD Gross Pay"]),
    }
    return data


# ------------------------------------------------------------
# 🧮 W2 extraction
# ------------------------------------------------------------
def extract_w2_data(json_data: Dict, filename: str) -> Dict[str, str]:
    data = {
        "filename": filename,
        "document_type": "w2",
        "employee_name": extract_field_from_json(json_data, ["Employee Name", "Borrower Name", "EmployeeName", "Name"]),
        "employer_name": extract_field_from_json(json_data, ["Employer Name", "EmployerName", "Company Name"]),
        "year": extract_field_from_json(json_data, ["Tax Year", "Year", "W2 Year", "Wage Year"]),
    }
    return data


# ------------------------------------------------------------
# 🏢 1120 extraction
# ------------------------------------------------------------
def extract_1120_data(json_data: Dict, filename: str) -> Dict[str, str]:
    data = {
        "filename": filename,
        "document_type": "1120",
        "company_name": extract_field_from_json(json_data, ["Name", "Company Name", "Corporation Name", "Business Name", "Taxpayer Name"]),
        "tax_year": extract_field_from_json(json_data, ["Tax Year", "Year", "Filing Year", "Return Year", "1120 Year"]),
        "beginning_date": format_date(extract_field_from_json(json_data, ["Beginning Date Of Tax Year"])),
        "end_date": format_date(extract_field_from_json(json_data, ["Ending Date Of Tax Year", "Tax Year End Date", "Closing Date"])),
    }
    return data


# ------------------------------------------------------------
# 🧩 Process folder
# ------------------------------------------------------------
def process_input_folder(input_folder: str):
    input_path = Path(input_folder)
    if not input_path.exists():
        print(f"❌ Input folder '{input_folder}' not found.")
        return None

    paystubs, w2s, forms_1120, invalid_files = [], [], [], []

    print(f"\n📂 Scanning folder: {input_path}\n")
    for json_file in input_path.glob("*.json"):
        try:
            with open(json_file, encoding="utf-8") as f:
                data = json.load(f)

            doc_type = detect_document_type(data)
            extracted = None

            if doc_type == "paystub":
                extracted = extract_paystub_data(data, json_file.name)
                required_fields = ["employee_name", "employer_name", "pay_period_end_date"]

            elif doc_type == "w2":
                extracted = extract_w2_data(data, json_file.name)
                required_fields = ["employee_name", "employer_name", "year"]

            elif doc_type == "1120":
                extracted = extract_1120_data(data, json_file.name)
                required_fields = ["company_name", "tax_year", "end_date"]

            else:
                print(f"  ⚠️ Unknown type: {json_file.name}")
                continue

            # Check for missing key fields
            missing = {k: v for k, v in extracted.items() if k in required_fields and not v}
            if missing:
                print(f"  ⚠️ Invalid file: {json_file.name} (missing {list(missing.keys())})")
                invalid_files.append({"filename": json_file.name, "missing_fields": missing})
                continue  # Skip processing

            if doc_type == "paystub":
                paystubs.append(extracted)
                print(f"  ✓ {json_file.name} → PAYSTUB")
            elif doc_type == "w2":
                w2s.append(extracted)
                print(f"  ✓ {json_file.name} → W2")
            elif doc_type == "1120":
                forms_1120.append(extracted)
                print(f"  ✓ {json_file.name} → 1120")

        except Exception as e:
            print(f"  ✗ Error in {json_file.name}: {e}")

    return {"Paystubs": paystubs, "W2s": w2s, "1120": forms_1120, "Invalid Files": invalid_files}


# ------------------------------------------------------------
# 🧩 Duplicate detection
# ------------------------------------------------------------
def detect_duplicates(data: Dict[str, List[Dict]]) -> Dict[str, List[Dict]]:
    unique = {"Paystubs": [], "W2s": [], "1120": [], "Invalid Files": data.get("Invalid Files", [])}
    seen = {"Paystubs": set(), "W2s": set(), "1120": set()}

    # Paystub duplicates (by employee, employer, end_date)
    for item in data["Paystubs"]:
        key = (item.get("employee_name", "").lower(),
               item.get("employer_name", "").lower(),
               item.get("pay_period_end_date", "").lower())
        if key not in seen["Paystubs"]:
            seen["Paystubs"].add(key)
            item["status"] = "original"
        else:
            item["status"] = "duplicate"
            print(f"  ⚠️ Duplicate Paystub: {item['filename']}")
        unique["Paystubs"].append(item)

    # W2 duplicates (by employee, employer, year)
    for item in data["W2s"]:
        key = (item.get("employee_name", "").lower(),
               item.get("employer_name", "").lower(),
               item.get("year", "").lower())
        if key not in seen["W2s"]:
            seen["W2s"].add(key)
            item["status"] = "original"
        else:
            item["status"] = "duplicate"
            print(f"  ⚠️ Duplicate W2: {item['filename']}")
        unique["W2s"].append(item)

    # 1120 duplicates (by company_name, tax_year)
    for item in data["1120"]:
        key = (item.get("company_name", "").lower(),
               item.get("tax_year", "").lower(),
               item.get("beginning_date", "").lower(),
               item.get("end_date", "").lower())
        if key not in seen["1120"]:
            seen["1120"].add(key)
            item["status"] = "original"
        else: 
            item["status"] = "duplicate"
            print(f"  ⚠️ Duplicate 1120: {item['filename']}")
        unique["1120"].append(item)

    return unique


# ------------------------------------------------------------
# 🚀 MAIN
# ------------------------------------------------------------
def main():
    input_folder = "input_docs"
    output_file = "output.json"

    print("\n🚀 Starting extraction...")
    extracted = process_input_folder(input_folder)
    if not extracted:
        return

    print("\n🔁 Checking for duplicates...")
    final = detect_duplicates(extracted)

    result = {"finalisation": final}

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Extraction completed! Saved to '{output_file}'")
    print(f"📊 Summary → Paystubs: {len(final['Paystubs'])}, W2s: {len(final['W2s'])}, 1120: {len(final['1120'])}, Invalid: {len(final['Invalid Files'])}")


if __name__ == "__main__":
    main()
