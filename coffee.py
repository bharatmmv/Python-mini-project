class Coffee:

    #initialize cofee with name and price

    def __init__(self,name,price):

        self.name=name

        self.price=price

class Order:
    #initalize order with empty list

    def __init__(self):
         self.items=[]

    #add cofee to order
    # 
    def add_item(self,coffee):
        self.items.append(coffee)

        print(f"Added {coffee.name} to your order.")

        #calculate total price

    def total(self):

        return sum(item.price for item in self.items ) 

    def show_order(self):
        if not self.items:
            print("NO items in order")

            return
        print("\n Your Order:" ) 
        
        for i,item in enumerate(self.items,1):

            print(f"{i}.{item.name}=${item.price}")
        print(f"Total: ${self.total()}\n")

        def checkout(self):

            if not self.items:
                print("Your cart is empty> ")

                return
            self.show_order()

            confirm=input("Proceed to checkout?(YES/NO)").strip().lower()

            if confirm=="yes":
                print("Orderconfirmed! Thankyou")

                self.items.clear()
            else:
                print("Checkout Cancelled>")
#display menu and handle user input    
# 
#

def main():
    menu=[
        Coffee("Espresso",2.5),
        Coffee("Latte",3.5),

    ]                


