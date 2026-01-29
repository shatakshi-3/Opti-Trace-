from database import setup_database
from auth import register_user, login_user
from scanner import scan_barcode
from inventory import update_stock
from analytics import restock_alerts

setup_database()

print("==== OptiTrace System ====")

while True:
    print("\n1. Register\n2. Login\n3. Exit")
    choice = input("Select: ")

    if choice == "1":
        u = input("Username: ")
        p = input("Password: ")
        register_user(u, p)
        print("✅ Registered!")

    elif choice == "2":
        u = input("Username: ")
        p = input("Password: ")
        user_id = login_user(u, p)

        if user_id:
            print("✅ Login Successful!")

            while True:
                print("\n1. Scan Item OUT\n2. Scan Item IN\n3. Restock Report\n4. Logout")
                c = input("Choice: ")

                if c in ["1", "2"]:
                    sku = scan_barcode()
                    qty = int(input("Quantity: "))
                    action = "OUT" if c == "1" else "IN"
                    update_stock(sku, user_id, action, qty)

                elif c == "3":
                    restock_alerts()

                else:
                    break
        else:
            print("❌ Login Failed")

    else:
        break
