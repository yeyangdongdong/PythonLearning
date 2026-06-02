"""
Python入门习题第48练：随机生成

需求：编写一个程序，使用 random 模块来生成各种随机数。
"""
import random    # 导入 random 模块，用于生成随机数

# random.random()：生成一个介于 0.0 和 1.0(不包含) 之间的随机小数
# random_number = random.random()
# print(random_number)

# random.randint(a, b)：生成一个介于 a 和 b 之间的随机整数（包括  a 和 b）
# 生成 0 - 9 之间的随机数
# random_number2 = random.randint(0, 9)
# print(random_number2)

# random.choice(sequence)：从给定序列中随机选择一个元素
# list1 = [1, 2, 3, 4, 5]
# list1 = ["剪刀", "石头", "布"]
# random_element = random.choice(list1)
# print(random_element)

# random.shuffle(list)：将给定列表中的元素进行随机排序
# list1 = [1, 2, 3, 4, 5]
# list1 = ["剪刀", "石头", "布"]
# random.shuffle(list1)
# print(list1)