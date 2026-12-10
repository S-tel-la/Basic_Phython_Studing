#test1
#编写条件测试
#附加要求：
# 1.打印一个条件测试：测试内容、你对结果的预期、实际结果
# 2.检查两个字符串是否相等和不等，使用lower()
# 3.涉及相等、不等、大于、小于、大于等于、小于等于的数值比较
# 4.使用and和or
# 5.测试特定的值是否在、不在列表中

#example
uploaders = ['MrBeast','Mark Rober','seya','PewDiePie','Markiplier','benio']
uploader_1 = 'dida'
uploader_2 = 'MrBeast'

print("Is uploader_2 == 'mrbeast'? I predict False.")
print(uploader_2 == 'mrbeast')

if uploader_2 == 'pewdiepie':
    print('This is PewDiePie!')

if uploader_1 not in uploaders:
    print("This list doesn't have dida.")

if uploader_1 in uploaders:
    print("This list has PewDiePie!")

num_0 = 18
num_1 = 25

if num_0 >= 18 and num_1 > 18:
    print("You can have this salad.")
elif num_0 <= 18 or num_1 < 18:
    print("You can have this cake.")
elif num_0 == 18 and num_1 != 25:
    print("You can have this ice-cream.")



#test2
#外星人入侵！
#附加要求：
# 1.创建alien_color的变量，赋值红、黄或绿
# 2.编写if语句测试外星人是否是绿色，若是，打印得5分
# 3.elif测试外星人是否是黄色，若是，打印得10分
# 4.elif测试外星人是否是红色，若是，打印得15分
# 5.若外星人是其它颜色，打印得0分

#example
alien_color = 'red'

if alien_color == 'green':
    print("5 points")
elif alien_color == 'yelllow':
    print("10 points")
elif alien_color == 'red':
    print("15 points")
else:
    print("0 point, get out!")



#test3
#打招呼
#附加要求：
# 1.用列表储存至少5个普通用户名，其中有一个为'admin'
# 2.遍历普通用户，向每一用户打印个性化问好消息，给管理员打印一条特殊消息
# 3.检查用户表是否为空，若为空则要求添加用户
# 4.用列表储存三个特殊用户
# 5.遍历特殊用户，检查其是否在普通用户，若在，将其从普通用户中移除

#example
common_users = ['admin','everyman','ordinary being','layfolk','mom']
special_users = ['admin','mom','aha']

for common_user in common_users:
    if common_user.lower() == 'admin':
        print("Welcome back, my admin.")
    else:
        print(f"Hello, {common_user.title()}")

for special_user in special_users:
    if special_user in common_users:
        common_users.remove(special_user)
        print(f"{special_user.title()}, you are special user")
    else:
        print(f"Hello, special user {special_user.title()}")







