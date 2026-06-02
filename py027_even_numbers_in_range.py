"""
Python入门习题第27练：求范围内所有的偶数

需求：定义一个函数，该函数用于返回指定范围内所有偶数的列表。
"""
# 定义函数
def get_even_numbers(start, end):
    """
    作用：返回指定范围内所有偶数的列表。

    参数：start(范围起始值)  end(范围结束值)

    返回值：指定范围内所有偶数的列表
    """
    # # 定义列表保存所有偶数
    # even_numbers = []
    #
    # # 遍历 start 至 end
    # for i in range(start, end+1):
    #     # 判断是否是偶数
    #     if i % 2 == 0:
    #         # 添加到列表末尾
    #         even_numbers.append(i)
    #
    # # 返回列表
    # return even_numbers

    # 列表推导式：[表达式 for 变量 in 可迭代对象 if 条件]
    return [i for i in range(start, end+1) if i % 2 == 0]


# 调用函数并接收返回值
print("1 - 16 之间的所有偶数：", get_even_numbers(1, 16))
print("20 - 34 之间的所有偶数：", get_even_numbers(20, 34))