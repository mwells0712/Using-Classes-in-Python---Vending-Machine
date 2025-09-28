# Author   : Megan Wells
# Email    : meganwells@umass.edu
# Spire ID : 34280503

class VendingMachine:
    def __init__(self):
        self.itemsinmachine = {}
        self.balance = 0.0
        self.total = []
        self.amountofsales = 0.0

    def add_item(self, item_name, price, quantity):
        if item_name in self.itemsinmachine:
            self.itemsinmachine[item_name]['price'] = price
            self.itemsinmachine[item_name]['quantity'] += quantity
        else:
            self.itemsinmachine[item_name] = {'price': price, 'quantity': quantity}
        print(f'{quantity} {item_name}(s) added to inventory')

    def get_item_price(self, item_name):
        if item_name in self.itemsinmachine:
            return self.itemsinmachine[item_name]['price']
        else:
            print('Invalid item')
            return None
        
    def get_item_quantity(self, item_name):
        if item_name in self.itemsinmachine:
            return self.itemsinmachine[item_name]['quantity']
        else:
            print('Invalid item')
            return None
        
    def list_items(self):
        if not self.itemsinmachine:
            print('No items in the vending machine')
        else:
            print('Available items:')
            for food in sorted(self.itemsinmachine.keys()):
                print(f"{food} (${self.itemsinmachine[food]['price']}): {self.itemsinmachine[food]['quantity']} available")

    def insert_money(self, dollar_amount):
        if dollar_amount in [1.0, 2.0, 5.0]:
            self.balance += round(dollar_amount, 2)
            print(f'Balance: {self.balance}')
        else:
            print('Invalid amount')

    def purchase(self, item_name):
        if item_name not in self.itemsinmachine:
            print('Invalid item')
            return
        elif self.itemsinmachine[item_name]['quantity'] == 0:
            print(f'Sorry {item_name} is out of stock')
            return
        elif self.balance < self.itemsinmachine[item_name]['price']:
            print(f'Insufficient balance. Price of {item_name} is {self.itemsinmachine[item_name]['price']}')
            return
        else: 
            self.itemsinmachine[item_name]['quantity'] -= 1
            self.balance = round(self.balance - self.itemsinmachine[item_name]['price'],2)
            self.total.append({'name': item_name, 'price': self.itemsinmachine[item_name]['price']}) 
            print(f'Purchased {item_name}')
            print(f'Balance: {self.balance}')
            self.amountofsales += round(self.itemsinmachine[item_name]['price'] * self.itemsinmachine[item_name]['quantity'],2) #amountofsalesfrom__init__
            #self.total = round(self.total,2)
            
    def output_change(self):
        if self.balance > 0: 
            print(f'Change: ${self.balance}')
            self.balance = 0.0
        else:
            print('No change')

    def remove_item(self, item_name):
        if item_name in self.itemsinmachine:
            del(self.itemsinmachine[item_name])
            print(f'{item_name} removed from inventory')
        else:
            print('Invalid item')

    def empty_inventory(self):
        self.itemsinmachine = {}
        print('Inventory cleared')

    def get_total_sales(self):
        if not self.total:
            return 0
        return round(sum(items['price'] for items in self.total),2)
    
    def stats(self, N):
        if not self.total:
            print('No sale history in the vending machine')
        else:
            recent = self.total[-N:] #self.total from __init__
            foodname = sorted(set(food['name'] for food in recent))
            print(f'Sale history for the most recent {len(recent)} purchase(s):')
            for i in foodname:
                total = sum(food['price'] for food in recent if food['name'] == i)
                purchase = sum(1 for food in recent if food['name'] == i)
                print(f'{i}: ${total} for {purchase} purchase(s)')
                    

    


    
    
# Create a new vending machine
# vending_machine = VendingMachine()

# # Add some items to the inventory
# vending_machine.__add__('Soda', 1.50, 5)
# vending_machine.__add__('Chips', 0.75, 10)
# vending_machine.__add__('Candy', 0.50, 15)
  
vm = VendingMachine()
vm.add_item("Tlpsrhb", 4.02, 7)
vm.add_item("Qmqtygm", 9.38, 6)
vm.add_item("Erneii", 2.57, 8)
vm.insert_money(5.00)
vm.insert_money(5.00)
vm.purchase("Qmqtygm")
vm.insert_money(2.00)
vm.insert_money(2.00)
vm.purchase("Tlpsrhb")
vm.insert_money(2.00)
vm.insert_money(2.00)
vm.purchase("Tlpsrhb")
vm.empty_inventory()
vm.stats(1)

