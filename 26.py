# Constructor destructor program
class Product:

    def __init__(self, p_name, p_id, price):
        self.name = p_name
        self.id = p_id
        self.price = price

    def display(self):
        print("Product Name: ", self.name)
        print("Product ID: ", self.id)
        print("Price: ", self.price)

    def __del__(self):
        print("Product object destroyed")


p1 = Product("Laptop", 101, 65000)
p2 = Product("Mouse", 105, 600)

p1.display()
p2.display()

del p1
del p2
