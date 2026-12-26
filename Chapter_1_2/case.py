#case1
#打印一条简单的消息
#附加要求：
# 1.将信息赋给变量
# 2.将变量的值改为一条新信息，再次打印

# example
dinner_message = "your mother called you home for dinner!"
print(dinner_message.capitalize())

dinner_message = "Where is the meat "
dinner_message += "I asked you to take out and defrost?"
print(dinner_message)



#case2
#打印个性化消息或名人名言
#附加要求：
# 1.人名与句子分别由变量储存,将要显示的消息赋给message
# 2.变量储存的人名前或后需要有空白，但该空白不得在输出中出现
# 3.至少各使用一次\n \t，句子要使用双引号括起
# 4.将值'python_notes.txt'赋给变量filename，用来显示信息存储位置
# 5.使用removesuffix()，令文件扩展名不被打印

#example
name = "   Walski Showder"
sentence = "This is a sentence, it's not a sentence, so it's a sentence."
file_name = "python_notes.txt"
message = f'\n{name.lstrip()} once said, "{sentence}"'
message += f'\tLocated in {file_name.removesuffix(".txt")}\n'

print(message)



#test3
#在 Python 终端会话中执行命令 import this
import this
