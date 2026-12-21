# Project 1: Ecommerce Order Revenue Analysis sales_input v2

# Capture order details
order_id = input("Enter Order ID: ")
product_name = input("Enter Product Name: ")
quantity = int(input("Enter Quantity: "))
unit_price = float(input("Enter Unit Price: "))
dis_per = float(input("Enter Discount Percentage: "))

# Validate Discount percentage
if dis_per < 0 or  dis_per >100:
  print("Invalid discount percentage. Please enter 0 to 100")

else:
# Calculate revenue
  total_sales = quantity * unit_price
  discount = total_sales * dis_per / 100
  total_revenue = total_sales - discount

# Display order summary
print("\n--- Order Summary ---")
print("Order ID:", order_id)
print("Product:", product_name)
print("Quantity:", quantity)
print("Unit Price: $", unit_price)
print("Total Sales: $", total_sales)
print("Discount: $",discount)
print("Total Revenue: $",total_revenue)
