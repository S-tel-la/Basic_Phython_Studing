#在面对对象编程中，类用于创建表示现实世界事务和情景的对象，称作实例化
#类编写的是这些对象的通用属性和行为
#基于类创建的对象可被按需赋予独特个性

class Dog:#类名首字母大写以免与变量、函数相混淆
#类由多个函数组成，类中的函数被称作方法
    """一次模拟小狗的简单尝试"""

    def __init__(self, name, age):
    #形参self在方法间传递其余参数，必须位于首位，无需为self提供实参
        """初始化属性 name 和 age"""
        self.name = name#以self为前缀的变量可随self一起传递给其它变量
        self.age = age

    def sit(self):
        """模拟小狗收到命令时坐下"""
        print(f"{self.name} is now sitting.")

    def roll_over(self):
        """模拟小狗收到命令时打滚"""
        print(f"{self.name} rolled over!")


my_dog = Dog('Willie', 6)#根据类创建实例

print(f"My dog's name is {my_dog.name}.")#使用点号访问实例属性
print(f"My dog is {my_dog.age} years old.")

my_dog.sit()
my_dog.roll_over()


your_dog = Dog('Lucy', 3)#一个类可以创造多个实例

print(f"\nYour dog's name is {your_dog.name}.")
print(f"Your dog is {your_dog.age} years old.")
your_dog.sit()




class Car:
    """一次模拟汽车的简单尝试"""

    def __init__(self, make, model, year):
        """初始化描述汽车的属性"""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0#给属性设默认值，有些属性无需在方法中设置形参

    def get_descriptive_name(self):
        """返回格式规范的描述性信息"""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """打印一条指出汽车行驶里程的消息"""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """将里程表读数设置为指定的值并禁止回调"""
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")#构建方法时要符合现实规律

    def increment_odometer(self, miles):
        """让里程表读数增加指定的量"""
        if miles >= 0:
            self.odometer_reading += miles
        else:
            print("You can't roll back an odometer!")

    def fill_gas_tank(self):
        """将油箱加满"""
        print("The gas tank is full now!")


my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())
my_used_car = Car('subaru', 'outback', 2019)
print(my_used_car.get_descriptive_name())

my_new_car.read_odometer()#调用类内方法的格式

#修改属性的值
my_new_car.odometer_reading = 23#直接修改属性的值
my_new_car.read_odometer()

my_used_car.update_odometer(23_500)#通过方法修改属性的值
my_used_car.read_odometer()

my_used_car.increment_odometer(100)#通过方法让属性的值递增
my_used_car.read_odometer()



#继承，通过调用
#如果新编写的类是一个已有的类的特殊版本或分支，可让其继承已有类的所有属性和方法
#原有的类称作亲类、超类，新类称作子类，子类还可定义自己的属性与方法

class ElectricCar(Car):#继承父类的格式
    """电动汽车的独特之处"""

    def __init__(self, make, model, year):
        """
        先初始化亲类的属性，再初始化电动汽车特有的属性
        """
        super().__init__(make, model, year)#super()函数实现对亲类方法的继承
        self.battery_size = 40#子类独有属性

    def describe_battery(self):#子类独有方法
        """打印一条描述电池容量的消息"""
        print(f"This car has a {self.battery_size}-kWh battery.")

    def fill_gas_tank(self):
    #改写亲类方法，子类定义与亲类一致的方法时会将亲类方法覆盖
        """电动汽车没有油箱"""
        print("This car doesn't have a gas tank!")

my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.describe_battery()



#当一个类的属性与方法过多时，可将其拆分为多个小类
#可以将电动汽车拆分为电池和车子两部分
class Battery:
    """一次模拟电动汽车电池的简单尝试"""

    def __init__(self, battery_size=40):
        """初始化电池的属性"""
        self.battery_size = battery_size

    def describe_battery(self):
        """打印一条描述电池容量的消息"""
        print(f"This car has a {self.battery_size}-kWh battery.")

    def get_range(self):
        """打印一条消息，指出电池的续航里程"""
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225


class ElectricCar(Car):
    """电动汽车的独特之处"""

    def __init__(self, make, model, year):
        """
        先初始化父类的属性，再初始化电动汽车特有的属性
        """
        super().__init__(make, model, year)
        self.battery = Battery()

my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()

#从较高的逻辑层面（而不是语法层面）思考
#你考虑的不是 Python，而是如何使用代码来表示实际事物

#对现实世界的建模方法没有对错之分
#有些方法的效率更高，但要找出效率最高的表示法，需要一定的实践



#导入类
#和函数一样，类也可以被储存在模块中，且一个模块中可以储存多个类
#创建car.py
from car import Car
#要导入一个模块中多个类时，使用from 模块 import 类1, 类2, ...
#导入类时也可使用别名
#如from electric_car import ElectricCar as EC

my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())

my_new_car.odometer_reading = 23
my_new_car.read_odometer()


#还可在模块中导入模块
#创建electric_car.py 

import electric_car as ec #导入整个模块，可以给模块指定别名

my_leaf = ec.ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())



#Python标准库是一组模块，在安装Python时已经包含在内

from random import randint
#randint()将两个整数作为参数，随机返回一个位于这两个整数之间（含）的整数
#在创建与安全相关的应用程序时，不要使用random模块

whatever_number = randint(1, 6)
print(whatever_number)








