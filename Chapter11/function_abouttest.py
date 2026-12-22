#为确保函数和类按照我们所想那样运行，我们应当编写测试进行确认

#使用pip工具安装测试包pytest，在终端运行以下命令
#python -m pip install --upgrade pip
#python -m pip install pytest
#更新系统中安装的任何包：python -m pip install --upgrade package_name
#安装第三方包：python -m pip install package_name

#创建name_function.py储存以下函数
#def get_formatted_name(first, last):
#    """生成格式规范的姓名"""
#    full_name = f"{first} {last}"
#    return full_name

#在主程序中使用
from name_function import get_formatted_name

print("Enter 'q' at any time to quit.")
while True:
    first = input("\nPlease give me a first name: ")
    if first == 'q':
        break
    last = input("Please give me a last name: ")
    if last == 'q':
        break

    formatted_name = get_formatted_name(first, last)
    print(f"\tNeatly formatted name: {formatted_name}.")

#若想要修改函数，但不希望改变其原有功能
#可以在每次修改后都运行主程序进行测试

#但在大型项目中，每次都运行主程序太过冗余
#对此，可选用单元测试，核实函数的某个方面没有问题

#测试文件的名称很重要，必须以test_打头
#创建测试文件test_name_function.py储存以下代码
#from name_function import get_formatted_name
#
#def test_first_last_name():#测试的函数名应当足够具有描述性
#    """能够正确地处理像 Janis Joplin 这样的姓名吗？"""
#    formatted_name = get_formatted_name('janis', 'joplin')
#    assert formatted_name == 'janis joplin'  #断言
#断言就是声称满足特点条件



#直接运行测试文件将不会有任何输出
#在终端切换到测试文件所在文件夹，或在VS Code中打开测试文件所在文件夹并使用内嵌终端
#在终端输入：pytest
#第一行应为运行测试的系统的信息，第二行为测试所在目录
#第三行告知找到了几个测试
#第四行给出测试文件名称及是否通过测试(.或者..或更多.)、运行测试的进度[100%、50%等]

#更改原有函数，让其能够处理中间名，再次运行测试
#若测试未通过，关注红色FAILED部分，阅读并修改它指出的错误


#测试类
#类由多个函数构成
#在之前我们已经学习了如何编写单个函数的测试，现在可以对类编写测试了
#断言有多种，它类似于条件测试，你可以去搜索相关知识，在此仅列出少数常用断言
"""
assert a == b  断言两个值相等

assert a != b  断言两个值不等

assert a  断言a的布尔求值为 True

assert not a  断言a的布尔求值为 False

assert element in list  断言元素在列表中

assert element not in list  断言元素不在列表中
"""


#创建survey.py储存类
#在主程序确定类可以正常运行
from survey import AnonymousSurvey

question = "What language did you first learn to speak?"
language_survey = AnonymousSurvey(question)

language_survey.show_question()
print("Enter 'q' at any time to quit.\n")
while True:
    response = input("Language: ")
    if response == 'q':
        break
    language_survey.store_response(response)

print("\nThank you to everyone who participated in the survey!")
language_survey.show_results()

#若要对该类做出改进，如：
# 让每个用户都可输入多个答案；
# 编写一个方法，只列出不同的答案并指出每个答案出现了多少次；
# 或者再编写一个类，用于管理非匿名调查
#修改后可能无法保证原有功能不被改变，故需要分别对原有功能与新功能进行测试
#创建test_survey.py储存测试，运行


#夹具，帮助搭建测试环境，通过在函数(夹具)前使用装饰器@pytest.fixture创建
#可通过夹具创建供多个测试使用的资源，避免使用大量重复的代码



#你已经基本掌握了Python，接下来你可以使用Python自由探索自己感兴趣的方向了！




