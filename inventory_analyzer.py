import csv

# Open and read the inventory CSV file
try:
    with open("inventory_data.csv", "r") as file:
        reader = csv.DictReader(file)

        # Go through each product
        for row in reader:
            try:
                # Convert values to integers
                stock_level = int(row["stock_level"])
                reorder_threshold = int(row["reorder_threshold"])

                # Check if stock is below threshold
                if stock_level < reorder_threshold:
                    print("Product ID:", row["product_id"])
                    print("Category:", row["category"])
                    print("--------------------")

            except (ValueError, TypeError, KeyError):
                print("Skipping row with invalid or missing data:", row)

except FileNotFoundError:
    print("Error: inventory_data.csv file not found.")