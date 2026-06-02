"""
Python入门习题第30练：变量互换

需求：定义一个函数，该函数用于实现两个变量值的互换操作。
"""
# 定义函数
def swap_values(var1, var2):
    """
    作用：互换两个变量的值

    参数：var1(变量1)  var2(变量2)

    返回值：一个包含互换后值的元素
    """
    return var2, var1


# 给定两个变量
name1 = "bingbing"
name2 = "susu"

# 调用函数并接收返回值
name1, name2 = swap_values(name1, name2)

# 打印结果
print(f"name1：{name1}，name2：{name2}")
