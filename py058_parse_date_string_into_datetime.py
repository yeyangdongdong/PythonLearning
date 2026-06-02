"""
Python入门习题第58练：解析日期字符串为日期时间对象

需求：编写一个程序，解析给定的日期字符串 "Aug 28 2025 12:00AM"，并打印出解析后的日期时间对象。
"""
from dateutil import parser    # 导入 dateutile 库中的 parser 模块，用于实现日期字符串的解析

# 给定的日期字符串
date_string = "Aug 28 2025 8:00AM"

# 使用 parser.parse() 将日期字符串解析为日期时间对象
parsed_date = parser.parse(date_string)

# 打印解析后的日期时间对象
print(parsed_date)
