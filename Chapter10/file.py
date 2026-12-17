#在程序中添加处理文件与保存数据的代码，可以让使用该程序用户选择在何处输入何种数据

#在分析、处理文本文件前，需要先将信息读取至内存
#创建pi_digits.txt
from pathlib import Path
#读取文件内容，要将文件路径（文件或文件夹在系统中的准确位置）告知Python
#提供特定功能的模块被称作库(library)，故该模块被命名为pathlib

path = Path('pi_digits.txt')#指定路径
contents = path.read_text()#将文件内容读取至内存
print(contents)#显示内容







