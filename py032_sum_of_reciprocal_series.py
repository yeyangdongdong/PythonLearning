"""
Python入门习题第32练：计算倒数序列和

需求：定义一个函数，该函数用于根据传入的整数 n 返回对应的倒数序列和：若 n 为偶数，则计算和 1/2 + 1/4 + ... + 1/n；若 n 为奇数，则计算和 1/1 + 1/3 + ... + 1/n。
"""
# 定义函数
def sum_of_reciprocal_series(n):
    """
    作用：根据传入的整数 n 返回对应的倒数序列和。

    参数：n(正整数)

    返回值：对应的倒数序列和 或 None
    """
    # 判断 n 是否为正整数
    if n <= 0:
        print("必须是一个正整数！")
        return None   # 结束函数运行
    # 定义变量保存总和
    result = 0

    # 判断是否是偶数
    if n % 2 == 0:
        # 偶数
        # 遍历 2 至 n，步长为 2
        for i in range(2, n+1, 2):
            # print(1 / i)
            # 将当前数字倒数累加到总和
            result += 1 / i
    else:
        # 奇数
        # 遍历 1 至 n，步长为 2
        for i in range(1, n+1, 2):
            # print(1 / i)
            # 将当前数字倒数累加到总和
            result += 1 / i

    # 返回总和
    return result

# 调用函数并接收返回值
print("4 对应的倒数序列和：", sum_of_reciprocal_series(4))
print("5 对应的倒数序列和：", sum_of_reciprocal_series(5))
print("-1 对应的倒数序列和：", sum_of_reciprocal_series(-1))