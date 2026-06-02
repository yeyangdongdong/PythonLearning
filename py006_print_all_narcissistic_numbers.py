"""
Python入门习题第6练：打印所有水仙花数

需求：编写一个程序，该程序用于找出并打印所有的水仙花数。
"""
# 遍历所有的三位数（遍历 100 至 999）
for num in range(100, 1000):
    # 获取百位、十位、个位数字
    i = num // 100
    j = num // 10 % 10
    k = num % 10
    # 计算各位数字的立方和
    sum_of_cubes = i ** 3 + j ** 3 + k ** 3
    # 判断是否等于原数
    if sum_of_cubes == num:
        print(num)




