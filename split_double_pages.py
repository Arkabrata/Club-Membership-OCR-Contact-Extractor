from PIL import Image
import os

# Input folder where your current images are
INPUT_FOLDER = "/Users/rarerabbit/Documents/Project_Docs/OCR CODE/images"
OUTPUT_FOLDER = os.path.join(INPUT_FOLDER, "split_pages")
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Process all image files
for file in sorted(os.listdir(INPUT_FOLDER)):
    if file.lower().endswith((".png", ".jpg", ".jpeg")):
        path = os.path.join(INPUT_FOLDER, file)
        img = Image.open(path)
        width, height = img.size

        left_half = img.crop((0, 0, width // 2, height))
        right_half = img.crop((width // 2, 0, width, height))

        base = os.path.splitext(file)[0]
        left_half.save(os.path.join(OUTPUT_FOLDER, f"{base}_left.png"))
        right_half.save(os.path.join(OUTPUT_FOLDER, f"{base}_right.png"))

        print(f"Split {file} into {base}_left.png and {base}_right.png")

print("\nAll double-page images have been split into single pages.")
