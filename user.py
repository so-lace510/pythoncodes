class User():
    def __init__(self, first_name, last_name, state, gender):
        self.first_name = first_name
        self.last_name = last_name
        self.state = state
        self.gender = gender
        self.login_attempts = 0
        self.privileges = ['can add post', 'can delete post', 'can ban user', 'can edit post', 'can like post']
    def describe_user(self):
        print(f"User:{self.first_name} {self.last_name}State:{self.state}Gender:{self.gender}")
    def greet_user(self):
        print(f"Hello {self.first_name} {self.last_name}")
    def increment_login_attempts(self, login_attempts):
        self.login_attempts += login_attempts
        return self.login_attempts
    def reset_login_attempts(self):
        self.login_attempts = 0
        return self.login_attempts


class Privileges():
    def __init__(self, privilege = None):
        if privilege is None:
            self.privilege = ['can add post', 'can delete post', 'can ban user', 'can edit post', 'can like post']
        else:
            self.privilege = privilege
    def show_privileges(self):
        admin_privileges = ['can take down post', 'can set algorithm', 'can lock app']
        for admin_privilege in admin_privileges:
            print(admin_privilege)

class Admin(User):
    def __init__(self, first_name, last_name, state, gender):
        super().__init__(first_name, last_name, state, gender)
        self.privileges =  Privileges()
