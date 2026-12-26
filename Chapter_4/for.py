#for循环
# 可对列表中所有元素执行相同操作，避免批量操作造成的代码冗余

magicians = ['alice', 'david', 'carolina']
for magician in magicians:#将列表中的元素依次赋给该变量，冒号表示下一行为循环第一行
    print(magician)#对所有元素进行的操作，需要4空格缩进
    print(f"{magician.title()}, that was a great trick!")
    #可对每个元素执行多个操作

print(f"I can't wait to see your next trick, {magician.title()}.\n")
#未缩进，此时magician的值为列表最后一个元素的值


#range()可生成一系列数
for value in range(1, 5):
    print(value)
#range()从第一个指定值（开始值）开始数，在到达第二个指定值（终止值）前停止
#若未设置两个值，则开始值默认为0

#通过list()，可range()用于创建列表
even_numbers = list(range(2, 11, 2))
#第三个指定值为步长，输出为开始值+步长，止于终止值前
print(even_numbers)


#for循环与range()计算乘方
squares = []
for value in range(1,11):
    square = value ** 2
    #使用临时变量square可让代码更易读，直接将value ** 2追加到列表更简洁
    #两种方法按需使用，建议先编写易读代码，审核代码时再考虑采用简洁代码
    squares.append(square)

print(squares)


#数值列表的简单统计计算
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
min(digits)#最小值
max(digits)#最大值
sum(digits)#总和

#列表推导式，for循环的简洁使用
squares = [value**2 for value in range(1, 11)]
print(squares)


#切片，处理列表的部分元素
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[0:3])#与range()类似的开始值与终止值
print(players[1:4])
print(players[:4])#未设置开始值，默认0
print(players[2:])#未设置终止值，输出直至末尾
print(players[-3:])
#负数索引返回与列表末尾有相应距离的元素，因此可以输出列表末尾的任意切片

#遍历切片
print("Here are the first three players on my team:")

for player in players[:3]:
    print(player.title())

#复制列表，有两种策略
my_foods = ['pizza', 'falafel', 'carrot cake']

#切片赋值，二者不关联
friend_foods = my_foods[:]

print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)
#可以看到两个列表各自增添了一个变量

#列表赋值，二者直接关联
friend_foods = my_foods

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)
#可以看到两个列表都新增了两个元素


#元组tuple，不可变更的列表
my_t = (3,)
#使用圆括号，元组由逗号标识，即使只有一个元素，也必须在元素后添加逗号
dimensions = (200, 50)#这是一个包含200和50的元组
print(dimensions[0])#访问元组的语法与访问列表的一致
print(dimensions[1])

dimensions[0] = 250
#给出报错，提示元组无法修改

#可以使用for循环遍历元组中元素
dimensions = (200, 50)
for dimension in dimensions:
    print(dimension)

#元组元素不可直接修改，但可以重新定义元组
dimensions = (200, 50)
print("Original dimensions:")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 100)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)


#代码格式简要
# 1.每级缩进使用4个空格
# 2.每行不超过80字符
# 3.使用适量空格分隔程序的不同部分
# 一切解释权归 PEP 8 指南所有

