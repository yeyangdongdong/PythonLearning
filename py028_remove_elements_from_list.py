"""
Python入门习题第28练：移除列表中的多个元素

需求：定义一个函数，该函数用于从第一个列表 list1 中移除所有存在于第二个列表 list2 中的元素。

示例：原始列表：[3, 5, 7, 9, 11, 13]，移除元素列表：[7, 11]，移除后：[3, 5, 9, 13]
"""
# 定义函数
def remove_elements(list1, list2):
    """
    作用：从第一个列表 list1 中移除所有存在于第二个列表 list2 中的元素。

    参数：list1(原始列表)  list2(包含要移除的元素的列表)

    返回值：移除指定元素后的列表
    """
    # # 遍历 list2
    # for i in list2:
    #     # 判断 i 是否存在于 list1
    #     if i in list1:
    #         # 从 list1 中移除元素 i
    #         list1.remove(i)
    #
    # # 返回 list1
    # return list1

    # 列表推导式：[表达式 for 变量 in 可迭代对象 if 条件]
    return [i for i in list1 if i not in list2]


# 给定列表
list1 = [3, 5, 7, 9, 11, 13]
list2 = [7, 11]

# 调用函数并接收返回值
print(f"从列表 {list1} 中移除元素 {list2}，结果为：{remove_elements(list1, list2)}")