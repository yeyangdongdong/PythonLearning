"""
Python入门习题第24练：打印区间内的所有素数

需求：定义一个函数，该函数用于打印指定范围内的所有素数。

素数：一个大于 1 的自然数，除了 1 和它自身外，不能被其他自然数整除的数。比如 3 是素数，4 不是素数。
"""
# 定义函数
def is_prime(number):
    """
    作用：判断一个数是否为素数。

    参数：number(要判断的数字)

    返回值：True(是) 或 False(否)
    """
    # 判断数字是否小于或等于 1
    if number <= 1:
        # 不是素数
        return False

    # 遍历 2 至 number-1
    for i in range(2, number):
        # 如果 number 能被 i 整除
        if number % i == 0:
            # 不是素数
            return False

    # 是素数
    return True

def print_primes(start, end):
    """
    作用：用于打印指定范围内的所有素数。

    参数：start(范围起始值)  end(范围结束值)

    返回值：无
    """
    # 遍历 start 至 end
    for i in range(start, end+1):
        # print(i)
        # 判断是否是素数 ==> 能够实现功能的代码块 ==> 定义函数
        # 如果 i 是素数，则打印
        if is_prime(i):
            print(f"{i} 是素数~")


# 调用函数
print_primes(50, 100)