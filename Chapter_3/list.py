#列表用于储存一系列元素，可同时储存数字、字符串、列表等

#列表的简单示例
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles)


#你还可以通过元素的索引来访问元素，Python从0开始计数
print(bicycles[0].title())#得到干净美观的输出
print(bicycles[-1])#访问最后一个列表元素，倒数第n亦从此法
#可以像使用其它变量一样使用由索引访问的元素
message = f"My first bicycle was a {bicycles[0].title()}."
print(message)


#修改列表元素，指定列表名与元素索引
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

motorcycles[0] = 'ducati'#修改元素
print(motorcycles)


#添加元素有两种方法
motorcycles = ['honda', 'yamaha', 'suzuki']

#.append()追加方法，将元素添加到列表末尾，亦可用于列表的动态创建
motorcycles.append('ducati')
print(motorcycles)

motorcycles = []

motorcycles.append('honda')
motorcycles.append('yamaha')
motorcycles.append('suzuki')
print(motorcycles)

#.insert()插入方法，可以指定位置
motorcycles.insert(0, 'ducati')
print(motorcycles)


#删除元素，均可指定元素索引
#1.使用del，将元素从列表中彻底删除并不再使用
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

del motorcycles[1]
print(motorcycles)

#2.使用.pop()，将元素从列表中弹出，弹出的变量可被变量储存
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

popped_motorcycle = motorcycles.pop(1)
print(motorcycles)
print(popped_motorcycle)

#3.使用.remove()，不知道元素索引，但知道元素的值
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)

motorcycles.remove('ducati')
# remove() 方法只删除列表中第一个指定的值。
# 如果要删除的值可能在列表中出现多次，就需要使用循环
print(motorcycles)


#列表元素排序
#sort()按字母顺序、数字大小永久排序
cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort()
print(cars)

#sorted()按字母顺序、数字大小临时排序
cars = ['bmw', 'audi', 'toyota', 'subaru']

print("Here is the original list:")
print(cars)

print("\nHere is the sorted list:")
print(sorted(cars))
print(sorted(cars,reverse=True))

print("\nHere is the original list again:")
print(cars)


#.reverse()反向打印列表
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)

cars.reverse()#永久修改，可再次调用该函数进行回复
print(cars)


#len()用于确定列表长度，返回元素个数
len(cars)









