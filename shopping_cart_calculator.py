products = ["Bread", "Milk", "Coffee", "Apples", "Cheese"]
prices = [2.50, 1.80, 5.90, 3.20, 4.50]
def calculate_total(prices):
    return sum(prices)
def is_expensive(price):
    if price > 4:
        return True
    else:
        return False
def apply_discount(price):
    return price * 0.90

for product in range(len(products)):
    print(products[product], "-", prices[product], "$")
print()
# Expensive products
for product in range(len(products)):
    if is_expensive(prices[product]):
        print(products[product], "-", prices[product], "$")

add_tax = lambda price: price * 1.19
print(f"{add_tax(prices[2]):.2f}$")


sorted_products = sorted(zip(products, prices), key=lambda item:item[1] )
for product, price in sorted_products:
    print(f"{product}: {price:.2f}$")

print(f"Total: {calculate_total(prices):.2f}$")
print(f"After 10% discount: {apply_discount(calculate_total(prices)):.2f}$")