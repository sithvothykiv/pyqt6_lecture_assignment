from datetime import datetime
import os

USERS_FILE = "users.txt"
RECEIPTS_FILE = "receipts.txt"

CATALOG = {
    "coffee": 2.50,
    "sandwich": 1.25,
    "tea": 2.00
}


def load_users(filename):
    users_dict = {}
    if not os.path.exists(filename):
        default_users = {"cashier": "1234"}
        save_users(filename, default_users)
        return default_users

    with open(filename, "r") as file:
        for line in file:
            clean = line.strip()
            if ":" in clean:
                username, password = clean.split(":", 1)
                users_dict[username] = password
    return users_dict


def save_users(filename, users_dict):
    with open(filename, "w") as file:
        for username, password in users_dict.items():
            file.write(f"{username}:{password}\n")


def create_user(users_dict, username, password):
    clean_name = username.strip().lower()
    if not clean_name or not password:
        print("Username and password cannot be empty.")
        return
    if clean_name in users_dict:
        print(f"User '{clean_name}' already exists.")
        return

    users_dict[clean_name] = password
    save_users(USERS_FILE, users_dict)
    print(f"User '{clean_name}' saved to {USERS_FILE}.")


def authenticate_user(users_dict, username, password):
    clean_name = username.strip().lower()
    return clean_name in users_dict and users_dict[clean_name] == password


def calculate_pos_totals(cart, catalog):
    subtotal = 0.0
    for item, qty in cart.items():
        subtotal = subtotal + (catalog[item] * qty)

    discount = 0.0
    if subtotal > 10.00:
        discount = subtotal * 0.10

    total_due = subtotal - discount
    return subtotal, discount, total_due


def record_pos_receipt(filename, cashier_name, cart, catalog, subtotal, discount, total_due):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    items_text = ", ".join(
        f"{item} x{qty} (${catalog[item] * qty:.2f})"
        for item, qty in cart.items()
    )
    if not items_text:
        items_text = "empty order"

    with open(filename, "a") as file:
        file.write(
            f"[{timestamp}] Cashier: {cashier_name} | {items_text} | "
            f"Subtotal: ${subtotal:.2f} | Discount: -${discount:.2f} | Total: ${total_due:.2f}\n"
        )


def run_pos_register(catalog, cashier_name):
    cart = {}
    print("\n--- POS REGISTER ---")
    print("Items: coffee ($2.50), sandwich ($1.25), tea ($2.00)")

    while True:
        item = input("Enter item (or 'pay'): ").strip().lower()
        if item == "pay":
            break
        if item not in catalog:
            print("Unknown item. Try coffee, sandwich, or tea.")
            continue

        qty = int(input("Quantity: "))
        if qty <= 0:
            print("Quantity must be greater than 0.")
            continue

        cart[item] = cart.get(item, 0) + qty
        line_cost = catalog[item] * qty
        print(f"Added {qty} x {item} (${line_cost:.2f})")

    subtotal, discount, total_due = calculate_pos_totals(cart, catalog)

    print("\n==============================")
    print("        POS RECEIPT")
    print(f"Cashier : {cashier_name}")
    print("Item       Qty   Line Total")
    for item, qty in cart.items():
        line_total = catalog[item] * qty
        print(f"{item:<10} {qty:<5} ${line_total:.2f}")
    print("------------------------------")
    print(f"Subtotal:          ${subtotal:.2f}")
    print(f"Discount (10%):   -${discount:.2f}")
    print(f"TOTAL DUE:         ${total_due:.2f}")
    print("==============================")

    record_pos_receipt(RECEIPTS_FILE, cashier_name, cart, catalog, subtotal, discount, total_due)
    print(f"Receipt saved to {RECEIPTS_FILE}.")


users = load_users(USERS_FILE)

while True:
    print("\n=== POS SYSTEM ===")
    print("1. Create User")
    print("2. Login & Shop")
    print("3. Quit")

    choice = input("Choice: ").strip()

    if choice == "1":
        u = input("Username: ")
        p = input("Password: ")
        create_user(users, u, p)

    elif choice == "2":
        u = input("Username: ")
        p = input("Password: ")
        clean_u = u.strip().lower()
        if authenticate_user(users, clean_u, p):
            print(f"Logged in as '{clean_u}'.")
            run_pos_register(CATALOG, clean_u)
        else:
            print("Invalid username or password.")

    elif choice == "3":
        print("POS closed. Goodbye!")
        break

    else:
        print("Invalid choice. Enter 1, 2, or 3.")