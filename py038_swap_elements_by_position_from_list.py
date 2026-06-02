"""
Python入门习题第38练：交换列表指定位置元素

需求：定义一个函数，该函数用于将指定列表中指定索引位置的两个元素对调。

示例：给定列表 [23, 65, 19, 90]，以及索引位置 1 和 3，调用函数后，打印 [23, 90, 19, 65]
"""
# 定义函数
def swap_elements_by_position(lst, pos1, pos2):
    """
    作用：将列表中指定索引位置的两个元素对调。

    参数：lst(要进行元素交换的列表)  pos1(索引位置1)  pos2(索引位置2)

    返回值：元素交换后的列表
    """
    # 判断索引是否有效
    if not (0 <= pos1 < len(lst)) or not (0 <= pos2 < len(lst)):
        print("提供的索引超出了列表的范围。")
        return lst    # 结束函数运行

    # 利用Python的元组解包特性来交换指定索引位置的元素
    lst[pos1], lst[pos2] = lst[pos2], lst[pos1]

    # 返回已修改的列表（实际上返回的就是原列表，因为它已被原地修改）
    return lst


# 给定列表
li = [10, 20, 30, 40, 50]
li2 = [23, 65, 19, 90]

# 调用函数并接收返回值
print("交换后的列表：", swap_elements_by_position(li, 2, 4))
print("交换后的列表：", swap_elements_by_position(li2, 1, 3))
print("交换后的列表：", swap_elements_by_position(li2, 2, 5))