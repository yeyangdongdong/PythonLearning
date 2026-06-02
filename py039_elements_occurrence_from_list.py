"""
Python入门习题第39练：统计列表中元素出现次数

需求：定义一个函数，该函数用于统计指定元素在指定列表中出现的次数。
"""
# 定义函数
def count_occurrence(lst, element):
    """
    作用：统计指定元素在指定列表中出现的次数。

    参数：lst(要统计的列表)  element(要统计出现次数的元素)

    返回值：指定元素在列表中出现的次数
    """
    # 定义变量保存元素出现的次数
    count = 0

    # 遍历列表
    for i in lst:
        # 判断当前元素是否是指定元素
        if i == element:
            # 累加到次数
            count += 1

    # 返回次数
    return count


# 给定列表
li = [1, 2, 3, 4, 2, 2, 5, 2, 6]

# 调用函数
print(f"元素 2 在列表中出现的次数：{count_occurrence(li, 2)}")
print(f"元素 8 在列表中出现的次数：{count_occurrence(li, 8)}")

# 列表.count(元素)
print(li.count(2))
print(li.count(8))