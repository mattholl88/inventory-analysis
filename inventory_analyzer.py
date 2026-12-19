import csv
from pathlib import Path


def parse_stock_level(value):
    """Convert stock data to a number; treat 'Out of Stock' as zero."""
    cleaned = value.strip().lower()
    if cleaned in {"out of stock", "out-of-stock"}:
        return 0
    return float(cleaned)


def find_items_to_reorder(csv_file):
    items_to_reorder = []
    invalid_rows = []

    with open(csv_file, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "product_id", "category", "stock_level",
            "reorder_threshold", "unit_price"
        }
        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("The CSV file is missing one or more required columns.")

        for row_number, row in enumerate(reader, start=2):
            try:
                product_id = (row.get("product_id") or "").strip()
                category = (row.get("category") or "").strip()
                stock_text = (row.get("stock_level") or "").strip()
                threshold_text = (row.get("reorder_threshold") or "").strip()

                if not product_id or not category:
                    raise ValueError("product_id or category is missing")
                if not threshold_text:
                    raise ValueError("reorder_threshold is missing")

                stock_level = parse_stock_level(stock_text)
                reorder_threshold = float(threshold_text)

                if stock_level < 0 or reorder_threshold < 0:
                    raise ValueError("stock values cannot be negative")

                if stock_level < reorder_threshold:
                    items_to_reorder.append((product_id, category))

            except (ValueError, TypeError) as error:
                invalid_rows.append((row_number, str(error)))

    return items_to_reorder, invalid_rows


def main():
    csv_file = Path(__file__).with_name("inventory_data.csv")

    try:
        items, invalid_rows = find_items_to_reorder(csv_file)
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        return

    print("ITEMS THAT NEED REORDERING")
    print("--------------------------")

    if items:
        for product_id, category in items:
            print(f"Product ID: {product_id} | Category: {category}")
    else:
        print("No items currently need reordering.")

    if invalid_rows:
        print("\nDATA QUALITY WARNINGS")
        print("---------------------")
        for row_number, reason in invalid_rows:
            print(f"CSV row {row_number}: {reason}")


if __name__ == "__main__":
    main()
# Inventory analysis feature developed using GitHub Copilot.