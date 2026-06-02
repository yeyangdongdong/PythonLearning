"""
Python入门习题第90练：验证日期字符串

需求：定义一个函数，用于验证给定的日期字符串是否符合 YYYY-MM-DD 的格式。
"""
import re    # 导入 re 模块，用于正则表达式相关操作


# 定义函数
def date_is_right(date):
    """
    作用：验证日期字符串是否符合 YYYY-MM-DD 格式。

    参数：date(待验证的日期字符串)

    返回值：True(符合) 或 False(不符合)
    """
    # 使用正则表达式匹配日期字符串
    return re.match(r"\d{4}-\d{2}-\d{2}", date) is not None


# 给定日期字符串
date1 = "2025-02-07"
date2 = "202-05-20"
date3 = "2021/05-20"
date4 = "20210520"
date5 = "202a-05-20"

# 调用函数并接收返回值
print(date1, date_is_right(date1))
print(date2, date_is_right(date2))
print(date3, date_is_right(date3))
print(date4, date_is_right(date4))
print(date5, date_is_right(date5))
