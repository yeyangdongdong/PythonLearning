"""
Python入门习题第9练：对简单列表元素排序

需求：给定一个简单列表，对其元素进行排序。
"""
# 原始列表
list1 = [20, 50, 10, 40, 30]

# # 对列表进行排序(原地排序)
# # sort(key=None, reverse=False)
# # key(可选)：接收一个函数作为参数。该函数会在每个元素上调用，其返回值将作为排序的依据。如果未提供，则直接比较元素本身。
# # reverse(可选)：接收一个布尔值。如果设置为True，则列表将以降序排列；如果设置为False或未提供，则列表将以升序排列。
# # list1.sort()             # 升序排列
# list1.sort(reverse=True)   # 降序排列
#
# # 打印排序后的列表
# print("list1：", list1)

# 对列表进行排序(不改变原列表顺序)
# sorted(iterable, key=None, reverse=False)
# iterable：想要排序的可迭代对象
# key(可选)：接收一个函数作为参数。该函数会在每个元素上调用，其返回值将作为排序的依据。如果未提供，则直接比较元素本身。
# reverse(可选)：接收一个布尔值。如果设置为True，则列表将以降序排列；如果设置为False或未提供，则列表将以升序排列。
# list2 = sorted(list1)              # 升序排列
list2 = sorted(list1, reverse=True)  # 降序排列

# 打印排序后的列表
print("list1：", list1)
print("list2：", list2)



