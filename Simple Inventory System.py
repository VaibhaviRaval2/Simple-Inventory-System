class Product:
    """Represents an individual product in the store."""
    
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """Prints the product's details."""
        print(f"Product: {self.name:<15} | Price: ${self.price:<7.2f} | Quantity: {self.quantity}")

    def update_quantity(self, amount: int):
        """
        Updates the product stock level. 
        Pass a positive integer to restock, or a negative integer to sell.
        """
        if self.quantity + amount < 0:
            print(f"Error: Cannot decrease stock below 0 for {self.name}. Current stock: {self.quantity}")
        else:
            self.quantity += amount
            print(f"Updated {self.name} quantity by {amount}. New quantity: {self.quantity}")

    def get_value(self) -> float:
        """Calculates the financial value of this specific stock."""
        return self.price * self.quantity


class Inventory:
    """Manages the collection of store products."""
    
    def __init__(self):
        # Using a dictionary to easily look up products by name
        self.products = {}

    def add_product(self, product: Product):
        """Adds a new product object to the inventory."""
        self.products[product.name.lower()] = product
        print(f"Added {product.name} to the system.")

    def show_all_products(self):
        """Displays information for every product in stock."""
        print("\n   Current Inventory Status   ")
        if not self.products:
            print("The inventory is currently empty.")
            return
        for product in self.products.values():
            product.display_info()
        print("--------------------------------")

    def update_product_stock(self, name: str, amount: int):
        """Finds a product by name and changes its stock quantity."""
        product_key = name.lower()
        if product_key in self.products:
            self.products[product_key].update_quantity(amount)
        else:
            print(f"Error: Product '{name}' not found in inventory.")

    def calculate_total_value(self) -> float:
        """Calculates the total value of all products combined."""
        total = sum(product.get_value() for product in self.products.values())
        return total


# ==========================================
# Execution & Demonstration
# ==========================================
if __name__ == "__main__":
    # 1. Initialize the system
    store_inventory = Inventory()

    # 2. Seed initial products
    product1 = Product("Chicken parmesan",    82.99, 10)
    product2 = Product("spinach Feta Bistro", 69.99, 20)
    product3 = Product("Croissant",           79.90, 80)

    store_inventory.add_product(product1)
    store_inventory.add_product(product2)
    store_inventory.add_product(product3)

    # 3. Display current inventory data
    store_inventory.show_all_products()

    # 4. Calculate initial value
    initial_value = store_inventory.calculate_total_value()
    print(f"Total Inventory Value: ${initial_value:,.2f}\n")

    # 5. Perform inventory operations (Update quantities)
    print("    Simulating Transactions    ")
    store_inventory.update_product_stock("Chicken parmesan", -2)    # Shipped/sold 2 Cicken parm
    store_inventory.update_product_stock("Spinach Feta Bistro", 20) # Restocked 20 mice
    store_inventory.update_product_stock("Chocolate Croissant", 5)  # Attempting to update a non-existent item

    # 6. View updated inventory levels and new valuation
    store_inventory.show_all_products()
    updated_value = store_inventory.calculate_total_value()
    print(f"New Total Inventory Value: ${updated_value:,.2f}")