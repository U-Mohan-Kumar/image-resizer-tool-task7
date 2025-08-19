import os
from PIL import Image

# ─── Configuration ─────────────────────────────────────────────
INPUT_FOLDER = 'images'           # Source folder with original images
OUTPUT_FOLDER = 'resized'         # Destination folder for resized images
TARGET_SIZE = (800, 600)          # Resize dimensions (width, height)
OUTPUT_FORMAT = 'PNG'             # Desired format: PNG, JPEG, etc.

# ─── Setup ─────────────────────────────────────────────────────
def ensure_output_folder(path):
    """Create output folder if it doesn't exist."""
    os.makedirs(path, exist_ok=True)

def is_image_file(filename):
    """Check if file has a valid image extension."""
    return filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif'))

# ─── Core Logic ────────────────────────────────────────────────
def resize_and_convert_images():
    ensure_output_folder(OUTPUT_FOLDER)
    files = os.listdir(INPUT_FOLDER)

    for file in files:
        if is_image_file(file):
            try:
                input_path = os.path.join(INPUT_FOLDER, file)
                with Image.open(input_path) as img:
                    resized = img.resize(TARGET_SIZE)
                    base_name = os.path.splitext(file)[0]
                    output_file = f"{base_name}.{OUTPUT_FORMAT.lower()}"
                    output_path = os.path.join(OUTPUT_FOLDER, output_file)
                    resized.save(output_path, OUTPUT_FORMAT)
                    print(f"[✔] Saved: {output_path}")
            except Exception as error:
                print(f"[✘] Error processing {file}: {error}")

# ─── Execution ─────────────────────────────────────────────────
if __name__ == "__main__":
    resize_and_convert_images()