#在程序中添加处理文件与保存数据的代码，可以让使用该程序用户选择在何处输入何种数据

#在分析、处理文本文件前，需要先将信息读取至内存
#在本程序所在目录下创建pi_digits.txt
from pathlib import Path
#读取文件内容，要将文件路径（文件或文件夹在系统中的准确位置）告知Python
#提供特定功能的模块被称作库(library)，故该模块被命名为pathlib

path = Path('Chapter10/pi_digits.txt')#使用相对路径
#绝对路径开始于根目录：
#path = Path('/home/eric/data_files/text_files/filename.txt')
#路径中用'/'而非Windows系统中的'\'，虽然Python会自动纠正，但最好习惯使用'/'
#指定路径，相对路径的选取取决于工作目录
#本程序的工作目录为Basic_Phython_Studing
contents = path.read_text()#将文件内容读取至内存
print(contents)#显示内容，可以看到字符串后有一个空行

contents = path.read_text().rstrip()#方法链式调用(many...)，删除字符串末尾空白
print(contents)


#访问文件各行
contents = path.read_text()

lines = contents.splitlines()
#.splitlines()返回一个列表，包含文件中所有的行，包括空格
for line in lines:
    print(line)

#使用文件的内容
pi_string = ''
for line in lines:
    pi_string += line

print(len(pi_string))#查看长度
print(pi_string)
#可以看到字符串包含左侧空格
pi_string = ''
for line in lines:
    pi_string += line.lstrip()

print(pi_string)
print(len(pi_string))


#对数据不多的文本文件来说，可以直接要求显示全部数据
#但对数据达百万位的大型文件来说，最好不要花太多时间显示所有数据
print(f"{pi_string[:3]}...")
#由于.splitlines()返回的是列表，所以可以用列表[行数:行数]来选择显示范围

#提供if语句查找数据
birthday = input("Enter your birthday, in the form mmddyy: ")
if birthday in pi_string:
    print("Your birthday appears in the first 38 digits of pi!")
else:
    print("Your birthday does not appear in the first 38 digits of pi.")


#导入文件、查看文件、查找文件后，可以开始写入文件
path = Path('Chapter10/programming.txt')

contents = "I love programming.\n"
contents += "I love creating new games.\n"
contents += "I also love working with data.\n"
#Python 只能将字符串写入文本文件，若要记录数值，需使用str()

path.write_text(contents)
#.write_text()会在路径文件不存在时创建它



#异常，一种Python察觉程序执行错误时创建的特殊对象，用于管理程序执行期间发生的错误
#如果后续代码中没有处理该异常，程序将停止并进行traceback报错
#譬如在上一程序中，若直接运行path = Path('Chapter10/programming.txt')将报错
#但由于后续有path.write_text(contents)对不存在该路径的文件进行创建
#异常被解决，程序进行运行并且没有报错信息

#有时报错信息会暴露程序信息，如文件名、部分代码等
#为防止这类现象发生，有try-except代码块
#它可以在程序出现异常后返回设定好的文本，并让程序继续运行

#将数除以0的异常
try:
    print(5/0)#可能报错的代码
except ZeroDivisionError:#可能发生的错误类型
    print("You can't divide by zero!")#代替traceback的报错信息



print("Give me two numbers, and I'll divide them.")
print("Enter 'q' to quit.")

while True:
    first_number = input("\nFirst number: ")
    if first_number == 'q':
        break
    second_number = input("Second number: ")
    if second_number == 'q':
        break
    try:
        answer = int(first_number) / int(second_number)
    except ZeroDivisionError:
        print("You can't divide by 0!")
    else:
        print(answer)

#文件未找到的异常
from pathlib import Path

path = Path('alice.txt')
try:
    contents = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print(f"Sorry, the file {path} does not exist.")


#分析文本
path = Path('alice.txt')
try:
    contents = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print(f"Sorry, the file {path} does not exist.")
else:
    #计算文件大致包含多少个单词
    words = contents.split()
    num_words = len(words)
    print(f"The file {path} has about {num_words} words.")

#当需要计算大量文件的单词时，推荐使用函数
from pathlib import Path
#编写函数前先引用之后要使用的模块(养成好习惯~)

def count_words(path):
    """计算一个文件大致包含多少个单词"""
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print(f"Sorry, the file {path} does not exist.")
    else:
        words = contents.split()
        num_words = len(words)
        print(f"The file {path} has about {num_words} words.")

path = Path('Chapter10/alice.txt')
count_words(path)

#多文件处理用for循环+函数最高效
filenames = ['alice.txt', 'siddhartha.txt', 'moby_dick.txt', 
          'little_women.txt']
for filename in filenames:
    path = Path(filename)
    count_words(path)


#如果不想让用户看到任何信息、又想让程序继续运行，可以使用pass语句
print("There will be an exception.")

path = Path('alice.txt')
try:
    contents = path.read_text(encoding='utf-8')
except FileNotFoundError:
    pass
else:
    #统计文件中有多少个'the'
    words = contents.split()
    num_words = words.count('the')
    print(f"The file {path} has about {num_words} 'the'.")

print("Have you seen an error report?")


#存储数据
#推荐使用模块json储存数据，它可以将Python数据结构转换为JSON格式的字符串

from pathlib import Path
import json

numbers = [2, 3, 5, 7, 11, 13]

path = Path('numbers.json')
contents = json.dumps(numbers)#将Python转换为JSON
path.write_text(contents)#写入

contents = path.read_text()#读取
numbers = json.loads(contents)#将JSON转换为Python
print(numbers)#显示在终端


#如果不使用json保存某些信息，那么它们将会在程序停止运行时丢失
#若要设计具有‘记忆性’的程序，就需要将数据储存
path = Path('username.json')

if path.exists():#查看是否有输入信息，若有，那么该路径应当存在
    contents = path.read_text()
    username = json.loads(contents)
    print(f"Welcome back, {username}!")
else:
    username = input("What is your name? ")
    contents = json.dumps(username)
    path.write_text(contents)
    print(f"We'll remember you when you come back, {username}!")



#重构
#在代码能够正常、正确运行的前提下，将其划分为一系列完成具体工作的函数
#简而言之，将代码细分简化，将一大段拆分为几小段

from pathlib import Path
import json

#重构前
#代码功能：先查找是否录入过用户，若是，则问候；若否，则提示用户录入，然后问候。
def greet_user():
    """问候用户，并指出其名字"""
    path = Path('username.json')
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        print(f"Welcome back, {username}!")
    else:
        username = input("What is your name? ")
        contents = json.dumps(username)
        path.write_text(contents)
        print(f"We'll remember you when you come back, {username}!")

greet_user()


#重构后
#将查找用户录入、提示用户录入与问候分为三部分
def get_stored_username(path):
    """如果存储了用户名，就获取它"""
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        return username
    else:
        return None

def get_new_username(path):
    """提示用户输入用户名"""
    username = input("What is your name? ")
    contents = json.dumps(username)
    path.write_text(contents)
    return username

def greet_user():
    """问候用户，并指出其名字"""
    path = Path('username.json')
    username = get_stored_username(path)
    if username:
        print(f"Welcome back, {username}!")
    else:
        username = get_new_username(path)
        print(f"We'll remember you when you come back, {username}!")

greet_user()























