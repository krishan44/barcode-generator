import os
import barcode
from barcode.writer import ImageWriter
from datetime import datetime

# Create output directory
output_dir = "generated_barcodes"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Configuration
NUM_BARCODES = 500
BARCODE_FORMAT = 'code128'  
START_ID = 1000001  

print(f"🔄 Starting barcode generation at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"📊 Generating {NUM_BARCODES} barcodes in '{output_dir}/' directory...")

try:
    for i in range(NUM_BARCODES):
        # Generate sequential ID (e.g., 10001, 10002, etc.)
        barcode_id = str(START_ID + i)
        
        # Create barcode object with ImageWriter
        ean = barcode.get(BARCODE_FORMAT, barcode_id, ImageWriter())
        
        # Define file path (without extension - PIL will add .png)
        filename = os.path.join(output_dir, f"barcode_{barcode_id}")
        
        # Save barcode as PNG image
        ean.save(filename, options={
            'module_width': 0.5,      # Width of bars (mm)
            'module_height': 15.0,    # Height of bars (mm)
            'quiet_zone': 5,          # Quiet zone around barcode
            'font_size': 10,          # Font size for number display
            'text_distance': 5        # Distance between barcode and text
        })
        
        # Progress indicator
        if (i + 1) % 50 == 0:
            print(f"✅ Generated {i + 1}/{NUM_BARCODES} barcodes")
    
    print(f"\n✨ Success! All {NUM_BARCODES} barcodes generated!")
    print(f"📁 Location: {os.path.abspath(output_dir)}")
    print(f"📦 File format: PNG (ready to print)")
    
except Exception as e:
    print(f"❌ Error: {e}")
    raise
