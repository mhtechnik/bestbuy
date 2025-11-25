import products
import store


def list_all_products(best_buy):
    """Zeigt alle aktiven Produkte im Store an."""
    print("\nProducts in store:")
    print("------------------")

    for product in best_buy.get_all_products():
        product.show()

    print()


def show_total_quantity(best_buy):
    """Zeigt die Gesamtsumme aller Produkte."""
    print("\nTotal items in store:")
    print("---------------------")
    print(best_buy.get_total_quantity())
    print()


def make_order(best_buy):
    print("\nMake an order")
    print("-------------")

    products_list = best_buy.get_all_products()

    for index, product in enumerate(products_list):
        print(f"{index + 1}. {product.name} (price {product.price}, quantity {product.quantity})")

    print("Enter product numbers and quantities (empty input to finish):")

    order_list = []

    while True:
        user_input = input("Product number (or press Enter to finish): ").strip()

        if user_input == "":
            break

        if not user_input.isdigit():
            print("Invalid input.")
            continue

        product_index = int(user_input) - 1

        if product_index < 0 or product_index >= len(products_list):
            print("Invalid product number.")
            continue

        quantity_str = input("Quantity: ").strip()

        if not quantity_str.isdigit():
            print("Invalid quantity.")
            continue

        quantity = int(quantity_str)
        order_list.append((products_list[product_index], quantity))

    if not order_list:
        print("No items ordered.")
        return

    try:
        total_price = best_buy.order(order_list)
        print(f"\nOrder made! Total payment: ${int(total_price)}\n")
    except Exception as e:
        print(f"Order failed: {e}\n")


def start(best_buy):
    """Startet das Menüsystem."""
    while True:
        print("Store Menu")
        print("----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose a number: ").strip()

        if choice == "1":
            list_all_products(best_buy)

        elif choice == "2":
            show_total_quantity(best_buy)

        elif choice == "3":
            make_order(best_buy)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.\n")



if __name__ == "__main__":
    
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]

    best_buy = store.Store(product_list)
    start(best_buy)
