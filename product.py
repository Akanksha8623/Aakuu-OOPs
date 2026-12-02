'''
#display  product and price and ask customer to buy product and price and display total prices
print("--- Welcome to product store ---")
product_dict = {
    "1": {"name": "Face Cream", "price": 250},
    "2": {"name": "Face Wash", "price": 200},
    "3": {"name": "Sun Screen", "price": 300},
    "4": {"name": "Moisturizer", "price": 400},
    "5": {"name": "Lip Balm", "price": 150}
}

for product, details in product_dict.items():
    print(f"{product} - {details['name']}: Rs. {details['price']}")

num = int(input("Enter the number of products you want to buy :"))
total_price = 0

for i in range(num):
    product_choice = input("Enter the product number you want to buy : ")
    if product_choice in product_dict:
        total_price += product_dict[product_choice]["price"]
    else:
        print("Product is not available in store.")

print(f"Total price of selected products: Rs. {total_price}")
'''

#using function 

def display_products():
    print("--- Welcome to Product Store ---")

    product_dict = {
        "1": {"name": "Face Cream", "price": 250},
        "2": {"name": "Face Wash", "price": 200},
        "3": {"name": "Sun Screen", "price": 300},
        "4": {"name": "Moisturizer", "price": 400},
        "5": {"name": "Lip Balm", "price": 150}
    }

    for product, details in product_dict.items():
        print(f"{product} - {details['name']}: Rs. {details['price']}")

    return product_dict


def calculate_total_price(num, product_dict):
    total_price = 0

    for i in range(num):
        product_choice = input("Enter the product number you want to buy: ")

        if product_choice in product_dict:
            total_price += product_dict[product_choice]["price"]
            print("Product added successfully!")
        else:
            print("Product is not available in store.")

    return total_price


# Main program
product_dict = display_products()

num = int(input("Enter the number of products you want to buy: "))

total_price = calculate_total_price(num, product_dict)

print("Total price of selected products: Rs.", total_price)
