"""
Python入门习题第34练：

需求：定义一个函数，该函数用于计算斐波那契数列中的第 n 项。

斐波那契数列：数列的前两项均为 1，从第三项开始，每一项都是其前两项的和。如：1、1、2、3、5、8、13、21、34、...
"""
# 定义函数
def fibonacci(n):
    """
    作用：计算斐波那契数列中的第 n 项。

    参数：n(项数)

    返回值：斐波那契数列中的第 n 项
    """
    # 判断 n 的值
    if n <= 0:
        print("项数必须是一个正整数！")
        return       # 结束函数运行
    elif n == 1 or n == 2:
        # 前两项均为 1
        return 1
    else:
        # 前两项的和
        # 使用递归计算，但注意：对于大 n 值，递归可能导致性能问题
        return fibonacci(n-1) + fibonacci(n-2)


# 调用函数并接收返回值
print(f"斐波那契数列中的第 3 项是：{fibonacci(3)}")
print(f"斐波那契数列中的第 5 项是：{fibonacci(5)}")
print(f"斐波那契数列中的第 7 项是：{fibonacci(7)}")

# fibonacci(4) + fibonacci(3)
# fibonacci(3) + fibonacci(2) + fibonacci(2) + fibonacci(1)
# fibonacci(2) + fibonacci(1) + fibonacci(2) + fibonacci(2) + fibonacci(1)
# 1 + 1 + 1 + 1 + 1
# 5


# fibonacci(6) + fibonacci(5)
# fibonacci(5) + fibonacci(4) + fibonacci(4) + fibonacci(3)
# fibonacci(4) + fibonacci(3) + fibonacci(3) + fibonacci(2) + fibonacci(3) + fibonacci(2) + fibonacci(2) + fibonacci(1)
# fibonacci(3) + fibonacci(2) + fibonacci(2) + fibonacci(1) + fibonacci(2) + fibonacci(1) + fibonacci(2) + fibonacci(2) + fibonacci(1) + fibonacci(2) + fibonacci(2) + fibonacci(1)
# fibonacci(2) + fibonacci(1) + fibonacci(2) + fibonacci(2) + fibonacci(1) + fibonacci(2) + fibonacci(1) + fibonacci(2) + fibonacci(2) + fibonacci(1) + fibonacci(2) + fibonacci(2) + fibonacci(1)
# 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1