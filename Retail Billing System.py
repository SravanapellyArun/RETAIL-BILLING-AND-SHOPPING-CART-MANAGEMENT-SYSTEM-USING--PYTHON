# Built-in menu stored as a dictionary (ID -> Name & Price)
menu = {
    1: {"name": "Wireless Mouse", "price": 650.00},
    2: {"name": "Mechanical Keyboard", "price": 1450.00},
    3: {"name": "USB-C Cable", "price": 200.00},
    4: {"name": "Laptop Stand", "price": 850.00},
    5: {"name": "Webcam HD", "price": 1200.00}
}

cart = []

# Display the built-in menu
print(f"{'AVAILABLE PRODUCT MENU':^42}")
print("=" * 42)
print(f"{'ID':<5} {'Product Name':<22} {'Price (₹)':>12}")
print("-" * 42)
for item_id, details in menu.items():
    print(f"{item_id:<5} {details['name']:<22} {details['price']:>12.2f}")

# Loop to process multiple product selections
while True:
    choice = int(input("\nEnter Product ID to add (or 0 to finish): "))
    
    if choice == 0:
        break
    elif choice in menu:
        qty = int(input(f"Enter quantity for {menu[choice]['name']}: "))
        if qty <= 0:
            print("Quantity must be at least 1.")
            continue
            
        price = menu[choice]["price"]
        item_total = price * qty
        
        cart.append({
            "name": menu[choice]["name"],
            "price": price,
            "quantity": qty,
            "total": item_total
        })
        print(f"Added {qty} x {menu[choice]['name']} to cart.")
    else:
        print("Invalid Product ID. Please try again.")

# Calculate subtotal
subtotal = sum(item["total"] for item in cart)

# Apply discount rules
# Rule: 10% discount if subtotal >= ₹1000, 5% if >= ₹500
if subtotal >= 1000:
    discount_rate = 0.10
elif subtotal >= 500:
    discount_rate = 0.05
else:
    discount_rate = 0.0

discount_amount = subtotal * discount_rate
amount_after_discount = subtotal - discount_amount

# Calculate tax (18% GST)
tax_rate = 0.18
tax_amount = amount_after_discount * tax_rate
final_bill = amount_after_discount + tax_amount

# Print clear final bill
print("\n" + "=" * 52)
print(f"{'FINAL RETAIL BILL':^52}")
print("=" * 52)
print(f"{'Item':<22} {'Price':>8} {'Qty':>6} {'Total':>12}")
print("-" * 52)

for item in cart:
    print(f"{item['name']:<22} {item['price']:>8.2f} {item['quantity']:>6} {item['total']:>12.2f}")

print("-" * 52)
print(f"{'Subtotal:':<36} ₹{subtotal:>13.2f}")
print(f"{f'Discount ({int(discount_rate * 100)}%):':<36} -₹{discount_amount:>12.2f}")
print(f"{'Taxable Amount:':<36} ₹{amount_after_discount:>13.2f}")
print(f"{f'GST ({int(tax_rate * 100)}%):':<36} +₹{tax_amount:>12.2f}")
print("=" * 52)
print(f"{'GRAND TOTAL:':<36} ₹{final_bill:>13.2f}")
print("=" * 52)
