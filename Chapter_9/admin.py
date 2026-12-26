"""一个用来创建管理员的类与一个显示权限的类"""
from user import User


class Privileges():
    """一个模拟用户权限的类"""

    def __init__(self):
        """初始化用户权限"""
        self.privileges = ['can add post', 'can delete post','can ban user']

    def show_privileges(self):
        """显示用户权限"""
        for privilege in self.privileges:
            print(privilege)


class Admin(User):
    """基于用户创建管理员的类"""

    def __init__(
                self, first_name, last_name, location='UN',
                sex='UN', age=0
                ):
        """初始化亲类属性"""
        super().__init__(
                        first_name, last_name, location='UN',
                        sex='UN', age=0
                        )
        self.privileges = Privileges()

    def greet_admin(self):
        """管理员的专属问候"""
        print("\nWELCOME BACK, MY ADMIN\n")






















