print("Hello Python world!")
#将括号内的内容打印至终端,文本信息需要添加引号，单双引号皆可，但推荐双引号
#使用引号引起的被称作字符串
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
#若只需删除一侧空格，使用rstrip()、lstrip()进行右侧、左侧空格删除

