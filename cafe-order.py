class coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class order:
    def __init__(self):
        self.items = []

    def add_item(self, coffee):
        self.items.append(coffee)
        print(f"Added {coffee.name} to your order.")
    def total(self):
        return sum(item.price for item in self.items)

    def show_order(self):
        if not self.items:
            print("no items in order")
            return
        print("\nYour order:")
        for i,item in enumerate(self.items,1):
            print(f"{i}.{item.name}-${item.price}")
        
        print(f"\ntotal:${self.total()}")
    def checkout(self):
        if not self.items:
            print("your cart is empty")
            return 
        self.show_order()
    
        confirm=input("proceed to checkout(yes or no)?").strip().lower()
        if confirm=="yes":
            print("order confirmed thank you for the order")
            self.items.clear()
        else:
            print("check out cancelled")

def main():
    menu=[
        coffee("Espresso",3.0),
        coffee("Latte",4.0),
        coffee("Cappuccino",4.5),
        coffee("Mocha",5.0)
    ]   
    order1=order()
    while True:
        print("\n---COFFEE MENU---")
        for i ,item in enumerate(menu,1):
            print(f"{i}.{item.name}-${item.price}")
        print("5.view order")
        print("6.check out")
        print("7.exit")
        choice =input("choose an option")
        if choice in["1","2","3","4"]:
            order1.add_item(menu[int(choice)-1])
        elif choice=='5':
            order1.show_order()
        elif choice=='6':
            order1.checkout()
        elif choice=='7':
            print("thank you for your visit")
            break
        else:
            print("invalid option please try again")
if __name__=="__main__":
    main()