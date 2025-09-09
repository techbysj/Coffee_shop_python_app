class CoffeeShop:
    def __init__(self):
        self.menu = {
            "coffee": {"price": 3.50, "stock": 20},
            "tea": {"price": 2.50, "stock": 15},
            "sandwich": {"price": 6.00, "stock": 10},
            "muffin": {"price": 4.00, "stock": 8}
        }
        
        self.books = {
            "python_guide": {"price": 25.00, "stock": 5},
            "coffee_history": {"price": 18.00, "stock": 3},
            "cooking_basics": {"price": 22.00, "stock": 4}
        }
        
        self.cart = []
        self.employee_password = "admin123"
    
    def display_menu(self):
        print("\n=== BOOKISH BREWS MENU ===")
        print("FOOD & DRINKS:")
        for item, details in self.menu.items():
            print(f"{item.title()}: ${details['price']:.2f} (Stock: {details['stock']})")
        
        print("\nBOOKS:")
        for book, details in self.books.items():
            print(f"{book.replace('_', ' ').title()}: ${details['price']:.2f} (Stock: {details['stock']})")
    
    def add_to_cart(self, item_type, item_name, quantity=1):
        items = self.menu if item_type == "menu" else self.books
        
        if item_name in items and items[item_name]["stock"] >= quantity:
            self.cart.append({
                "name": item_name,
                "price": items[item_name]["price"],
                "quantity": quantity,
                "type": item_type
            })
            items[item_name]["stock"] -= quantity
            print(f"Added {quantity} {item_name} to cart!")
        else:
            print("Item not available or insufficient stock!")
    
    def view_cart(self):
        if not self.cart:
            print("Your cart is empty!")
            return
        
        print("\n=== YOUR ORDER ===")
        total = 0
        for item in self.cart:
            subtotal = item["price"] * item["quantity"]
            print(f"{item['name'].replace('_', ' ').title()} x{item['quantity']}: ${subtotal:.2f}")
            total += subtotal
        print(f"Total: ${total:.2f}")
    
    def apply_discount(self, discount_percent):
        if self.authenticate_employee():
            for item in self.cart:
                item["price"] *= (1 - discount_percent / 100)
            print(f"{discount_percent}% discount applied!")
    
    def authenticate_employee(self):
        password = input("Enter employee password: ")
        return password == self.employee_password
    
    def add_new_item(self):
        if not self.authenticate_employee():
            print("Access denied!")
            return
        
        item_type = input("Add to (menu/books): ").lower()
        name = input("Item name: ").lower().replace(" ", "_")
        price = float(input("Price: $"))
        stock = int(input("Stock quantity: "))
        
        if item_type == "menu":
            self.menu[name] = {"price": price, "stock": stock}
        else:
            self.books[name] = {"price": price, "stock": stock}
        
        print(f"Added {name} successfully!")
    
    def update_stock(self):
        if not self.authenticate_employee():
            print("Access denied!")
            return
        
        item_type = input("Update (menu/books): ").lower()
        items = self.menu if item_type == "menu" else self.books
        
        print("Available items:")
        for item in items:
            print(f"- {item}")
        
        name = input("Item to update: ").lower().replace(" ", "_")
        if name in items:
            new_stock = int(input("New stock quantity: "))
            items[name]["stock"] = new_stock
            print(f"Updated {name} stock to {new_stock}")
        else:
            print("Item not found!")
    
    def run(self):
        print("Welcome to Bookish Brews!")
        
        while True:
            print("\n1. View Menu")
            print("2. Add Item to Cart")
            print("3. View Cart")
            print("4. Apply Discount (Employee)")
            print("5. Add New Item (Employee)")
            print("6. Update Stock (Employee)")
            print("7. Exit")
            
            choice = input("Choose option (1-7): ")
            
            if choice == "1":
                self.display_menu()
            
            elif choice == "2":
                item_type = input("Order from (menu/books): ").lower()
                item_name = input("Item name: ").lower().replace(" ", "_")
                quantity = int(input("Quantity: ") or "1")
                self.add_to_cart(item_type, item_name, quantity)
            
            elif choice == "3":
                self.view_cart()
            
            elif choice == "4":
                discount = float(input("Discount percentage: "))
                self.apply_discount(discount)
            
            elif choice == "5":
                self.add_new_item()
            
            elif choice == "6":
                self.update_stock()
            
            elif choice == "7":
                print("Thank you for visiting Bookish Brews!")
                break
            
            else:
                print("Invalid choice! Please try again.")