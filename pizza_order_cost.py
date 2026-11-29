#--------------PSEUDOCODE--------------
# Purpose : Calculate the total cost of a pizza order (size+ toppings + delivery)
#
# plan
# 1. ask for the user input : size
# 2. base cost ( small= $8 or large =$12) if
# 3. toppings $1
# 4. delivery fee (if)
# 5. total = base_cost + toppings + delivery_fee
# 6. print the receipt/output
#
#----------CODE------------
#
SMALL_PRICES = 8
LARGE_PRICES = 12
TOPPING_PRICES = 1
BASE_DELIVERY_FEE =2
BASE_DELIVERY_MILES =5
EXTRA_MILE_FEE= 1

#

def calculate_pizza_order():
    print("--- Welcome to the Pizza Delivery Cost Calculator ---")

    # 1. Get pizza size and determine base price
    while True:
        size = input("Enter pizza size (Small/Large): ").strip().lower()
        if size in ["small", "s"]:
            base_price = 8.00
            size_label = "Small"
            break
        elif size in ["large", "l"]:
            base_price = 12.00
            size_label = "Large"
            break
        else:
            print("Invalid input. Please enter 'Small' or 'Large'.")

    # 2. Get number of additional toppings
    while True:
        try:
            toppings = int(input("Enter the number of additional toppings ($1 each): "))
            if toppings >= 0:
                break
            else:
                print("Please enter 0 or a positive number.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    toppings_cost = toppings * 1.00

    # 3. Get delivery distance and calculate delivery fee
    while True:
        try:
            miles = float(input("Enter the delivery distance in miles: "))
            if miles >= 0:
                break
            else:
                print("Distance cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a valid number for miles.")

    if miles <= 5:
        delivery_fee = 2.00
    else:
        extra_miles = miles - 5
        delivery_fee = 2.00 + (extra_miles * 1.00)

    # 4. Calculate total cost
    total_cost = base_price + toppings_cost + delivery_fee

    # 5. Display the itemized receipt
    print("\n--- Order Summary ---")
    print(f"Pizza Size ({size_label}):   ${base_price:.2f}")
    print(f"Toppings ({toppings}):        ${toppings_cost:.2f}")
    print(f"Delivery ({miles} mi):   ${delivery_fee:.2f}")
    print("-" * 25)
    print(f"Total Cost:          ${total_cost:.2f}")


if __name__ == "__main__":
    calculate_pizza_order()
