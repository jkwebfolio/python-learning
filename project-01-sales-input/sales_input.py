print("Basic Input and output")
name = input("Enter customer name: ")

product = input("Enter product name: ")

quantity = int(input("Enter quantity sold: "))

price = float(input("Enter unit price: "))

# Calculate total sales

total_sales = quantity * price

# Display the output

print("\n--- Sales Summary ---")

print("Salesperson:", name)
print("Product:", product)
print("Quantity:", quantity)
print("Unit Price: $", price)
print("Total Sales: $", total_sales)
