"""
Python入门习题第61练：获取当前日期时间

需求：编写一个程序，用于获取并显示当前的日期和时间。
"""
import datetime    # 导入 datetime 模块，用于处理日期和时间相关的任务

# 使用 datetime.datetime.now() 获取当前本地日期时间，包含年、月、日、时、分、秒和微妙
current_datetime = datetime.datetime.now()

# 打印当前本地日期时间及其类型
print(current_datetime, type(current_datetime))

# 使用 strftime() 将日期时间对象转换为指定格式的字符串并输出
time_str = current_datetime.strftime("%Y/%m/%d %H:%M:%S")
print(time_str)

# 分别打印年、月、日、时、分、秒
print("年：", current_datetime.year)
print("月：", current_datetime.month)
print("日：", current_datetime.day)
print("时：", current_datetime.hour)
print("分：", current_datetime.minute)
print("秒：", current_datetime.second)