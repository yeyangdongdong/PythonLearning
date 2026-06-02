"""
Python入门习题第26练：计算列表数字的和

需求：定义一个函数，该函数用于计算并返回给定数字列表中所有数字的总和。
"""
# 定义函数
def sum_of_list(number_list):
    """
    作用：计算并返回给定数字列表中所有数字的总和。

    参数：number_list(数字列表)

    返回值：数字列表的总和
    """
    # 定义变量保存总和
    result = 0

    # 遍历列表
    for number in number_list:
        # print(number)
        # 将当前元素累加到总和
        result += number

    # 返回总和
    return result

# 给定数字列表
list1 = [1, 2, 3, 4]
list2 = [20, 4, 8, 21, 15, 25]

# 调用函数并接收返回值
print(f"列表 {list1} 数字总和是：{sum_of_list(list1)}")
print(f"列表 {list2} 数字总和是：{sum_of_list(list2)}")

# sum(序列)：对序列进行求和计算
print(f"列表 {list1} 数字总和是：{sum(list1)}")
print(f"列表 {list2} 数字总和是：{sum(list2)}")