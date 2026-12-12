#test1
#汽车租贷、餐厅订位、10的倍数判断
#附加要求：
# 1.询问用户要租什么样的汽车，并打印"Let me see if I can find you a XX"
# 2.询问用户有多少人用餐。若超过8人，指出没有空桌；否则，指出有空桌
# 3.让用户输入一个数，指出它是否是10的倍数

#example
car_lease = input("What kind of car do you want: ")
print(f"Let me see if I can find you a {car_lease.title()}.")

cafeteria_reserve = input("How many people are you: ")
cafeteria_reserve = int(cafeteria_reserve)

if cafeteria_reserve <= 8:
    print("We have vacancy.")
else:
    print("Sorry, we have no vacancy.")

message = "Please input a number"
message += ", I will tell you if it's multiples of 10 or not:"
number = input(message)
number = int(number)

if number % 10 == 0:
    print(f"{number} is multiples of 10.")
else:
    print(f"{number} is not multiples of 10.")



#test2
#披萨配料
#附加要求：
# 1.编写循环，让用户输入披萨配料，
# 2.每输入一种配料，都指出要在披萨中添加此配料
# 3.输入'quit'即可退出程序
# 4.以三种方式结束循环：条件测试、标志、break

#example
question = "Which topping do you want to add in your pizza?"
question += "\nEnter 'quit' when you finished:"
topping = ''

while topping != 'quit':
    topping = input(question)

    if topping != 'quit':
        print(f"Add {topping.title()} in your pizza.")



active = True
while active:
    topping = input(question)

    if topping == 'quit':
        active = False
    else:
        print(f"Add {topping.title()} in your pizza.")


while True:
    topping = input(question)\

    if topping == 'quit':
        break
    else:
        print(f"Add {topping.title()} in your pizza.")



#test3
#三明治主理人
#附加要求
# 1.创建sandwich_orders列表（待完成列表），储存至少三种三明治名称
# 2.待完成列表中'pastrami'至少出现三次
# 3.打印'pastrami'已售罄并将其全部移除，打印列表，确定已移除干净
# 4.创建finished_sandwiches空列表（已完成列表）
# 5.遍历待完成列表，打印该三明治制作完成的信息，并将其转移至已完成列表
# 6.打印已完成列表

#example
sandwich_orders = ['pastrami', 'tuna', 'lettuce', 'tomato',
                'chicken', 'pastrami', 'beef', 'pastrami']
finished_sandwiches = []

print("Our pastrami has been sold out.")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')
print(sandwich_orders)

while sandwich_orders:
    finished = sandwich_orders.pop()
    print(f"I made your {finished} sandwich.")
    finished_sandwiches.append(finished)

print(finished_sandwiches)


