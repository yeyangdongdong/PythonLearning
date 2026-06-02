"""
Python入门习题第29练：列表元素去重

需求：定义一个函数，该函数用于对列表进行去重处理，并返回一个新的列表，其中不包含任何重复的元素。

示例：原始列表：[10, 20, 30, 10, 20]，去重后：[10, 20, 30]
"""
# 定义函数
def remove_duplicates(list1):
    """
    作用：对列表元素去重。

    参数：list1(原始列表)

    返回值：去重后的列表
    """
    # # 定义列表保存不重复的元素
    # result = []
    #
    # # 遍历 list1
    # for i in list1:
    #     # 判断是否不存在于 result 中
    #     if i not in result:
    #         # 往 result 添加数据 i
    #         result.append(i)
    #
    # # 返回 result
    # return result

    # 快速去重 ==> set
    return list(set(list1))


# 给定列表
list1 = [10, 20, 30, 10, 20]

# 调用函数并接收返回值
print(f"对列表 {list1} 去重后的结果：{remove_duplicates(list1)}")