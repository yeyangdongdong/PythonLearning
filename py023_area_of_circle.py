"""
Python入门习题第23练：计算圆的面积

需求：定义一个函数，该函数用于计算并返回给定半径的圆的面积(要求结果保留两位小数)。
"""
import math        # 导入 math 模块，用于获取圆周率 Π

# print(math.pi)   # 精度比3.14更高

# 定义函数
def area_of_circle(r):
    """
    作用：计算并返回给定半径的圆的面积(要求结果保留两位小数)。

    参数：r(圆的半径)

    返回值：圆的面积，保留两位小数
    """
    # 计算圆的面积：Πr²
    # # area = math.pi * r * r
    # area = math.pi * r ** 2
    # # 保留 2 位小数：round(浮点数, 小数点后要保留的位数)
    # area = round(area, 2)
    area = round(math.pi * r ** 2, 2)
    # 返回面积
    return area


# 调用函数并接收返回值
print("半径为 2 的圆的面积：", area_of_circle(2))
print("半径为 4 的圆的面积：", area_of_circle(4))
print("半径为 3.5 的圆的面积：", area_of_circle(3.5))