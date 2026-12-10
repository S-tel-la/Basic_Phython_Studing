#if语句，用于检查一系列条件，并据此决定采取什么措施
cars = ['audi', 'bmw', 'subaru', 'toyota']

car = cars[1]
print(car == 'bmw')#条件测试，返回True/False
# == 判断左右是否相等，判断时区分大小写、字符串与数字
# 可使用.lower()、.upper()来“格式化”变量

for car in cars:#for循环与if语句联用会使代码更加简洁
    if car.lower() == 'bmw':#符合条件(if)，条件测试(XX == XX)
        print(car.upper())#符合条件所要采取的措施
    else:#不符合条件(else)，条件测试(同上，已省略)
        print(car.title())#不符合条件时的策略
#每条 if 语句的核心都是一个值为 True 或 False 的表达式
#这种表达式称为条件测试


requested_topping = 'mushrooms'

if requested_topping != 'anchovies':# =!检查左右是否不等
    print("Hold the anchovies!")


#比起字符串，数值的比较更加简单
answer = 17
if answer != 42:#交互时，默认输入的值为字符串，可用int()进行转换
    print("That is not the magic answer. Please try again!")

#数值比较还有<、>、<=、>=

#if语句还可同时检查多个条件
age_0 = 22
age_1 = 18

if age_0 >= 21 and age_1 >= 21:#同时满足两个条件
    print("True")
else:
    print("False")

if age_0 >= 21 or age_1 >= 21:#满足两个条件中的一个
    print("True")
else:
    print("False")

#if语句还可检查列表中是否有特定值
requested_toppings = ['mushrooms', 'onions', 'pineapple']

if 'mushrooms' in requested_toppings:#检查该值是否在列表中
    print("This client need mushrooms.")

banned_users = ['andrew', 'carolina', 'david']
user = 'marie'

if user not in banned_users:#检查该值是否不在列表中
    print(f"{user.title()}, you can post a response if you wish.")


#布尔表达式，用于记录条件，结果要么为True、要么为False
game_active = True#游戏正在运行
can_edit = False#用户不可编辑网站内容




#你已经学会并理解了条件测试，可以开始编写if语句了

#这是最简单的if语句形式，先前我们已经体验过了
#if conditional_test:
#    do something

ages = [30,11,88,6,17,90,25]

for age in ages:
    if age >= 18:
        print("You are old enough to vote!")
        print("Have you registered to vote yet?")
#for循环与if语句经常联用，用于处理列表或其它什么的
#当然，你也可以单独使用if语句对单个或多个变量进行条件测试

#if-else语句可以指定条件测试未通过时要进行的额外操作
for age in ages:
    if age >= 18:
        print("You are old enough to vote!")
        print("Have you registered to vote yet?")
    else:
        print("Sorry, you are too young to vote.")
        print("Please register to vote as soon as you turn 18!")

#if-elif-else语句则可使用多个条件测试
#依次检查条件测试，遇到通过的条件测试就执行相应措施并跳过余下条件测试

for age in ages:
    if age < 4:
        print("Your admission cost is $0.")
    elif age < 18:
        print("Your admission cost is $25.")
    else:
        print("Your admission cost is $40.")

for age in ages:
    if age < 4:
        price = 0
    elif age < 18:
        price = 25
    elif age < 65:#elif可多次调用
        price = 40
    elif age >= 65:#if语句中，else代码块并不被硬性要求使用
        price = 10

    print(f"Your admission cost is ${price}.")
    #此处代码更加简洁
    #if语句只确定门票价格,而不是在确定门票价格的同时打印一条消息

#对同一对象进行多方面测试，使用简单if语句而非if-else/if-elif语句
requested_toppings = ['mushrooms', 'extra cheese']

if 'mushrooms' in requested_toppings:
    print("Adding mushrooms.")
if 'pepperoni' in requested_toppings:
    print("Adding pepperoni.")
if 'extra cheese' in requested_toppings:
    print("Adding extra cheese.")

print("\nFinished making your pizza!")

#如果有某一条件无法满足，最好用条件测试排查并指出
requested_toppings = ['mushrooms', 'green peppers', 'extra cheese']

for requested_topping in requested_toppings:
    if requested_topping == 'green peppers':
        print("Sorry, we are out of green peppers right now.")
    else:
        print(f"Adding {requested_topping}.")

print("\nFinished making your pizza!")

#测试前，最好确定列表非空，以免不必要的输出
requested_toppings = []

if requested_toppings:#0、None、''、""、[]、()、{}，都会返回 False
    for requested_topping in requested_toppings:
        print(f"Adding {requested_topping}.")
    print("\nFinished making your pizza!")
else:
    print("Are you sure you want a plain pizza?")

#为防止出现奇怪的请求，建议使用if语句排查
available_toppings = ['mushrooms', 'olives', 'green peppers', 
                    'pepperoni', 'pineapple', 'extra cheese']

requested_toppings = ['mushrooms', 'french fries', 'extra cheese']

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")

print("\nFinished making your pizza!")











