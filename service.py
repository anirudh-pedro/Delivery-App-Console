# from user import User
from app import DeliveryApp
from Order import Order

class Services:

    def __init__(self,user):
        self.user = user
        # self.custom_obj = self

    def placeOrder(self):
        print("Here are the restaurants:")
        def list_name(Restaurant_list):
            if not Restaurant_list:
                print("There is no Restaurant available")
                # return None
            print("***********")
            for i in Restaurant_list:
                print(i)
            print("***********")     
        list_name(DeliveryApp.Restaurant_list)
            # return
        while True:
            print("Select one restaurant")
            rest = input()
            if rest not in DeliveryApp.Restaurant_list:
                print("Invalid Restaurant name")
            else:
                print("this are the available food items")
                restaurant_obj = DeliveryApp.Restaurant[rest]
                val = restaurant_obj.get_menu()
                print("**********")
                for i,j in val.items():
                    print(i, j)
                print("**********")
                item_quant = {}
                while True:
                    print("Enter exit after choosing")
                    item_name = input()
                    if item_name == "exit":
                        break
                    if item_name not in val:
                        print("not a valid item")
                    else:
                        print("enter the quantity")
                        quant = int(input())
                        if item_name not in item_quant:
                            item_quant[item_name] = [val[item_name], 0]
                        item_quant[item_name][1] += quant
                if item_quant:
                    l = self.CreateOrder(item_quant,rest,restaurant_obj)
                    return l
                else:
                    print("No items to generate bill")
                break
        
    def CreateOrder(self,item_quant,rest,restaurant_obj):
        total = 0
        print("*********bill*********")
        for i,j in item_quant.items():
            print("price = ",i,"quantity = ",j[1], "price = ",j[0])
            price,qu = j
            total += (price * qu)
        
        obj = Order(item_list = item_quant,Restaurant_id = rest,customer_id = self.user.get_id(),address_rest="Tiruppur, avinashi",address_custom = self.user.get_address(), custom_dictr = self.user.get_dictr(),phone_no = 9898348335,name = self.user.get_name(),total = total)

        DeliveryApp.order[obj] = False

        print("total = ",total)
        print("********************")
        k = self.Assign_deliveryBoy(restaurant_obj,obj)
        print("order placed successfully")
        return (k,obj)
    
    def Assign_deliveryBoy(self,restaurant_obj,order_obj):
        # print("delivery)
        location = self.user.get_dictr().lower()
        print(location)
        for loc,obj in DeliveryApp.Delivery_boy.items():
            if loc == location:
                for i in obj:
                    if i.available == True:
                        i.available = False
                        print("*************************")
                        print("Delivery boy assigned")
                        print("name",i.name)
                        print("contact",i.phone_no)
                        print("delivery time 20 mins")
                        print("*************************")
                        return i
                        # break
                print("No available delivery boy")
                return None


    @staticmethod
    def delivery_customer(order):
        order.available = True
        print("Order delivered successfully")

    @staticmethod
    def OrderStatus(obj):
        DeliveryApp.order[obj] = True
        
        
    @staticmethod
    def display_order():
        arr = DeliveryApp.order.items()
        for i,j in arr:
            print(i.name,i.order_id,j)
    

    
    