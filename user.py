# from app import DeliveryApp
from Delivery import Delivery
from Customer import Customer
from app import DeliveryApp
from Restaurant import Restaurant

class User:
    def __init__(self,name,user_id,role,phone_no,address,dictr):
        self.__name = name
        self.__user_id = user_id
        self.__role = role
        self.__phone_no = phone_no
        self.__address = address
        self.__dictr = dictr
        res = self.validate()
        if res:
            print("user registered successfully")
        else:
            print("user_id already exist")
        
    def check_role(self):
        if self.__role == "deliveryBoy":
            
            obj = Delivery(self.__name,self.__user_id,self.__phone_no,self.__address,self.__dictr,True)
            # DeliveryApp.Delivery_boy[distr].append(obj)
            return obj
        elif self.__role == "Customer":
            obj = Customer(self.__name,self.__user_id,self.__phone_no,self.__address,self.__dictr)
            return obj
        elif self.__role == "Restaurant":
            print("Enter restaurant name")
            Restaurant_name = input()
            # self.__Restaurant_name = Restaurant_name
            obj = Restaurant(Restaurant_name,self.__user_id,self.__phone_no,self.__address)
            return obj

    
    def validate(self):
        if self.__user_id in DeliveryApp.user:
            return False 
        DeliveryApp.user.add(self.__user_id)
        return True
    


    