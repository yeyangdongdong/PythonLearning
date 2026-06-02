"""
Python入门习题第64练：日期减法练习

需求：定义一个函数，该函数接收两个参数：一个遵循 "YYYY-MM-DD" 格式的日期字符串 pdate，以及一个整数 days。
该函数的任务是计算出从给定日期向前回溯 days 天后的新日期。
"""
import datetime    # 导入 datetime 模块，用于处理日期和时间相关的任务


# 定义函数
def calculate_previous_date(pdate, days):
    """
    作用：计算从给定日期向前回溯指定天数后的新日期。

    参数：pdate(日期字符串)、days(要回溯的天数)

    返回值：计算得到的新日期的字符串表示，格式为 "YYYY-MM-DD"
    """
    # 将日期字符串转换为 datetime 对象
    pdate_obj = datetime.datetime.strptime(pdate, "%Y-%m-%d")
    # print(pdate_obj)

    # 创建一个 timedelta 对象，表示时间差
    time_gap = datetime.timedelta(days=days)
    # print(time_gap)

    # 计算新日期，即从原日期减去时间差
    pdate_result = pdate_obj - time_gap

    return pdate_result.strftime("%Y-%m-%d")


# 调用函数并接收返回值
print(calculate_previous_date("2025-05-20", 8))
print(calculate_previous_date("2025-04-01", 12))