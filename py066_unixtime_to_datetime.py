"""
Python入门习题第66练：Unix时间戳转日期时间字符串

需求：编写一个程序，给定一个 Unix 时间戳（例如：1620747224），
请将其转换为对应的日期和时间字符串，格式为 "YYYY-MM-DD HH:MM:SS"。
"""
import datetime

# 给定 Unix 时间戳（从 1970 年 1 月 1 日 00:00:00 UTC 开始计算的秒数）
unix_time = 1720747224

# 使用 datetime.datetime.fromtimestamp() 将 Unix 时间戳转换为 datetime 对象
datetime_object = datetime.datetime.fromtimestamp(unix_time)
print(datetime_object, type(datetime_object))

# 将 datetime 对象转换为指定格式的日期时间字符串
datetime_str = datetime_object.strftime("%Y-%m-%d %H:%M:%S")
print(datetime_str, type(datetime_str))