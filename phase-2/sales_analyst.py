sales_data = [
    {"product": "Laptop", "category": "Electronics", "price": 999.99, "quantity": 5, "sales_rep": "Alice"},
    {"product": "Mouse", "category": "Electronics", "price": 29.99, "quantity": 20, "sales_rep": "Bob"},
    {"product": "Desk", "category": "Furniture", "price": 450.00, "quantity": 3, "sales_rep": "Alice"},
    {"product": "Monitor", "category": "Electronics", "price": 299.99, "quantity": 8, "sales_rep": "Charlie"},
    {"product": "Chair", "category": "Furniture", "price": 250.00, "quantity": 6, "sales_rep": "Bob"},
    {"product": "Keyboard", "category": "Electronics", "price": 79.99, "quantity": 15, "sales_rep": "Alice"},
    {"product": "Printer", "category": "Office", "price": 199.99, "quantity": 2, "sales_rep": "Charlie"}
]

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

generate_summary_report(sales_data)