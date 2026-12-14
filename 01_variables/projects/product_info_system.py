"""

PROJECT 3: PRODUCT INFORMATION SYSTEM

Objective:
Create a basic product management prototype.

Requirements:
1. Begin with a documentation string.
2. Create variables for:
   - product_name
   - product_code
   - product_price
   - stock_quantity
   - category
   - company_name
3. Create at least two constants.
4. Print all values.
5. Print the type of every variable.
6. Demonstrate dynamic typing by reassigning one variable to a different type and printing its new type.
7. Include useful comments.
8. Follow PEP 8 standards.

"""

"""
   Project :
         Build A Simple PRODUCT INFORMATION SYSTEM
"""
print("===========================================")
print("        PRODUCT INFORMATION SYSTEM")
print("===========================================")

product_name = "Mobile"
product_code = "VIVO@&*"
product_price = 39999.99
stock_quantity = 20
category = "Electronics"
company_name = "VIVO"
# Processor Remains Same
PROCESSOR = "Turbo Octa"
VERSION = 16

print("Product Name   :", product_name)
print("Product Code   :", product_code)
print("Product Price  :", product_price)
print("Stock Quantity :", stock_quantity)
print("Category       :", category)
print("Company Name   :", company_name)
print("Processor      :", PROCESSOR)
print("Version        :", VERSION)

print()

print("Product Name   :", type(product_name))
print("Product Code   :", type(product_code))
print("Product Price  :", type(product_price))
print("Stock Quantity :", type(stock_quantity))
print("Category       :", type(category))
print("Company Name   :", type(company_name))
print("Processor      :", type(PROCESSOR))
print("Version        :", type(VERSION))

print()

# Showing Dynamic Typing Example By Assigning int to str
stock_quantity = "Not Available"
print("Stock Quantity :", stock_quantity)
print(type(stock_quantity))
print("===========================================")
