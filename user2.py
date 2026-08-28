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
