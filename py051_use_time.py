"""
Python入门习题第51练：时间处理

需求：编写一个程序，使用 time 模块来实现时间处理功能。
"""
import time    # 导入 time 模块，用于处理时间相关的任务

# 1. time.time()：获取当前时间的时间戳，即自纪元（1970-01-01 00:00:00）以来的秒数
# current_timestamp = time.time()
# print(current_timestamp)

# 2. time.ctime()：将时间戳转换为本地时间的字符串表示。没有指定参数，则默认使用当前时间戳。
# current_time_str = time.ctime()          # 获取当前时间戳的本地时间字符串
# print(current_time_str)

# specified_time_str = time.ctime(1717102524)  # 获取指定时间戳的本地时间字符串
# print(specified_time_str)

# 3. time.localtime()：将时间戳转换为本地时间的 struct_time 对象（年、月、日、时、分、秒等）。没有指定参数，则默认使用当前时间。
# current_local_time = time.localtime()   # 获取当前时间戳的 struct_time 对象
# print(current_local_time)

# specified_local_time = time.localtime(1717102524)   # 获取指定时间戳的 struct_time 对象
# print(specified_local_time)

# 4. time.gmtime()：将时间戳转换为 UTC 时间的 struct_time 对象。没有指定参数，则默认使用当前时间。
# current_utc_time = time.gmtime()    # 获取当前时间戳的 struct_time 对象（UTC时间）
# print(current_utc_time)

# specified_utc_time = time.gmtime(1717102524)    # 获取指定时间戳的 struct_time 对象（UTC时间）
# print(specified_utc_time)

# 5. time.asctime()：将 struct_time 对象转换为特定格式的字符串表示（格式为：星期 月份 日 时:分:秒 年）
# local_formatted_time_string = time.asctime(time.localtime())    # 将当前本地时间的 struct_time 对象转换为字符串表示
# print(local_formatted_time_string)

# utc_formatted_time_string = time.asctime(time.gmtime())    # 将当前本地时间的 struct_time 对象转换为字符串表示
# print(utc_formatted_time_string)     # 将当前 UTC 时间的 struct_time 对象转换为字符串表示