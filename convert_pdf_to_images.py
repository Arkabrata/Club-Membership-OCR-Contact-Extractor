from pdf2image import convert_from_path
import os

# 🔁 INPUT: Your scanned PDF file
PDF_FILE = '/Users/rarerabbit/Desktop/SKM_C251i25080520060.pdf'
OUTPUT_FOLDER = '/Users/rarerabbit/Documents/Project_Docs/OCR CODE/images'

# 🖼️ Convert all pages to high-quality PNGs
print("⏳ Converting PDF to images...")
pages = convert_from_path(PDF_FILE, dpi=300)

for idx, page in enumerate(pages):
    filename = os.path.join(OUTPUT_FOLDER, f"{idx+1}.png")
    page.save(filename, 'PNG')
    print(f"✅ Saved {filename}")

print(f"\n🎉 Done! Total pages converted: {len(pages)}")
