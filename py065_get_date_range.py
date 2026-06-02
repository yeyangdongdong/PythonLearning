"""
Python入门习题第65练：生成日期范围列表

需求：定义一个函数，它接收两个遵循 "YYYY-MM-DD" 格式的日期字符串参数 begin_date 和 end_date。
该函数的任务是生成一个包含从 begin_date 到 end_date（包括两端日期在内）所有日期的列表，并将该列表作为结果返回。
"""
import datetime    # 导入 datetime 模块，用于处理日期和时间相关的任务

# 定义函数
def get_date_range(begin_date, end_date):
    """
    作用：生成一个包含从 begin_date 到 end_date（包括两端日期在内）所有日期的列表。

    参数：begin_date(起始日期字符串)、end_date(结束日期字符串)

    返回值：包含所有日期的字符串列表
    """
    # 将起始日期和结束日期字符串转换为 datetime 对象
    begin_date_object = datetime.datetime.strptime(begin_date, "%Y-%m-%d")
    end_date_object = datetime.datetime.strptime(end_date, "%Y-%m-%d")

    # 定义列表保存所有日期，初始值为空
    date_list = []

    # 定义变量保存日期对象，初始值为当前日期
    current_date = begin_date_object

    # 使用 while 循环生成日期列表
    while current_date <= end_date_object:
        # 将当前日期对象转换为字符串并添加到列表中
        current_time_str = current_date.strftime("%Y-%m-%d")
        date_list.append(current_time_str)
        # 将当前日期对象增加1天
        current_date += datetime.timedelta(days=1)

    # 返回日期字符串列表
    return date_list


# 给定开始日期和结束日期字符串
begin_date = "2025-04-20"
end_date = "2025-04-23"

# 调用函数并接收返回值
print(get_date_range(begin_date, end_date))