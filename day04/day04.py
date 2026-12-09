
def min_command(barcode):
    n = len(barcode)

    for p in range(1, n + 1):
        seen = {}
        valid = True

        for i, char in enumerate(barcode):
            if char == "?":
                continue

            remainder = i % p

            if remainder in seen and seen[remainder] != char:
                valid = False
                break

            seen[remainder] = char

        if valid:
            return p

from pathlib import Path
input_path = Path(__file__).with_name("input.txt")
with open(input_path, "r") as file:
    barcodes = file.read().splitlines()

total = 0
onebigbarcode = "".join(barcodes)
total = min_command(onebigbarcode)
'''for barcode in barcodes:
    total += min_command(barcode)'''


print(total)
