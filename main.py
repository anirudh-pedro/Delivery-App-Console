# from user import User

# obj = User("Anirudh",1,"Customer",9894969187,"1/1013")

# customer_obj = obj.check_role() 

# customer_obj.PlaceOrder()
# ob2 = User("Anirudh",2,"Customer",9894969817,"1/1012 kodikatta")
# ob3 = User("Anirudh",3,"Restaurant",2947327432,"1/24344t vwf")


from Restaurant import Restaurant
from user import User
from Delivery import Delivery
from service import Services


r1 = Restaurant("A2B", 1, 9876543210, "Chennai")
r1.add_menu({
    "Dosa": 50,
    "Idli": 30
})

r2 = Restaurant("KFC", 2, 9876543211, "Coimbatore")
r2.add_menu({
    "Burger": 120,
    "Chicken": 200
})


d1 = Delivery("Ravi", 101, 9876543210, "nehru street, Tiruppur", "tiruppur", True)
d2 = Delivery("Kumar", 102, 9876543211, "green street, Tiruppur", "tiruppur", True)

d3 = Delivery("Arun", 103, 9876543212, "Coimbatore", "coimbatore", True)
d4 = Delivery("Vijay", 104, 9876543213, "Coimbatore", "coimbatore", False)

obj = User("Anirudh", 1, "Customer", 9894969187, "1/1013 avinashi","tiruppur")
obj = User("Anirudh", 2, "Customer", 9894969187, "1/1013 avinashi","tiruppur")
obj = User("Anirudh", 3, "Customer", 9894969187, "1/1013 avinashi","tiruppur")

customer_obj = obj.check_role()
k = customer_obj.PlaceOrder()

customer_obj = obj.check_role()
k = customer_obj.PlaceOrder()

# if k is not None:
#     Services.delivery_customer(k[0])
#     Services.OrderStatus(k[1])
# customer_obj = obj.check_role()
k = customer_obj.PlaceOrder()



# if order is not None:
# k = cur_obj.receiveOrder(deliv)



# customer_obj.Assign_deliveryBoy()
