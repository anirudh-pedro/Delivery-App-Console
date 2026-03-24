from app import DeliveryApp

class Restaurant:
    def __init__(self,Restaurant_name,Restaurant_id,phone_no,address):
        self.Restaurant_name = Restaurant_name
        self.Restaurant_id = Restaurant_id
        self.phone_no = phone_no
        self.address = address
        self.menu = {}
        DeliveryApp.Restaurant_list.add(Restaurant_name)
        DeliveryApp.Restaurant[Restaurant_name] = self
    
    def add_menu(self,items):
        self.menu.update(items)
    
    def get_menu(self):
        return self.menu

    def display_menu(self):
        for item, price in self.menu.items():
            print(item, price)
    
    
