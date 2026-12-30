import csv
from collections import defaultdict
from decimal import Decimal

def merge_stock(input_file, output_file):
    stock = defaultdict(Decimal)

    with open(input_file, encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            barcode = row["Barcode"].strip().upper()
            quantity = Decimal(row["Qty"])
            stock[barcode] += quantity

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Barcode", "Total Qty"])

        for barcode, quantity in sorted(stock.items()):
            writer.writerow([barcode, quantity])

    print("Stock merged successfully!")

if __name__ == "__main__":
    merge_stock("stock.csv", "merged_stock.csv")
