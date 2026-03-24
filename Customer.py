# from user import User
# from app import Restaurant_list
# from app import Restaurant
from service import Services

class Customer:
    def __init__(self,name,user_id,phone_no,address,dictr):
        self.__name = name
        self.__user_id = user_id
        self.__phone_no = phone_no
        self.__address = address
        self.__dictr = dictr

    def get_id(self):
        return self.__user_id
    
    def get_dictr(self):
        return self.__dictr

    def get_name(self):
        return self.__name
    
    def get_address(self):
        return self.__address

    def get_phone_no(self):
        return self.__phone_no

    def PlaceOrder(self):
        service = Services(self)
        return service.placeOrder()
        # service.receiveOrder()
        
    
    
                    
            
            
    
