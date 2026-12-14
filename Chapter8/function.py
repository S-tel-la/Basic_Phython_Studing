#函数，可通过名字调用(call)的代码块
#简单函数示例
def greet_user():#定义函数，无论是否需要输入参数，都要使用括号
    """显示简单的问候语"""#对函数功能的概括，要求使用三重双引号括起
    print("Hello!")#函数代码块

greet_user()#通过名字调用函数

#若需要打印个性化问候语，要使用形参-在函数代码块中代替输入信息(实参)的参数
def greet_user(username):#username就是形参
    """显示简单的问候语"""
    print(f"Hello, {username.title()}!")

greet_user('jesse')#此处的'jesse'就是实参


#实参的传递
#函数定义可有多个形参，因此调用函数时也会有多个实参
#实参传递有两种方式：
# 位置实参-实参与形参在位置上一致，代码简洁
# 关键字实参-为 形参 = 实参 的形式，代码易读

def describe_pet(animal_type, pet_name):
    """显示宠物的信息"""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('hamster', 'harry')#位置实参
describe_pet('dog', 'willie')#函数定义好后可以使用多次

describe_pet('harry', 'hamster')
#使用位置实参时，必须确定自己知晓形参顺序，否则容易出现错误
describe_pet(animal_type='hamster', pet_name='harry')
#如果不确定形参顺序，可以使用更加保守的关键字实参，指定各个形参对应的实参

#默认值，定义函数时，可以给每个形参设置默认值
#被设定了默认值的形参，即使在调用函数时没有提供实参，程序也可正常运行
#设置默认值时，确认先列出没有默认值的形参，再列出有默认值的形参
def describe_pet(pet_name, animal_type='dog'):
    """显示宠物的信息"""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(pet_name='willie')
describe_pet(animal_type='hamster', pet_name='harry')
#提供实参后，默认值被覆盖

#如果出现实参错误，不用担心，traceback会指出你的错误并给予你修改建议


#用return语句让函数返回任何形式的值
# def get_formatted_name(first_name, last_name):
    """返回标准格式的姓名"""
    full_name = f"{first_name} {last_name}"
    return full_name.title()#将全称返回

musician = get_formatted_name('jimi', 'hendrix')#用变量储存返回值
print(musician)

#联用默认值与条件测试，让实参变成可选的
def get_formatted_name(first_name, last_name, middle_name=''):
    """返回标准格式的姓名"""
    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"

    return full_name.title()

musician = get_formatted_name('john', 'lee', 'hooker')
print(musician)

musician = get_formatted_name('jimi', 'hendrix')
print(musician)

#return返回字典
def build_person(first_name, last_name, age=None):
    #此处的None与上个函数的''用法一致
    """返回一个字典，其中包含有关一个人的信息"""
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age

    return person

musician = build_person('jimi', 'hendrix', age=27)
print(musician)


#在while中使用函数，让代码更简洁
def get_formatted_name(first_name, last_name):
    """返回规范格式的姓名"""
    full_name = f"{first_name} {last_name}"
    return full_name.title()

while True:
    print("\nPlease tell me your name:")
    print("(enter 'q' at any time to quit)")

    f_name = input("First name: ")
    if f_name == 'q':
        break

    l_name = input("Last name: ")
    if l_name == 'q':
        break

    formatted_name = get_formatted_name(f_name, l_name)
    print(f"\nHello, {formatted_name}!")


#向函数传递列表
def greet_users(names):
    """向列表中的每个用户发出简单的问候"""
    for name in names:#设计函数时将形参定义为列表
        msg = f"Hello, {name.title()}!"
        print(msg)

usernames = ['hannah', 'ty', 'margot']
greet_users(usernames)


#在函数中修改列表
def print_models(unprinted_designs, completed_models):
    """
    模拟打印每个设计，直到没有未打印的设计为止
    打印每个设计后，都将其移到列表 completed_models 中
    """
    while unprinted_designs:
        current_design = unprinted_designs.pop()#将未完成的项目弹出
        print(f"Printing model: {current_design}")
        completed_models.append(current_design)#将被弹出的项目转移

def show_completed_models(completed_models):
    """显示打印好的所有模型"""
    print("\nThe following models have been printed:")
    for completed_model in completed_models:
        print(completed_model)

unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)


#若不想让函数改变原有列表，可将实参设置为副本形式
unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs[:], completed_models)
print(unprinted_designs)


#以使用位置实参为前提设计函数
#在形参前加 '*' ，可接受任意数量实参（或称位置实参）
def make_pizza(size,*toppings):#将任意数量形参放最后
    """显示顾客点的比萨配料"""
    print(f"\nMaking a {size}-inch pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")

make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')


#在形参前加 '**' ，可接受任意数量的键值对实参（或称关键字实参）
def build_profile(first, last, **user_info):
    """创建一个字典，其中包含我们知道的有关用户的一切"""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('albert', 'einstein',
                               location='princeton',
                               field='physics')
print(user_profile)



#模块，扩展名为.py的文件，包含的代码可被导入主程序
#可以将函数储存在模块中，隐藏程序代码细节，将重心放在程序的高层逻辑上

#建立pie.py模块，储存make_pie()函数

import pie#导入模块，无需扩展名

pie.make_pie(16, 'apple')
pie.make_pie(12, 'chocolate', 'strawberry', 'marshmallow')

#还可只导入模块中的特定函数，函数数量不限
#from 模块名 import 函数0, 函数1, 函数2

#使用as给导入的函数指定别名
#from 模块名 import 函数名 as 别名
from pie import make_pie as mp

mp(16, 'apple')
mp(12, 'chocolate', 'strawberry', 'marshmallow')

#导入模块中所有函数
#from 模块 import *




























