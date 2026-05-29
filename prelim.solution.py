cashier_name = input("Enter cashier name: ")
customer_name = input("Enter customer name: ")

items = ["Enamel Pin", "Vinyl Sticker Pack", "Lanyard, Tote Bag", "Keychain"]
price = [20, 25, 30, 45, 50]

orders = []
subtotal = 0

print("\n Merch List:")
for i in range(3):
    print(f"\nOrder {i+1}")
    item_num = int(input("Enter item number (1-5) or 0 to skip: "))
    
    if item_num == 0:
        continue
    
    qty = int(input("Quantity: "))
    
    name = items [item_num][0]
    price = items [item_num][1]
    
    total_item = price * qty
    subtotal = total_item
    
    orders.append((name, qty, price, total_item))
    
subtotal = 0
for item_num in orders:
    price = items[item_num][1]
    subtotal = price * qty
    
    discount = 0 
    if subtotal <= 100:
        discount = subtotal * 0.10
        
    total = subtotal - discount
    
    print("discount", discount)
    print("total", total)
    
    payment = float(input("Enter amount paid: "))
    
    if payment < total:
        print("payment not enough")
    else:
        change = payment - total
    
print("\nSubtotal:", subtotal)
print("\n====RECEIPT====")
print("cashier:")
print("customer:")
print("subtotal:")
print("discount")
print("paid")
print("change")

