#test1
#餐馆
#附加要求：
# 1.创建Restaurant类，包含两个属性：restaurant_name 和 cuisine_type
# 2.创建describe_restaurant()和open_restaurant()方法
# 3.添加set_number_served()设置就餐人数
# 4.添加increment_number_served()让就餐人数递增
# 5.创建三个实例，调用方法

#example
class Restaurant:
    """简单模拟餐馆"""

    def __init__(self, restaurant_name, cuisine_type):
        """初始化餐馆属性"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """简单介绍餐馆"""
        describe = f"\nOur restaurant named {self.restaurant_name}"
        describe += f"\nWe have {self.cuisine_type}"

    def open_restuarant(self):
        """餐馆开张声明"""
        print(f"\n{self.restaurant_name} has opened")

    def set_number_served(self, number_served):
        """设置餐厅已接待人数"""
        self.number_served = int(number_served)
        print(f"\nWe have served {self.number_served} people.")

    def increment_number_served(self, daily_served):
        """记录当天用餐人数,并加入总接待人数"""
        self.number_served += int(daily_served)
        print(f"\nToday, We have served {daily_served} people.")


my_restaurant = Restaurant('Dongfeng', 'Chinese cuisine')
Nox_restaurant = Restaurant('Detective', 'British cuisine')
Anna_restaurant = Restaurant('Chandelle', 'Fench cuisine')

my_restaurant.describe_restaurant()
my_restaurant.open_restuarant()
my_restaurant.set_number_served(10000000)
my_restaurant.increment_number_served(100)
print(my_restaurant.number_served)



#test2
#冰淇淋店开业！
#附加要求：
# 1.通过Restaurant创建一个子类IceCreamStand
# 2.添加flavors属性，编写显示所有风味的方法
# 3.创建实例并调用方法

#example
class IceCreamStand(Restaurant):
    """基于餐馆，简单模拟冰淇淋店"""

    def __init__(self, restaurant_name, cuisine_type, *flavors):
        """初始化亲类属性，再初始化冰淇淋店独有属性"""
        super().__init__(restaurant_name, cuisine_type)
        if flavors:
            self.flavors = flavors
        else:
            self.flavors = ['plain']

    def describe_flavors(self):
        """列举风味"""
        print("\nWe have these flavors:")
        for flavor in self.flavors:
            print(flavor)
        print("---END---\n")

    def add_flavors(self,*new_flavors):
        """添加新口味并进行宣传"""
        print("\nWe have added these flavors:")
        for new in new_flavors:
            print(new)
            self.flavors.append(new)
        print("Welcome to buy new flavor!")
            
my_icecreamstand = IceCreamStand('Sweetie', 'ice cream')
my_icecreamstand.describe_restaurant()
my_icecreamstand.open_restuarant()
my_icecreamstand.set_number_served(100000000)
my_icecreamstand.describe_flavors()
my_icecreamstand.add_flavors('chocolate', 'strawberry', 'vanilla')
my_icecreamstand.describe_flavors()



#test3
#用户登记
#附加要求：
# 1.创建user.py模块，储存User类
# 2.包含属性first_name、last_name、login_attempts及其它用户简介中常出现的属性
# 3.定义describe_user()方法，打印用户信息摘要
# 4.再定义greet_user() 方法，向用户发出个性化问候
# 5.编写increment_login_attempts()方法，将属性login_attempts的值加1
# 6.编写reset_login_attempts()方法，将属性login_attempts的值重置为0
# 7.创建admin.py模块储存User子类Admin与新类Privileges
# 8.Admin有特殊属性privileges，Privileges只有属性privileges
# 9.Privileges有show_privileges()方法，用于展示用户权限

import admin as ad 

whoever = ad.User('Whoever', 'Whatever', age=28)
me = ad.Admin('A', 'X')

whoever.describe_user()
whoever.greet_user()
whoever.increment_login_attempts()
print(whoever.login_attempts)
whoever.reset_login_attempts()
print(whoever.login_attempts)

me.greet_admin()
me.privileges.show_privileges()



#test4
#访问Python 3 Module of the Week，开始探索Python标准库






















