import csv

sales_data = [
     {"product": "Laptop", "category": "Electronics", "price": 999.99, "quantity": 5, "sales_rep": "Alice"},
    {"product": "Mouse", "category": "Electronics", "price": 29.99, "quantity": 20, "sales_rep": "Bob"}
]

def save_sales_to_csv(data, filename="sales_data.csv"):
    try:
        with open(filename, "w", newline="") as file:
            fieldnames = data[0].keys()

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        print(f"Data saved to {filename}")
    except Exception as e:
        print(f"Error saving CSV: {e}")
    
# save_sales_to_csv(sales_data)

def load_sales_from_csv(filename="sales_data.csv"):
    try:
        data = []
        with open(filename,"r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["price"] = float(row["price"])
                row["quantity"] = int(row["quantity"])
                data.append(row)
        print(f"Loaded {len(data)} records from {filename}")
        return data
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return None

print(load_sales_from_csv())