#test1
#建立两个列表并定制个性化消息
#附加要求：
# 1.列表一个用于储存你朋友的名字，一个用于储存通勤方式
# 2.为每人打印一条问候消息
# 3.打印何人喜欢何种通勤方式，并询问是否正确

#example
friends_name = ['Molly','Tom','Sara','David']
traffic = ['car','bus','bicycle','airplane']

print(f"Hello, {friends_name[0]}\nYou like to commute by {traffic[0]}, right?")
print(f"Hello, {friends_name[1]}\nYou like to commute by {traffic[1]}, right?")
print(f"Hello, {friends_name[2]}\nYou like to commute by {traffic[2]}, right?")
print(f"Hello, {friends_name[3]}\nYou like to commute by {traffic[3]}, right?")



#test2
#晚餐邀请
#附加要求：
# 1.创建一个至少三位嘉宾的列表，并编辑定制化邀约
# 2.得知有一名嘉宾无法到来，请打印出何人无法赴约
# 3.邀请一名新嘉宾，向新嘉宾发送邀请
# 4.你预约的餐厅为你换了一个更大的包间，打印出该消息。你需要再邀请三名嘉宾
# 5.新邀请的嘉宾分别被添加在名单开头、结尾、中间，给新嘉宾发送邀请
# 6.包间被天外陨石击破，恰巧占据了餐桌的大部分位置，你现在只能邀请两名嘉宾
# 7.使用pop()删除嘉宾并发送道歉消息，向剩下的两位嘉宾确定晚餐照常进行

#example
dinner_invite = ['Alpha','Beta','Gamma']

print(f"\nHello, {dinner_invite[0]}\nI'd like to invite you to have dinner.")
print(f"Hello, {dinner_invite[1]}\nI'd like to invite you to have dinner.")
print(f"Hello, {dinner_invite[2]}\nI'd like to invite you to have dinner.")

print(f"\n{dinner_invite[2]} won't be able to keep the appointment.")

dinner_invite[2] = 'Delta'
print(f"\nHello, {dinner_invite[2]}\nI'd like to invite you to have dinner.")

print("\nThe cafeteria gives me a bigger box.")

dinner_invite.insert(0,'Epsilon')
dinner_invite.insert(2,'Zeta')
dinner_invite.append('Eta')

print(f"\nHello, {dinner_invite[0]}\nI'd like to invite you to have dinner.")
print(f"Hello, {dinner_invite[2]}\nI'd like to invite you to have dinner.")
print(f"Hello, {dinner_invite[-1]}\nI'd like to invite you to have dinner.")

message = "\nPart of the table was occupied by meteorite,"
message += " so I can only invite 2 people."
print(message)

print(f"\n{dinner_invite.pop()}, I'm so sorry that I can not invite you.")
print(f"{dinner_invite.pop()}, I'm so sorry that I can not invite you.")
print(f"{dinner_invite.pop()}, I'm so sorry that I can not invite you.")
print(f"{dinner_invite.pop()}, I'm so sorry that I can not invite you.")

print(f"\n{dinner_invite[0]}, I will wait for your arrival.")
print(f"{dinner_invite[1]}, I will wait for your arrival.")

del dinner_invite[1]
del dinner_invite[0]

print(dinner_invite)



#test3
#旅游地点
#附加要求：
# 1.将喜欢的旅游地点储存在列表中，确保元素是乱序的，打印该列表
# 2.在不改变列表的前提下，分别按字母顺序、字母反序打印列表元素
# 3.修改列表元素顺序，反序后再反序，分别打印
# 4.修改列表，分别按字母排序和字母反序，并打印
# 5.使用len()打印一条消息，说明你想去的旅游地点有几个

#example
travel_place = ['Paris','London','Tokyo','New York City','Rome']
print(travel_place)

print(sorted(travel_place))
print(sorted(travel_place,reverse=True))

travel_place.reverse()
print(travel_place)

travel_place.reverse()
print(travel_place)

travel_place.sort()
print(travel_place)

travel_place.sort(reverse=True)
print(travel_place)

print(f"I have {len(travel_place)} places I want to travel to.")