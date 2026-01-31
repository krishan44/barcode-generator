# Barcode Generator for ID Cards

This project generates 500 sequential Code 128 barcodes in PNG format, suitable for printing on ID cards or stamps.

## Features
- ✅ Generates 500 sequential barcodes
- ✅ Code 128 format (industry standard)
- ✅ High-quality PNG images with optimal size for ID cards
- ✅ Sequential numbering (10001-10500)
- ✅ Ready to print

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the generator:**
   ```bash
   python barcode_generator.py
   ```

2. **Output:**
   - All barcodes will be saved in the `generated_barcodes/` folder
   - Each barcode is a PNG file named `barcode_XXXXX.png`
   - Images include both barcode and readable number

## Customization

Edit `barcode_generator.py` to customize:

- **Number of barcodes:** Change `NUM_BARCODES = 500`
- **Starting ID:** Change `START_ID = 10001`
- **Barcode format:** Change `BARCODE_FORMAT = 'code128'` (options: code128, code39, ean13, etc.)
- **Size options:** Modify the `options` dictionary:
  - `module_width`: Bar thickness (in mm)
  - `module_height`: Bar height (in mm)
  - `font_size`: Size of printed numbers
  - `text_distance`: Space between barcode and text

## Printing Tips

- **Recommended size:** 2-3 inches wide for ID cards
- **Quality:** Use 300 DPI printer for best results
- **Material:** Photo paper or card stock recommended
- **Testing:** Print a sample first to verify size

## Requirements

- Python 3.6+
- python-barcode (barcode generation)
- pillow (image handling)
