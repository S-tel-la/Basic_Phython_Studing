#test1
#使用字典储存信息
#附加要求：
# 1.储存一个人的信息，包括名、姓、年龄、居住地，打印信息
# 2.储存一些人喜欢的数字

#example
lalala = {
    'first_name': 'Lalala',
    'last_name': 'Hahaha',
    'age': 28,
    'location': 'Paris',
    }

message = f"{lalala['first_name']} {lalala['last_name']} "
message += f"is {lalala['age']} years old, lives in {lalala['location']}."

print(message)

favorite_number = {}
favorite_number['jen'] = 42
favorite_number['sarah'] = 14
favorite_number['edward'] = 37
favorite_number['phil'] = 66




#test2
#Python字典
#附加要求：
# 1.建立Python字典，储存三个python编程术语及其含义
# 2.建立已学python编程术语的列表其中一些在列表中、一些不在
# 3.遍历字典，打印字典内容，若已学列表中有不在字典的元素，打印并提示

#example
python_dictionary = {
    'for循环': '用于遍历一系列元素或键值对',
    '列表': '用于储存一系列元素',
    '字典': '用于储存一系列键值对',
    }
learned_python = ['for循环','if语句']

for key, value in python_dictionary.items():
    print(f"Key: {key}")
    print(f"Value: {value}")

    if key not in learned_python:
        print(f"You should learn {key}")



#test3
#宠物统计
#附加要求：
# 1.创建多个包含宠物类型、主人、居住地的统计字典
# 2.分别用列表和字典嵌套统计字典
# 3.选择一个嵌套结果，打印

#example
pets_0 = {'pet':'cat', 'owner':'envy', 'location':'USA'}
pets_1 = {'pet':'rabbit', 'owner':'alien', 'location':'UK'}
pets_2 = {'pet':'dog', 'owner':'estella', 'location':'China'}

pets = [pets_0, pets_1, pets_2]
pets_statistics = {
    'cate': pets_0,
    'raba': pets_1,
    'doge': pets_2,
    }

for pet in pets:
    print(pet)










































