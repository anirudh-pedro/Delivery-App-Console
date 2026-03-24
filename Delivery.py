from app import DeliveryApp

class Delivery:
    def __init__(self,name,user_id,phone_no,address,distr,available):
        self.name = name
        self.deliveryBoy_id = user_id
        self.phone_no = phone_no
        self.address = address
        self.distr = distr
        self.available = available
        if self.distr in DeliveryApp.Delivery_boy:
            DeliveryApp.Delivery_boy[self.distr].append(self)
        else:
            DeliveryApp.Delivery_boy[self.distr] = [self]



    