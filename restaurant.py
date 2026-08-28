class Restaurant():
    def __init__(self, restaurant_name, cuisine_type, seat_no):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.seat_no = seat_no
        self.number_served = 0
    def describe_restaurant(self):
        print(self.restaurant_name)
        print(self.cuisine_type)
        print(self.seat_no)
    def open_restaurant(self):
        print(f"{self.restaurant_name} is open")
    def show_status(self):
        self.describe_restaurant()
        self.open_restaurant()
    def set_number_served(self, number):
        self.number_served = number
        print(self.number_served)
    def increment_number_served(self, number_served):
        self.number_served += number_served
    def flavors(self):
        flavours = ['strawberry', 'vanilla', 'bannana', 'mango', 'pineapple']
        for flavour in flavours:
            print(flavour)

    