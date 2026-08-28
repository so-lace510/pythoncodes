class Admin(User):
    def __init__(self, first_name, last_name, state, gender):
        super().__init__(first_name, last_name, state, gender)
        self.privileges =  Privileges()
