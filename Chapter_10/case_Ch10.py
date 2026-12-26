#case1
#创建你的Python学习笔记
#附加要求：
# 1.文件命名为learning_python.txt，总结至此学到的Python知识
# 2.每一行都以“In Python you can”打头
# 3.将文件内容打印在终端
# 3.使用replace()将每一行的'Python'换成'C'，并确认更换成功

#example
from pathlib import Path
import json

path = Path('Chapter10/learning_python.txt')

contents = "In Python you can print messages.\n"
contents += "In Python you can calculate.\n"
contents += "In Python you can make list.\n"
contents += "In Python you can deal with data in batches.\n"
contents += "In Python you can make dictionary.\n"
contents += "In Python you can deal with data based on conditions.\n"
contents += "In Python you can realize interaction.\n"
contents += "In Python you can design functions.\n"
contents += "In Python you can define classes.\n"
contents += "In Pythonyou can settle documents.\n"

path.write_text(contents)

contents = path.read_text()

for content in contents.splitlines():
    print(content)

contents = contents.replace('Python', 'C')
print(contents)




#case2
#访客簿
#附加要求：用while循环提示用户输入名字，写入guest_book.txt，每条记录占一行

#example
from pathlib import Path

path = Path('Chapter10/guest_book.txt')

print("If you need to visit, please give me your name.")
print("(Enter 'q' to quit)")

guest_names = ""
while True:
    guest_name = input("What's your name: ")
    if guest_name == 'q':
        break
    elif guest_name.strip() == '':#防止用户输入为空
        print("The name can not be empty.")
        continue
    else:
        guest_names += f"{guest_name}\n"
        path.write_text(guest_names)

    other_guest = input("Anyone else nedds to visit (Y/N/q): ").strip()
    if other_guest == 'Y':
        continue
    elif other_guest == 'q':
        break
    elif other_guest == 'N':
        break
    else:
        print("You can only enter 'Y' or 'N' or 'q'")




#case3
#加法与猫狗
#附加要求：创建while循环，让用户能够进行加法运算，避免ValueError异常

#example
from pathlib import Path

print("You can add two number here\n(Enter 'q' to quit)")
while True:
    first_number = input("The first number: ").strip()
    if first_number == 'q':
        break
    else:
        try:
            first_number = int(first_number)
        except ValueError:
            print("Please enter number.")
            continue

    second_number = input("The second number: ").strip()
    if second_number == 'q':
        break
    else:
        try:
            second_number = int(second_number)
        except ValueError:
            print("Please enter number.")
            continue

    add_num = first_number + second_number
    print(f"{first_number} + {second_number} = {add_num}")




#case4
#你喜欢哪个数？
#附加要求：
# 1.编写程序，提示初次使用的用户输入自己的名字和喜欢的数字
# 2.用户再次输入自己名字的时候显示用户喜欢的数字
# 3.在编写完成后进行重构

#example
#重构前
from pathlib import Path
import json

path = Path('Chapter10/favorite_number.json')

active = True
while active:
    username = input("What's your name: ")
    if username == 'q':
        active = False


    if path.exists():#看是否录入过用户
        contents = path.read_text()
        user_number = json.loads(contents)
        if username in user_number.keys():#该用户录入过
            favorite_number = user_number[username]
            print(f"Your favorite number is {favorite_number}.")        
        else:#该用户未录入
            favorite_number = input("What's your favorite number: ")
            if favorite_number == 'q':
                active = False
            else:  
                user_number[username] = favorite_number
                user_number = json.dumps(user_number)
                path.write_text(user_number)
                print(f"Your favorite number is {favorite_number}.")

    else:#本程序没有录入过用户
        user_number = {}
        favorite_number = input("What's your favorite number: ")
        if favorite_number == 'q':
                active = False
        else:  
                user_number[username] = favorite_number
                user_number = json.dumps(user_number)
                path.write_text(user_number)
                print(f"Your favorite number is {favorite_number}.")







#重构后
from pathlib import Path
import json

def find_file(path):
    """寻找json文件是否存在,若存在就获取内容"""
    if path.exists():
        contents = path.read_text()
        contents = json.loads(contents)
        return contents
    else:
        return None

def get_new_usernumber(username, contents, path):
    """提示新用户输入数字"""
    favorite_number = input("What's your favorite number: ")
    contents[username] = favorite_number
    contents = json.dumps(contents)
    path.write_text(contents)
    return favorite_number

def find_username(username, contents, path):
    """
    若文件中包含用户名,就获取用户喜欢的数
    若未包含,就询问并储存用户喜欢的数
    """
    if username in contents:
        return contents[username]
    else:
        favorite_number = get_new_usernumber(username, contents, path)
        return favorite_number

def user_name_and_number(path):
    """
    让用户输入名字并查询是否录入过该用户
    若未录入,记录用户喜欢的数字
    若已录入,返回用户喜欢的数字
    """
    username = input("What's your name: ")
    user_number = find_file(path)
    if user_number:
        favorite_number = find_username(username, user_number, path)
        print(f"Your favorite number: {favorite_number}")
    else:
        user_number = {}
        favorite_number = get_new_usernumber(username, user_number, path)
        print(f"Your favorite number: {favorite_number}")

path = Path('Chapter10/favorite_number.json')
while True:
    user_name_and_number(path)
    active_message = input("Do you want to continue this?(Y/N): ")
    if active_message == ' n':
        break
    else:
        continue

    
    








