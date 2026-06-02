"""
Python入门习题第60练：计算指定年月首日星期及天数

需求：编写一个程序，计算并打印出指定年指定月份的第一天是星期几以及该月份的总天数。
"""
import calendar   # 导入 calendar 模块，用于处理日历相关的任务

# 提示用户输入年份，并将其转换为整型
year = int(input("请输入年份："))

# 提示用户输入月份，并将其转换为整型
month = int(input("请输入月份："))

# 使用 calendar.monthrange() 获取该月份的第一天是星期几以及总天数
first_weekday, num_days = calendar.monthrange(year, month)

# 注意：calendar.monthrange() 返回的星期索引中，0 代表星期一，6 代表星期日

# 定义一个星期列表，将星期索引转换为对应的中文星期名称
weekdays = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期天"]


print(f"{year} 年 {month} 月的第一天是{weekdays[first_weekday]}，该月份有 {num_days} 天。")