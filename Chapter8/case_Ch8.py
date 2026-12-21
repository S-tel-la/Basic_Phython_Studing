#case1
#编写简单函数
#附加要求：
# 1.编写一个名为 favorite_book() 的函数
# 2.使用title作为形参，让函数实现打印出最喜欢的书目的功能
# 3.调用这个函数，使用Alice in Wonderland作为实参

#example
def favorite_book(title):
    """打印一段话,显示我最喜欢的书目"""
    print(f"One of my favorite book is {title.title()}")

favorite_book("Alice in Wonderland")



#case2
#T恤制造商
#附加要求：
# 1.编写make_shirt()函数，包含尺码与T恤字样的形参，打印T恤尺码与字样
# 2.默认字样为“I love Python”
# 3.调用函数制作一件默认字样的大号T恤、一件印有其它字样whatever size的T恤

#example
def make_shirt(size, character='I love Python'):
    """说明T恤尺码与要印到T恤上的字样"""
    print(f"You ordered a {size} T-shirt printed with '{character}'.")

make_shirt('big')
make_shirt(size = 'middle', character = 'Nice')



#case3
#专辑收藏家
#附加要求：
# 1.编写make_album()函数，包含歌手名和专辑名、专辑中歌曲数量的形参
# 2.歌曲数为可选形参，返回字典
# 3.使用while循环，并让用户通过'quit'退出

#example
def make_album(singer, album_name, song_number=None):
    """创建并返回包含专辑信息的字典"""
    album_message = {'singer': singer, 'album': album_name}

    if song_number:
        album_message['song_number'] = song_number

    return album_message

effect = "This program only take effect "
effect += "after you enter the name of singer and album"

print("\nTell me something about the album")
print(effect)
print("(You can enter 'quit' to quit anytime)")

albums = {}
while True:
    s_name = input("The singer's name:")
    if s_name == 'quit':
        break

    a_name = input("The album's name:")
    if a_name == 'quit':
        break

    message = "How many songs in this album"
    message += "\n(click Enter to skip this question):"
    s_num = input(message)
    if s_num == 'quit':
        break

    if s_name:
        album = make_album(s_name, a_name, s_num)
    else:
        album = make_album(s_name,a_name)

    albums[a_name] = album

if albums:
    print(albums)



#case4
#消息发送与归档
#附加要求：
# 1.用列表储存一系列文本消息，将其传递给show_messages()函数
# 2.编写sent_messags()函数，将每条消息转移到另一列表
# 3.原列表不应被更改

#example

love_messages = ['Hello!', 'I can see you', 'I love you', 'Do you love me?']
sent_love_messages = []

def show_messages(messages):
    """显示列表中的每一条消息"""
    for message in messages:
        print(message)

def sent_messages(messages):
    """记录已发送消息"""
    while messages:
        sent_message = messages.pop()
        print(f"Message '{sent_message}' has been sent.")
        sent_love_messages.append(sent_message)

show_messages(love_messages)
sent_messages(love_messages[:])
print(love_messages)



#case5
#三明治主理人的华丽回归
#附加要求：
# 1.编写函数，总接受顾客名称与三明治种类
# 2.接受顾客在三明治中额外添加一系列食材
# extra: 可交互

#example

def make_sandwich(client, sandwich_type, *extra_add):
    """将三明治订单储存在字典中并将其返回"""
    sandwich_order = {}
    sandwich_order['client'] = client
    sandwich_order['type'] = sandwich_type
    sandwich_order['add'] = extra_add

    return sandwich_order

print("\nWelcome to Sandwich World!\nNow you can order your sandwich!")
print("Remember one can only order one sandwich!")
print("(Enter 'q' to quit)")

sandwiches = ['0 salad sandwich', '1 chicken sandwich', '2 beef sandwich', 
                '3 pork sandwich', '4 mutton sandwich' ]
sandwich_orders = {}

while True:
    client = input("\nWhat's your name:")
    if client == 'q':
        break

    type_question = f"We have {sandwiches}"
    type_question += "\nYou want which kind of sandwich?"
    type_question += "\nGive me the number"
    type_num = input(type_question)
    if type_num == 'q':
        break
    else:
        type_num = int(type_num)
        sandwich_type = sandwiches[type_num]

    extra_add = input("\nAny food you want to add on your sandwich?")
    if extra_add == 'q':
        break

    sandwich_orders[client] = make_sandwich(client, sandwich_type, extra_add)

if sandwich_orders:   
    print(sandwich_orders)



#case6
#非常简单！
#附加要求：建立打印三明治的print_sandwiches函数，储存在sandwich.py中，在这调用它

#example
from sandwich import print_sandwiches as ps

ps('salad sandwich', 'beef sandwich', 'chicken sandwich', 'pork sandwich')



















