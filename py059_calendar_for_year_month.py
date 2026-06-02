"""
Python入门习题第59练：打印指定年月日历

需求：编写一个程序，要求用户输入年份和月份，打印出该月份对应的日历。
"""
import calendar    # 导入 calendar 模块，用于处理日历相关的任务

# 提示用户输入年份，并将其转换为整型
year = int(input("请输入年份："))

# 提示用户输入月份，并将其转换为整型
month = int(input("请输入月份："))

# 使用 calendar.month() 生成并返回一个指定年份和月份的日历字符串
print(calendar.month(year, month))