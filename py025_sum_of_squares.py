"""
Python入门习题第25练：求前N个数字的平方和

需求：定义一个函数，该函数用于计算从 1² 到 N² 的所有整数的平方和。
"""
# 定义函数
def sum_of_squares(N):
    """
    作用：计算从 1² 到 N² 的所有整数的平方和。

    参数：N(上限整数)

    返回值：从 1² 到 N² 的所有整数的平方和
    """
    # 定义变量保存总和
    result = 0

    # 遍历 1 至 N
    for i in range(1, N+1):
        # 先计算平方，后累加到总和
        result += i ** 2    # result = result + i ** 2

    # 返回总和
    return result


# 调用函数并接收返回值
print("从 1² 到 3² 的和：", sum_of_squares(3))
print("从 1² 到 5² 的和：", sum_of_squares(5))