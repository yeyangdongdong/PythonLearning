"""
Python入门习题第31练：计算字典值总和

需求：定义一个函数，该函数接收一个字典作为参数，并返回该字典中所有值的总和。
"""
# 定义函数
def sum_of_dict_values(dict1):
    """
    作用：计算并返回字典中所有值的总和。

    参数：dict1(要计算值总和的字典)

    返回值：字典中所有值的总和
    """
    # 定义变量保存总和
    result = 0

    # 获取字典中的所有值
    # print(dict1.values())

    # 遍历字典中的每一个值
    for value in dict1.values():
        # print(value)
        # 将当前值累加到总和上
        result += value

    # 返回总和
    return result


# 给定字典
example_dict = {"a": 100, "b": 200, "c": 300, "d": 400}

# 调用函数并接收返回值
print("字典中所有值的总和为：", sum_of_dict_values(example_dict))
