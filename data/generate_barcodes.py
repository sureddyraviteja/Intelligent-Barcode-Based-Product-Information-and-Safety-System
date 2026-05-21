import barcode
from barcode.writer import ImageWriter
import os

os.makedirs("barcodes", exist_ok=True)

for i in range(1001, 1026):
    code = barcode.get('code128', str(i), writer=ImageWriter())
    code.save(f"barcodes/{i}")
    print(f"Generated barcode {i}")

print("All barcodes saved in /barcodes folder!")