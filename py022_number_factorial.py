"""
Python入门习题第22练：计算整数的阶乘

需求：定义一个名为 factorial 的函数，该函数用于计算并返回给定整数的阶乘值。

阶乘：一个正整数的阶乘是所有小于及等于该数的正整数的积，0 的阶乘为 1。

示例：5 的阶乘：1*2*3*4*5； 10 的阶乘：1*2*3*4*5*6*7*8*9*10。
"""
# 能够实现功能的代码块 ==> 定义函数
def factorial(number):
    """
    作用：计算并返回给定整数的阶乘值。

    参数：number(非负整数)

    返回值：给定整数的阶乘值
    """
    # 判断 number 是否小于 0 (负数没有阶乘)
    if number < 0:
        return f"{number} 没有阶乘！"   # 返回值并结束函数运行

    # 定义变量保存阶乘值
    result = 1

    # 遍历 1 至 number
    for i in range(1, number+1):
        # print(i)
        # 将当前数字累乘到阶乘值
        result *= i    # 等效于 result = result * i

    # 循环结束后，返回阶乘值
    return result


# 执行函数代码 ==> 调用函数
# 调用函数并接收返回值
print("5 的阶乘：", factorial(5))
print("10 的阶乘：", factorial(10))
print("-10 的阶乘：", factorial(-10))
