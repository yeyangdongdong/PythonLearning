"""
Python入门习题第62练：计算两个日期天数差异

需求：编写一个程序，用于计算两个日期之间的天数差异。
"""
import datetime    # 导入 datetime 模块，用于处理日期和时间相关的任务

# 定义变量保存出生日期（字符串格式）
birthday = "1997-12-20"

# 使用 datetime.datetime.strptime() 将出生日期字符串转换为 datetime 对象
birthday_date = datetime.datetime.strptime(birthday, "%Y-%m-%d")
print(birthday_date, type(birthday_date))

# 获取当前日期和时间
current_datetime = datetime.datetime.now()
print(current_datetime, type(current_datetime))

# 计算当前日期与出生日期之间的时间差
minus_datetime = current_datetime - birthday_date
print(minus_datetime, type(minus_datetime))

# 打印天数差
print(minus_datetime.days)

# 打印估计的年龄值（以年为单位）
print(minus_datetime.days / 365)     # 粗略计算年龄