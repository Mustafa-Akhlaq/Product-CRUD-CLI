from Product_Info.product import Product
from Product_Info.crud_products import ProductManager

def main():
    manager = ProductManager()

    while True:
        print("\n--- Welcome To Smart Inventory & Order Management System ---")
        print("1. Add Product")
        print("2. Find a Product")
        print("3. View All Products")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Exit")

        choice = input("Enter your Choice: ")

        if choice == "1":
            pid = input("Product ID: ")
            name = input("Product Name: ")
            category = input("Product Category: ")
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))

            product = Product(pid,name,category,price,quantity)
            manager.add_product(product)

        elif choice == "2":
            pid = input("Enter Product ID: ")
            product = manager.find_product(pid)
            if product:
                product.display()
            else:
                print("Product not found.")
        
        elif choice == "3":
            manager.view_products()

        elif choice == "4":
            pid = input("Enter Product ID to Update: ")
            manager.update_product(pid)
        
        elif choice == "5":
            pid = input("Enter Product ID to Delete: ")
            manager.delete_product(pid)

        elif choice == "6":
            print("Exiting System.")
            break

        else:
            print("Invalid Choice. Try Again")

if __name__ == "__main__":
    main()