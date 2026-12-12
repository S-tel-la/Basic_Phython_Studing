#要解决最终用户的问题，通常需要从用户那里获取一些信息
#因此需要用户进行输入（input）

#input()函数让程序暂停运行，等待用户输入一些文本，并将文本赋给一个变量
message = input("Tell me something, and I will repeat it back to you: ")
print(message)

#应为用户指定清晰易懂的提示，指出希望用户提供什么样的信息
name = input("Please enter your name: ")
print(f"\nHello, {name}!")

#有时需要指出获取特定输入的原因
#多行输出建议先将提示赋给一个变量，再将这个变量传递给 input() 
prompt = "If you share your name, we can personalize the messages you see."
prompt += "\nWhat is your first name? "

name = input(prompt)
print(f"\nHello, {name}!")

#使用int()将字符串转换为数值
height = input("How tall are you, in inches? ")
height = int(height)

if height >= 48:
    print("\nYou're tall enough to ride!")
else:
    print("\nYou'll be able to ride when you're a little older.")

#求模运算符，将两数相除并返回余数
number = input("Enter a number, and I'll tell you if it's even or odd: ")
number = int(number)

if number % 2 == 0:
    print(f"\nThe number {number} is even.")
else:
    print(f"\nThe number {number} is odd.")



#While循环不同于for 循环，while 循环则不断运行，直到指定的条件不再满足
#因此要格外小心使用，避免无限循环的局面
#若不幸陷入无限循环，可在终端窗口按Ctrl + C或关闭终端窗口
current_number = 1
while current_number <= 5:
    print(current_number)
    current_number += 1

#设置随时可退出的循环
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

message = ""#提前定义变量增加可读性与程序运行速度
while message != 'quit':
    message = input(prompt)#赋值

    if message != 'quit':#确定用户不想退出
        print(message)
#先赋值再打印可以避免打印空白
#使用if避免打印'quit'


#标志(flag)
#复杂程序中，程序运行需要检查多个条件
#因此定义一个变量，即标志，来判断整个程序是否处于活动状态
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

active = True#标志，让程序最初处于活动状态
while active:
    message = input(prompt)

    if message == 'quit':
        active = False#通过if语句改变标志状态，还可使用elif添加条件
    else:
        print(message)


#break退出循环在所有Python循环中都可使用 break 语句
prompt = "\nPlease enter the name of a city you have visited:"
prompt += "\n(Enter 'quit' when you are finished.) "

while True:#以此打头的循环将不断运行，直至遇到break语句
    city = input(prompt)

    if city == 'quit':
        break
    else:
        print(f"I'd love to go to {city.title()}!")

#continue返回循环开头
current_number = 0
while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue

    print(current_number)#将打印10以下的奇数


#while循环处理字典
#大量修改列表或字典不宜使用for循环，python难以在更改过的列表或字典中跟踪元素
#批量处理列表或字典元素时多使用while

#在列表间转移元素
unconfirmed_users = ['alice', 'brian', 'candace']
confirmed_users = []

while unconfirmed_users:#当未验证用户为空时停止循环
    current_user = unconfirmed_users.pop()

    print(f"Verifying user: {current_user.title()}")
    confirmed_users.append(current_user)


print("\nThe following users have been confirmed:")
for confirmed_user in confirmed_users:#显示所有已验证用户
    print(confirmed_user.title())


#删除特定值的所有列表元素
pets = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
print(pets)

while 'cat' in pets:
    pets.remove('cat')#还记得吗，.remove()只能移除第一个出现的元素

print(pets)


#用户输入实现字典填充
responses = {}
polling_active = True

while polling_active:
    name = input("\nWhat is your name? ")
    response = input("Which mountain would you like to climb someday? ")       

    responses[name] = response

    #询问是否还有人要参与调查
    repeat = input("Would you like to let another person respond? (yes/no) ")
    if repeat == 'no':
        polling_active = False

print("\n--- Poll Results ---")

for name, response in responses.items():
    print(f"{name} would like to climb {response}.")













