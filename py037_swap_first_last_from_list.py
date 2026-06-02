"""
Python入门习题第37练：交换列表首尾元素

需求：定义一个函数，该函数接收一个列表 newList 作为参数。函数的功能是交换该列表的第一个元素和最后一个元素，并返回交换后的列表。

示例：给定列表 newList = [1, 2, 3]，调用函数后，应打印出 [3, 2, 1]
"""
# 定义函数
def swap_first_last(newList):
    """
    作用：交换列表的第一个元素和最后一个元素，并返回交换后的列表。

    参数：newList(要交换元素的列表)

    返回值：交换后的列表
    """
    # 判断列表是否为空或仅包含一个元素（这种情况下无需交换）
    if len(newList) <= 1:
        # 返回列表并结束函数运行
        return newList

    # 利用Python的元组解包特性来交换第一个元素和最后一个元素
    newList[0], newList[-1] = newList[-1], newList[0]

    # 返回交换后的列表
    return newList


# 给定列表
li = [1, 2, 3]
li2 = ['a', 'b', 'c', 'd', 'e']
li3 = [1]

# 调用函数并接收返回值
print(f"交换列表 {li} 首尾元素后：{swap_first_last(li)}")
print(f"交换列表 {li2} 首尾元素后：{swap_first_last(li2)}")
print(f"交换列表 {li3} 首尾元素后：{swap_first_last(li3)}")