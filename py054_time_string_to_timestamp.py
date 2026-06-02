"""
Python入门习题第54练：时间字符串转时间戳

需求：给定一个表示时间的字符串，要求将其转换为以秒为单位的整数时间戳。
"""
import time    # 导入 time 模块，用于处理时间相关的任务

# # 时间字符串（格式1）
# a1 = "2025-4-10 23:40:00"
#
# # 使用 time.strptime() 将时间字符串转换为时间数组（struct_time）
# time_array = time.strptime(a1, "%Y-%m-%d %H:%M:%S")
# # print(time_array)
#
# # 使用 time.mktime() 将时间数组转换为时间戳（以秒为单位的整数）
# timestamp = int(time.mktime(time_array))
# print(timestamp)

# 时间字符串（格式2）
a2 = "2025/4/10 23:40:00"

# 使用 time.strptime() 将时间字符串转换为时间数组（struct_time）
time_array = time.strptime(a2, "%Y/%m/%d %H:%M:%S")
print(time_array)

# 使用 time.mktime() 将时间数组转换为时间戳（以秒为单位的整数）
timestamp = int(time.mktime(time_array))
print(timestamp)

# 使用 time.strftime() 将时间数组转换回时间字符串
time_string = time.strftime("%Y-%m-%d %H:%M:%S", time_array)
print(time_string)