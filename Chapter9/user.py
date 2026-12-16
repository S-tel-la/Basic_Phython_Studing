"""一个用来创建用户的类"""

class User():
    """一个创建用户的简单尝试"""

    def __init__(
                self, first_name, last_name, location='UN',
                sex='UN', age=0
                ):
        """初始化用户属性"""
        self.first_name = first_name.title()
        self.last_name = last_name.title()
        self.location = location
        self.sex = sex
        if int(age) >= 0:
            self.age = int(age)
        else:
            print("Your age should over 0.")
        self.login_attempts = 1

    def describe_user(self):
        """打印用户信息摘要"""
        information = f"\nName: {self.first_name} {self.last_name}"
        information += f"\nSex: {self.sex}"
        information += f"\nAge: {self.age}"
        information += f"\nLocation {self.location}"
        information += f"\nLogin: {self.login_attempts}"
        print(information)

    def greet_user(self):
        """向用户进行个性化问候"""
        print(f"Hello, {self.first_name}")

    def increment_login_attempts(self):
        """使登录次数加一"""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """重置登录次数"""
        self.login_attempts = 0















