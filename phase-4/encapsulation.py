class SalesAnalyzer:
    """Analyzes sales with data controlled access"""

    def __init__(self,data):
        self._data = data;
        self.__report = None
    
    @property # The data will be treated as property not method
    def data(self):
        """Getter - controller access to get data"""
        return self._data

    def add_sale(self,sale):
        """Add a new sale with validation"""
        if not isinstance(sale,dict):
            raise ValueError("Sale must be a dictionary")
        if "product" not in sale:
            raise ValueError("Sale must have a product")
        self._data.append(sale)

    def calculate_total_revenue(self):
        total_revenue = 0

        for items in self._data:
            total_revenue = total_revenue + (items["price"] * items["quantity"])

        return total_revenue

    def generate_report(self):
        """Generate and cache the report"""
        if self.__report is None:
            print("Generating report")
            self.__report = self.calculate_total_revenue()
        else:
            print("Returning cached report")
        return self.__report
            
    def clear_cache(self):
        """Clear cached report"""
        self.__report = None

sales_data = [
                    {"product": "Laptop", "category": "Electronics", "price": 999.99, "quantity": 5, "sales_rep": "Alice"},
                    {"product": "Mouse", "category": "Electronics", "price": 29.99, "quantity": 20, "sales_rep": "Bob"},
                    {"product": "Desk", "category": "Furniture", "price": 450.00, "quantity": 3, "sales_rep": "Alice"},
                    {"product": "Monitor", "category": "Electronics", "price": 299.99, "quantity": 8, "sales_rep": "Charlie"},
                    {"product": "Chair", "category": "Furniture", "price": 250.00, "quantity": 6, "sales_rep": "Bob"},
                    {"product": "Keyboard", "category": "Electronics", "price": 79.99, "quantity": 15, "sales_rep": "Alice"},
                    {"product": "Printer", "category": "Office", "price": 199.99, "quantity": 2, "sales_rep": "Charlie"}
                ]

analyzer = SalesAnalyzer(sales_data)
analyzer.add_sale({"product": "Tablet", "category": "Electronics", "price": 399.99, "quantity": 2, "sales_rep": "David"})

print(analyzer.generate_report()) # Generate Report
print(analyzer.generate_report()) # Returns cached report
analyzer.clear_cache()
print(analyzer.generate_report()) # Generate Report
