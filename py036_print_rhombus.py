"""
Python入门习题第36练：打印菱形

需求：定义一个函数，该函数接收一个正整数参数 rows，其功能是打印出一个由星号 * 构成的、具有 rows 指定行数的菱形图案。

 *
***
 *

  *
 ***
*****
 ***
  *
"""
# 定义函数
def print_rhombus(rows):
    """
    作用：打印一个由星号 * 构成的菱形图案。

    参数：rows(菱形的总行数，必须为奇数)

    返回值：无
    """
    # 判断 rows 是否为偶数
    if rows % 2 == 0:
        print("行数必须是奇数！")
        return    # 结束函数运行

    # 打印上半部分（不包括中间行）
    for i in range(1, rows, 2):
        # 总宽度：前导空格数量 * 2 + 星号数量
        # 前导空格
        spaces = " " * ((rows - i) // 2)
        # 星号
        stars = "*" * i
        # 打印当前行
        print(spaces + stars)

    # 打印下半部分（包括中间行）
    for i in range(rows, 0, -2):
        # 前导空格
        spaces = " " * ((rows - i) // 2)
        # 星号
        stars = "*" * i
        # 打印当前行
        print(spaces + stars)



# 调用函数
print_rhombus(3)
print_rhombus(5)
print_rhombus(8)
print_rhombus(9)
