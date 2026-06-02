"""
Python入门习题第14练：输入数字排序

需求：接收用户输入的三个数字，并按从小到大的顺序输出。
"""
# 输入三个数据并转换为浮点型 ==> float()
num1 = float(input("请输入第一个数："))
num2 = float(input("请输入第二个数："))
num3 = float(input("请输入第三个数："))

# # 方式一：通过条件语句进行排序
# # 比较 num1 和 num2
# if num1 > num2:
#     # 交换值
#     num1, num2 = num2, num1
#
# # 比较 num1 和 num3
# if num1 > num3:
#     # 交换值
#     num1, num3 = num3, num1
#
# # 比较 num2 和 num3
# if num2 > num3:
#     # 交换值
#     num2, num3 = num3, num2
#
# # 打印结果
# print("按照从小到大的顺序输出为：", num1, num2, num3)

# 方式二：使用内置函数 sorted 排序
sorted_numbers = sorted([num1, num2, num3])

# 打印结果
print("按照从小到大的顺序输出为：", sorted_numbers)