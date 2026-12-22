"""

Project 3 : PRODUCT INFORMATION SYSTEM

Take input for:

- Product Name
- Product Code
- Product Price
- Quantity

Requirements:
1. Use type conversion where necessary.
2. Print all information.
3. Print type of all values.
4. Create at least two constants.
5. Begin with a documentation string.

"""

"""
    Project : 
            BUILD A SMALL PRODUCT INFORMATION SYSTEM PROJECT
"""
print("===============================================")
print("          PRODUCT INFORMATION SYSTEM")
print("===============================================")

product_name = input("Enter product name : ")
product_code = input("Enter product code : ")
product_price = float(input("Enter product price : "))
quantity = int(input("Enter product quantity : "))
PRODUCT_INVOIVE_ID = 10345
GST_ON_PRODUCT = 18

print()

print("Product Name       = ", product_name)
print("Product Code       = ", product_code)
print("Product Price      = ", product_price)
print("Quantity           = ", quantity)
print("Product Invoice Id = ", PRODUCT_INVOIVE_ID)
print("GST On Product     = ", GST_ON_PRODUCT, "%")

print()

print("Product Name       = ", type(product_name))
print("Product Code       = ", type(product_code))
print("Product Price      = ", type(product_price))
print("Quantity           = ", type(quantity))
print("Product Invoice Id = ", type(PRODUCT_INVOIVE_ID))
print("GST On Product     = ", type(GST_ON_PRODUCT))

print("===============================================")
