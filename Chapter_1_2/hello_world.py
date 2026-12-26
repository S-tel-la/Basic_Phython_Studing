# 这是一段注释

print("Hello Python world!")
#将括号内的内容打印至终端,文本信息需要添加引号，单双引号皆可，但推荐双引号
#使用引号引起的被称作字符串，被引号左右串起
#交互时一般默认用户输入字符串，若需求数字，可使用int()函数

#亦可将信息存在变量中
message_1 = "\nHello Python world!\n"#可添加\n进行换行，让输出更加美观
print(message_1)

message_2 = "\tHello Python Crash Course world!"#制表符，缩进用
print(message_2.title())#将字符串内所有单词的首字母大写
#upper()全大写，lower()全小写，capitalize()首字母大写
print(f"\nHi,\n {message_2.upper()}{message_1.capitalize()}")
#使用f"{变量名1}{变量名2}"可以将信息串联显示

#消除字符串中空格
favorite_language = 'python '
print(favorite_language.strip())
#若只需删除一侧空格，使用.rstrip()、.lstrip()进行右侧、左侧空格删除

nostarch_url = 'https://nostarch.com'
print(nostarch_url.removeprefix('https://')) #删除前缀
print(nostarch_url.removesuffix('.com')) #删除后缀



#整数与浮点数的加减乘除，均支持运算律
print(2 + 3) #加
print(3 - 2) #减
print(2 * 3) #乘
print(3 / 2) #除,结果总为浮点数
print(3 ** 2) #幂运算
#包含浮点数的运算结果总为浮点数
print(0.1 + 0.2) #浮点数运算时可能会出现精度问题
print(0.1 * 3)
print(0.3 / 1)
print(0.3 ** 2)

#数字过大可使用下划线输入，不影响输出
universe_age = 14_000_000_000
print(universe_age)

#可以同时给多个变量赋值,但注意变量与值的数量一定要一致
x, y, z = 1, 2, 3
msg1, msg2, msg3 = "peace", "and", "love"
p_and_l_count_message = f"{x} {y} {z},\n{msg1.title()} {msg2} {msg3}"

print(p_and_l_count_message)

#常量，Python无内置常量类型，需手动设置
#要将特定的变量视为常量，变量名全大写
MAX_CONNECTIONS = 5000



