from .product import Product

class ProductManager: 
    def __init__(self):
        self.products = []

    #CREATE------------------------------------------------------
    def add_product(self , product):
        for p in self.products:
            if p.product_id == product.product_id:
                print("Product with this ID already exists.")
                return
        self.products.append(product)
        print("Product added successfully.")
    
    #READ (All)----------------------------------------------------
    def view_products(self):
        if len(self.products) == 0:
            print("No products available.")
            return
        for product in self.products:
            product.display()
    
    #READ (Single)-------------------------------------------------
    def find_product(self , product_id):
        for product in self.products:
            if product.product_id == product_id:
                return product
        return None
    
    #UPDATE-------------------------------------------------------
    def update_product(self , product_id):
        product = self.find_product(product_id)
        if product is None:
            print("Product not found.")
            return
        
        print("Leave input empty to return old value.")

        name = input("New Name: ")
        category = input("New Category: ")
        price = input("New Price: ")
        quantity = input("New Quantity: ")

        if name != "":
            product.name = name
        if category != "":
            product.category = category
        if price != "":
            product.price = price
        if quantity != "":
            product.quantity = quantity
        
        print("Product updated successfully.")
    
    #DELETE-------------------------------------------------
    def delete_product(self , product_id):
        product = self.find_product(product_id)
        if product is None:
            print("Product not found.")
            return
        self.products.remove(product)
        print("Product deleted successfully.")