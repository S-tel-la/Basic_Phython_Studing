#字典，为真实物体建模的前置知识
#由一系列键值对组成

#一个简单的字典
#还记得之前入侵的外星人吗？现在是我们的教具了
alien_0 = {'color': 'green', 'points': 5}
#键-颜色、分数，值-绿色、5，每个键都与至少一个值关联
#键值间以冒号分隔，键值对间以逗号分隔

print(alien_0['color'])#访问字典中特定值的方法
print(alien_0['points'])

#你击败了一个外星人！让我们看看你得了多少分
new_points = alien_0['points']
print(f"You just earned {new_points} points!")

#字典是一个动态结构，可随时添加新的键值对
#让我们标记外星人的位置吧
alien_0['x_position'] = 0
alien_0['y_position'] = 25
print(alien_0)

#在空字典中添加键值对
#旧的外星人已经被消灭，紧接着到来的是新的外星人！
alien_0 = {}

alien_0['color'] = 'green'
alien_0['points'] = 5

print(alien_0)
print(f"The alien is {alien_0['color']}.")

#补兑，外星人脱下了它的伪装，它变色辣！
alien_0['color'] = 'yellow'
print(f"The alien is now {alien_0['color']}.")

#让我们的观察手播报外星人的实时位置吧
alien_0 = {'x_position': 0, 'y_position': 25, 'speed': 'medium'}
print(f"Original position: {alien_0['x_position']}")

#外星人的速度有三种
if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:
    x_increment = 3

#这是观察手预测的外星人下一秒的位置
alien_0['x_position'] = alien_0['x_position'] + x_increment

print(f"New position: {alien_0['x_position']}")

#删除键值对，使用del语句
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)
#这是入侵的外星人

del alien_0['points']
print(alien_0)
#这是被消灭的外星人


#字典不仅可以储存单个对象的多维信息，还可以储存多个对象的信息
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }
#键过多时，可以在输入左花括号后回车，每个键及右花括号前缩进4空格
#在最后一个键值对后也加上逗号，为以后添加键值做准备

#使用get()访问值，避免出现“不存在”错误

alien_0 = {'color': 'green', 'speed': 'slow'}

point_value = alien_0.get('points', 'No point value assigned.')
#第一个参数用于指定键，第二个参数用于返回指定键不存在时的值
print(point_value)
#这样就不会引发错误

#和列表类似，字典也可以进行遍历
user_0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
    }

for key, value in user_0.items():#分别用临时变量储存字典中的键和值
    print(f"\nKey: {key}")
    print(f"Value: {value}")

#先前的示例字典也可遍历
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }

for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}.")

#若要单独遍历键，调用.keys()
#遍历字典时，会默认遍历所有的键，但显式使用.keys()更易读
friends = ['phil', 'sarah']

for name in sorted(favorite_languages.keys()):#让姓名按字母顺序排序
    print(f"{name.title()}, thank you for taking the poll.")

    if name in friends:
        language = favorite_languages[name].title()
        print(f"\t{name.title()}, I see you love {language}!")

#还可以对键或值进行检查
if 'erin' not in favorite_languages.keys():
    print("Erin, please take our poll!")

#遍历字典所有的值
print("The following languages have been mentioned:")
for language in set(favorite_languages.values()):
    #set()将值转为集合，剔除重复项
    print(language.title())

#集合可以用花括号直接创建，元素间用逗号隔开
languages = {'python', 'rust', 'python', 'c'}

print(language)


#嵌套，可以在列表中嵌套字典，在字典中嵌套列表，甚至在字典中嵌套字典

#在列表中嵌套字典
#一小批外星人正在赶来！
alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}
alien_2 = {'color': 'red', 'points': 15}

aliens = [alien_0, alien_1, alien_2]

for alien in aliens:
    print(alien)

#一大批外星人正在赶来
aliens = []

for alien_number in range(30):#30次循环，用来创造外星人
    new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
    aliens.append(new_alien)

for alien in aliens[:5]:
    print(alien)
print("...")

print(f"Total number of aliens: {len(aliens)}")

#外星人进化，变色加速！
for alien in aliens[:3]:#循环，避免重复操作
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10
    elif alien['color'] == 'yellow':#你还可以进一步扩展
        alien['color'] = 'red'
        alien['speed'] = 'fast'
        alien['points'] = 15

for alien in aliens[:5]:
    print(alien)
print("...")

#在字典中嵌套列表
pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra cheese'],
    }

# 概述顾客点的比萨
print(f"You ordered a {pizza['crust']}-crust pizza "
    "with the following toppings:")
#print分行示例，每行文本均需被引号括起

for topping in pizza['toppings']:
    print(f"\t{topping}")

#用字典嵌套字典
users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
        },

    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris',
        },

    }

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first']} {user_info['last']}"
    location = user_info['location']

    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")










