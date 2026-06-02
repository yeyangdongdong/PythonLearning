"""
Python入门习题第40练：计算列表元素之积

需求：定义一个函数，该函数接收一个整数列表作为参数，并返回列表中所有元素的乘积。

示例：给定列表 [1, 2, 3]，调用函数后，返回 6（即计算 1 * 2 * 3）
"""
# 定义函数
def product_of_list(numbers):
    """
    作用：计算整数列表中所有元素的乘积。

    参数：numbers(整数列表)

    返回值：列表中所有元素的乘积
    """
    # 定义变量保存乘积
    product = 1

    # 遍历列表
    for number in numbers:
        # print(number)
        # 将当前元素累乘到乘积
        product *= number

    # 返回乘积
    return product


# 给定列表
li = [1, 2, 3, 4]
li2 = [8, 3, 5, 7, 9]

# 调用函数并接收返回值
print(f"列表 {li} 中所有元素的乘积为：{product_of_list(li)}")
print(f"列表 {li2} 中所有元素的乘积为：{product_of_list(li2)}")