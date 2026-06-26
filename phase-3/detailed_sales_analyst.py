import csv
import json
from datetime import datetime

# ===== LEVEL 2 FUNCTIONS =====

def calculate_total_revenue(data):
    """Calculate total revenue from all sales"""
    total_revenue = 0
    for items in data:
        total_revenue = total_revenue + (items["quantity"] * items["price"])
    
    return total_revenue

def get_category_totals(data):
    """Calculate total revenue per category"""
    category_revenue = {}
    for items in data:
        item_category = items["category"]
        if item_category not in category_revenue:
            category_revenue[item_category] = items["price"] * items["quantity"]
        else:
            category_revenue[item_category] = category_revenue[item_category] + (items["price"] * items["quantity"])

    return category_revenue

def find_best_selling_product(data):
    """Find the product with the highest revenue"""
    highest_revenue = 0
    best_product = None

    for items in data:
        revenue = items["price"] * items["quantity"]
        product_name = items["product"]

        if revenue > highest_revenue:
            highest_revenue = revenue
            best_product = product_name

    return {best_product: highest_revenue}

def get_sales_rep_performance(data):
    """Calculate revenue and count of sales per sales rep"""
    sales_rep = {}
    for items in data:
        sale_rep = items["sales_rep"]
        revenue = items["quantity"] * items["price"]
        if sale_rep not in sales_rep:
            sales_rep[sale_rep] = revenue
        else:
            sales_rep[sale_rep] = sales_rep[sale_rep] + revenue

    return sales_rep

def filter_top_performers(data, threshold):
    """Return sales with revenue above threshold"""
    best_performer = {}

    for items in data:
        revenue = items['price'] * items['quantity']
        if revenue > threshold:
            best_performer[items['product']] = revenue
    
    return best_performer

# ===== LEVEL 3 FUNCTIONS =====

def save_sales_to_csv(data, filename="sales_data.csv"):
    """Save sales data to CSV with error handling"""
    try:
        with open(filename, "w") as file:
            fieldname = data[0].keys()

            writer = csv.DictWriter(file, fieldnames=fieldname)
            writer.writeheader()
            writer.writerows(data)
        print(f"Data saved to {filename}")
    except Exception as e:
        print(f"Failed to save data in '{filename}'")
        return None;

def load_sales_from_csv(filename="sales_data.csv"):
    """Load sales data from CSV with error handling"""
    try:
        data = []
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append({
                    "product":row["product"],
                    "category":row["category"],
                    "price":float(row["price"]),
                    "quantity":int(row["quantity"]),
                    "sales_rep":row["sales_rep"],
                })
        print(f"Loaded {len(data)} records from '{filename}'")
    except FileNotFoundError:
        print(f"The file '{filename}' is not present")
        return None
    except ValueError as e:
        print(f"Invalid data error: {e}")
        return None
    except Exception as e:
        print(f"Unknown error occured: {e}")
        return None

def save_report_to_json(report_data, filename="sales_report.json"):
    """Save summary report as JSON with error handling"""
    try:
        with open(filename, "w") as file:
            json.dump(report_data, file, indent=2)
        print(f"Data saved as JSON in file '{filename}'")
    except Exception as e:
        print(f"Failed to save report as JSON: {e}")
        return None

def load_reports_from_json(filename="sales_report.json"):
    """Load summary report from JSON with error handling"""
    try:
        with open(filename, "r") as file:
            content = json.load(file)
            return content;
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None
    except json.JSONDecodeError:
        print(f"Invalid JSON in '{filename}'")
        return None

def generate_summary_report(data):
    """Print a comprehensive summary report"""
    total = calculate_total_revenue(data)
    categories = get_category_totals(data)
    best_product = find_best_selling_product(data)
    sales_rep = get_sales_rep_performance(data)
    top_sales = filter_top_performers(data, 300)

    print("=" * 50)
    print("SALES PERFORMANCE REPORT")
    print("=" * 50)
    print(f"\n📊 Total Revenue: ${total:,.2f}")
    print("=" * 50)
    print(f"\n📊 Categories Revenue: {categories}")
    print("=" * 50)
    print(f"\n📊 Best Product: {best_product}")
    print("=" * 50)
    print(f"\n📊 Sales Rep: {sales_rep}")
    print("=" * 50)
    print(f"\n📊 Top Sales: {top_sales}")
    print("=" * 50)
    print(f"\n📊 Generated At: {datetime.now().isoformat()}")

    return {
        "total_revenue": calculate_total_revenue(data),
        "category_totals": get_category_totals(data),
        "best_product": find_best_selling_product(data),
        "sales_rep_performance": get_sales_rep_performance(data),
        "top_sales": filter_top_performers(data, 300),
        "total_products": len(data),
        "generated_at": datetime.now().isoformat()
    }

def save_report_with_timestamp(data, base_filename="sales_report"):
    """Save report with timestamp in filename"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{base_filename}_{timestamp}.json"

    with open(filename, "w") as file:
        json.dump(data, file, indent=2)
    print(f"Data saved in {filename}")

def main():
    """Main program with full error handling"""

    try:
        data = load_sales_from_csv()
        if data is None:
            print("No existing data found. Using default sales data")
            data =  [
                    {"product": "Laptop", "category": "Electronics", "price": 999.99, "quantity": 5, "sales_rep": "Alice"},
                    {"product": "Mouse", "category": "Electronics", "price": 29.99, "quantity": 20, "sales_rep": "Bob"},
                    {"product": "Desk", "category": "Furniture", "price": 450.00, "quantity": 3, "sales_rep": "Alice"},
                    {"product": "Monitor", "category": "Electronics", "price": 299.99, "quantity": 8, "sales_rep": "Charlie"},
                    {"product": "Chair", "category": "Furniture", "price": 250.00, "quantity": 6, "sales_rep": "Bob"},
                    {"product": "Keyboard", "category": "Electronics", "price": 79.99, "quantity": 15, "sales_rep": "Alice"},
                    {"product": "Printer", "category": "Office", "price": 199.99, "quantity": 2, "sales_rep": "Charlie"}
                ]
            
            save_sales_to_csv(data)

            report = generate_summary_report(data)

            save_report_with_timestamp(report)
    except KeyboardInterrupt:
        print("Programmer interrupted by user")
        return None
    
    except Exception as e:
        print(f"Unexpected error in main: {e}")
        return None
    
    finally:
        print("Program shutdown complete")

if __name__ == "__main__":
    main()
