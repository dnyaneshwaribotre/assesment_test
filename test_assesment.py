# 1.What will be the output of the following code?

# ```
# classProduct:
# def__init__(self,name,price):
# self.name=name
# self.price=price

# p1=Product("Laptop",50000)
# print(p1.name)
# ```

# a) Error

# b) Laptop

# c) Product

# d) 50000

#ans. a) Error


#2. Which keyword is used to define a class in Python?

# a) object

# b) class

# c) def

# d) self

# ans. b) class

#3. What is `self` in Python classes?

# a) A variable

# b) A function

# c) Reference to current object

# d) Constructor

# ans. c) refference to current object.

# ---

# ### Q4

# Which function is automatically called when an object of a class is created?

# a) start()

# b) create()

# c) init()

# d) `__init__()`

# ans. d) __init__()



# Which feature is used for pattern matching in Python 3.10+?

# a) switch

# b) if else

# c) match case

# d) select case

# ans. c) match case.




### Q6 SECTION B

# Write a **function** that calculates the **final price of a product including GST**.

# GST Rules:

# Electronics → 18%

# Clothing → 5%

# Books → 0%

# Function format:

# ```
# defcalculate_price(price,category):
# ```

# Example:

# ```
# Input: price = 1000, category = "electronics"
# Output: 1180
# ```
def calculate_price(price, category):
    if category.lower() == "electronics":
        gst = 0.18
    elif category.lower() == "clothing":
        gst = 0.05
    elif category.lower() == "books":
        gst = 0
    else:
        gst = 0

    final_price = price + (price * gst)
    return final_price


# Taking input
price = float(input("Enter product price: "))
category = input("Enter product category (electronics/clothing/books): ")

# Calculating final price
result = calculate_price(price, category)

# Display result
print("Final price including GST:", result)


#7. Write a Python program using **match-case** to display menu options.

# ```
# 1 → View Products
# 2 → Add to Cart
# 3 → Checkout
# 4 → Exit
# ```

# Print a message based on the user’s choice.

# Example:

# ```
# Enter choice: 1
# Viewing products...

# Menu using match-case

print("1 → View Products")
print("2 → Add to Cart")
print("3 → Checkout")
print("4 → Exit")

choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Viewing products...")
    case 2:
        print("Product added to cart.")
    case 3:
        print("Proceeding to checkout...")
    case 4:
        print("Exiting program.")
    case _:
        print("Invalid choice")


# 8.  Write a function that **counts total items in a shopping cart**.

# Example:

# ```
# cart= ["Laptop","Mouse","Keyboard"]
# ```

# Output:

# ```
# Total items in cart: 3
# ```      
def count_items(cart):
    total_items = len(cart)
    print("Total items in cart:", total_items)

# Example shopping cart
cart = ["Laptop", "Mouse", "Keyboard"]

# Function call
count_items(cart)


# Mini E-commerce System

#  must build a **menu-driven e-commerce system** using:

# - Functions
# - Classes & Objects
# - Lists
# - `match-case`
# - Logical programming

# ---

# # Part 1 — Product Class

# Create a class called **Product** with the following attributes:

# ```
# product_id
# name
# price
# category
# ```

# Create a method:

# ```
# display_product()
# ```

# Example output:

# ```
# Product ID: 101
# Name: Laptop
# Price: 50000
# Category: Electronics
# ```

# ---

# # Part 2 — Cart Class

# Create a class called **Cart**.

# Requirements:

# - Store products in a **list**
# - Create a method:

# ```
# add_product(product)
# ```

# When a product is added:

# ```
# Laptop added to cart
# ```

# Create another method:

# ```
# view_cart()
# ```

# Example output:

# ```
# Items in Cart:
# Laptop
# Mouse
# Keyboard
# ```

# ---

# # Part 3 — Price Calculation Function

# Create a function:

# ```python
# def calculate_final_price(price, category):
# ```

# Apply GST rules:

# ```
# Electronics → 18%
# Clothing → 5%
# Books → 0%
# ```

# Example:

# ```
# Input:
# price = 1000
# category = electronics

# Output:
# Final Price: 1180
# ```

# ---

# # Part 4 — Total Cart Value

# Create a function:

# ```
# calculate_cart_total(cart)
# ```

# This function should calculate the **total price of all products in the cart**.

# Example:

# ```
# Total Cart Value: 54000
# ```

# ---

# # Part 5 — Menu Driven System using match-case

# Create a menu system like this:

# ```
# 1 View Products
# 2 Add Product to Cart
# 3 View Cart
# 4 Calculate Cart Total
# 5 Exit
# ```

# Use **Python `match-case`** to control the menu.

# Example:

# ```
# Enter Choice: 1

# Available Products
# 1 Laptop
# 2 Mobile
# 3 Book
# ```

# Example:

# ```
# Enter Choice: 2
# Product added to cart
# ```

# ---

# # Part 6 — Predefined Products

# Create some sample products:

# ```
# 101 Laptop 50000 Electronics
# 102 Mobile 20000 Electronics
# 103 Shirt 1500 Clothing
# 104 Book 500 Books
# ```

# These products should appear when the user selects **View Products**.

# ---

# # Expected Program Flow

# Example:

# ```
# 1 View Products
# 2 Add Product to Cart
# 3 View Cart
# 4 Calculate Cart Total
# 5 Exit

# Enter choice: 1

# Available Products
# 101 Laptop 50000
# 102 Mobile 20000
# 103 Shirt 1500
# 104 Book 500
# ```

# ```
# Enter choice: 2
# Enter Product ID: 101

# Laptop added to cart
# ```

# ```
# Enter choice: 3

# Items in Cart
# Laptop
# ```

# ```
# Enter choice: 4

# Total Cart Value: 50000
# ```

# ---

# ---

# # Bonus Challenge

# Add a **Discount System**.

# Rules:

# ```
# Cart value > 50000 → 10% discount
# Cart value > 20000 → 5% discount
# ```

# Output example:

# ```
# Cart Total: 60000
# Discount Applied: 10%
# Final Amount: 54000
# ```



# # -------------------- Product Class --------------------
class Product:
    def __init__(self, product_id, name, price, category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category = category

    def display_product(self):
        print(self.product_id, self.name, self.price, self.category)


# -------------------- Cart Class --------------------
class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)
        print(product.name, "added to cart")

    def view_cart(self):
        if len(self.items) == 0:
            print("Cart is empty")
        else:
            print("\nItems in Cart:")
            for product in self.items:
                print(product.name)


# -------------------- GST Function --------------------
def calculate_final_price(price, category):

    category = category.lower()

    if category == "electronics":
        gst = 0.18
    elif category == "clothing":
        gst = 0.05
    elif category == "books":
        gst = 0
    else:
        gst = 0

    return price + (price * gst)


# -------------------- Cart Total --------------------
def calculate_cart_total(cart):

    total = 0

    for product in cart.items:
        total += calculate_final_price(product.price, product.category)

    print("\nCart Total:", total)

    if total > 50000:
        discount = 0.10
    elif total > 20000:
        discount = 0.05
    else:
        discount = 0

    final_amount = total - (total * discount)

    if discount > 0:
        print("Discount Applied:", int(discount*100), "%")

    print("Final Amount:", final_amount)


# -------------------- Products --------------------
products = [
    Product(101, "Laptop", 50000, "Electronics"),
    Product(102, "Mobile", 20000, "Electronics"),
    Product(103, "Shirt", 1500, "Clothing"),
    Product(104, "Book", 500, "Books")
]

cart = Cart()


# -------------------- Menu --------------------
while True:

    print("\n1 View Products")
    print("2 Add Product to Cart")
    print("3 View Cart")
    print("4 Calculate Cart Total")
    print("5 Exit")

    try:
        choice = int(input("\nEnter choice: "))
    except:
        print("Please enter a number!")
        continue

    match choice:

        case 1:
            print("\nAvailable Products")
            for p in products:
                print(p.product_id, p.name, p.price)

        case 2:
            pid = int(input("Enter Product ID: "))

            found = False

            for p in products:
                if p.product_id == pid:
                    cart.add_product(p)
                    found = True
                    break

            if not found:
                print("Product not found")

        case 3:
            cart.view_cart()

        case 4:
            calculate_cart_total(cart)

        case 5:
            print("Thank you for shopping!")
            break

        case _:
            print("Invalid choice")
