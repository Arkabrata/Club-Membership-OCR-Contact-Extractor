import os
import re
from PIL import Image
import pytesseract
import pandas as pd

# Paths
IMAGE_FOLDER = '/Users/rarerabbit/Documents/Project_Docs/OCR CODE/images/split_pages'
OUTPUT_FILE = 'contacts_extracted_flexible.xlsx'


def extract_contacts_from_lines(lines, filename):
    contacts = []
    current_block = []
    
    for line in lines:
        if re.search(r'\([A-Z]-\d{3}\)', line.strip()):
            if current_block:
                contacts.append(parse_contact_block(current_block, filename))
                current_block = []
        current_block.append(line)

    if current_block:
        contacts.append(parse_contact_block(current_block, filename))

    return contacts

def parse_contact_block(block_lines, filename):
    block_text = ' '.join(block_lines)
    

    name_match = re.search(r'([A-Z][A-Z\s]+)\s+\([A-Z]-\d{3}\)', block_text)
    mobile = re.search(r'Mobile\s*[:\-]?\s*(\d{10})', block_text, re.IGNORECASE)
    email = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', block_text)
    dob = re.search(r'Date of Birth\s*[:\-]?\s*([\d./-]+)', block_text, re.IGNORECASE)
    residence = re.search(r'Residence\s*[:\-]?\s*(.+?)(?=Mobile|Email|Date|$)', block_text, re.IGNORECASE)

    return {
        'File': filename,
        'Name': name_match.group(1).strip() if name_match else None,
        'Mobile': mobile.group(1) if mobile else None,
        'Email': email.group(0) if email else None,
        'Date of Birth': dob.group(1) if dob else None,
        'Residence': residence.group(1).strip() if residence else None
    }

# Main loop
all_contacts = []

for fname in sorted(os.listdir(IMAGE_FOLDER)):
    if fname.lower().endswith(('.png', '.jpg', '.jpeg')):
        print(f"🔍 Processing: {fname}")
        img_path = os.path.join(IMAGE_FOLDER, fname)
        text = pytesseract.image_to_string(Image.open(img_path), config='--psm 6')
        lines = text.splitlines()
        extracted = extract_contacts_from_lines(lines, fname)
        all_contacts.extend(extracted)


df = pd.DataFrame(all_contacts)
df.to_excel(OUTPUT_FILE, index=False)
print(f"\nExtracted {len(df)} contacts to {OUTPUT_FILE}")
