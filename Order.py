class Order:
    operation = 100
    def __init__(self,item_list,Restaurant_id,customer_id,address_rest,address_custom,custom_dictr,phone_no,name,total):
        Order.operation += 1
        self.order_id = Order.operation
        self.item_list = item_list
        self.Restaurant_id = Restaurant_id
        self.customer_id = customer_id
        self.address_rest = address_rest
        self.address_custom = address_custom
        self.custom_dictr = custom_dictr
        self.phone_no = phone_no
        self.name = name
        self.total = total
    
    
    
    

    