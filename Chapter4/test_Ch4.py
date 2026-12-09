#test1
#披萨与动物
#附加要求：
# 1.分别用列表储存至少三种披萨、三种动物，并用for循环打印
# 2.分别打印包含披萨、动物名称的语句
# 3.在程序末尾添加一行用来打印总结性语句的代码

#example
pizzas = ['mango pizza','pork pizza','carrot pizza']
animals = ['duck','pig','rabbit']

for pizza in pizzas:
    print(pizza)
    print(f"I like {pizza}.")
print("I really love pizza!\n")

for animal in animals:
    print(animal)
    print(f"{animal.title()} is very cute.")
print("Any of these animals is delicious!\n")



#test2
#数表
#附加要求：
# 1.创建包含整数1~1000000的列表，打印（Ctrl + C可停止输出）
# 2.对该列表调用min、max、sum
# 3.创建包含1~20中所有奇数的列表、3~30中所有3的倍数的列表，用for循环打印
# 4.用列表推导式生成包含整数1~10的立方的列表

#example
billion_num = list(range(1,1000001))
#print(billion_num)#谨慎使用

print(min(billion_num))
print(max(billion_num))
print(sum(billion_num))

single_num = list(range(1,20,2))
three_based_num = list(range(3,30,3))

for num in single_num:
    print(num)

for num in three_based_num:
    print(num)

cubes = [value ** 3 for value in range(1,11)]
for cube in cubes:
    print(cube)



#test3
#你的披萨我的披萨好像不一样~
#附加要求：
# 1.创建test2中pizza的副本，并赋给friend_pizzas
# 2.分别在我的和朋友的披萨列表末尾添加另两种披萨，注意新增披萨不能相同
# 3.打印我和朋友喜欢的披萨的消息，使用for循环
# 4.用切片来打印我和朋友喜欢的披萨有什么区别

#example
friend_pizzas = pizzas[:]

friend_pizzas.append('tomato pizza')
friend_pizzas.append('sausage pizza')

pizzas.append('pineapple pizza')
pizzas.append('Orleans pizza')

print("My favorite pizzas are:")
for pizza in pizzas:
    print(pizza)

print("\nMy friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(pizza)

print("\nI love : ")
for pizza in pizzas[-2:]:
    print(pizza)
print("but my friend love :")
for pizza in friend_pizzas[-2:]:
    print(pizza)



#test4
#自助餐
#附加要求：
# 1.用元组储存自助餐厅的5种食品，用for循环打印
# 2.餐厅调整了菜单，有两种食品被替换，重新定义元组并打印菜品

#example
buffet_foods = ('cake','ice cream','soup','beef','pork')
for food in buffet_foods:
    print(food)

buffet_foods = ('ice cream','beef','pork','mutton','salad')
for food in buffet_foods:
    print(food)




