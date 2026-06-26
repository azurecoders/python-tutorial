import json

sales_data = [
     {"product": "Laptop", "category": "Electronics", "price": 999.99, "quantity": 5, "sales_rep": "Alice"},
    {"product": "Mouse", "category": "Electronics", "price": 29.99, "quantity": 20, "sales_rep": "Bob"}
]

def save_report_to_json(data, filename="sales_report.json"):
    """Save summary report as JSON file"""
    try:
        with open(filename, "w") as file:
            json.dump(data, file,indent=2)
        print(f"Report saved to {filename}")
    except Exception as e:
        print(f"Error saving json {e}")

# save_report_to_json(sales_data)

def load_reports_from_json(filename="sales_report.json"):
    """Load reports from JSON file"""
    try:
        with open(filename, "r") as file:
            content = json.load(file)
        print(f"Config loaded from {filename}")
        return content
    except FileNotFoundError:
        print(f"Config file '{filename}' not found")
        return {}
    except json.JSONDecodeError:
        print(f"Invalid JSON in '{filename}'")

# print(load_reports_from_json())