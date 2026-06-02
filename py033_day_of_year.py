"""
Python入门习题第33练：计算给定日期是年中的第几天

需求：定义一个函数，该函数接收年份、月份和日期作为参数，计算这一天是该年的第几天。
"""
# 定义函数
def is_leap_year(year):
    """
    作用：判断年份是否为闰年。

    参数：year(年份)

    返回值：True(是)  或  False(否)
    """
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def day_of_year(year, month, day):
    """
    作用：计算某一天是这一年的第几天。

    参数：year(年份)  month(月份)  day(日期)

    返回值：该日期是该年的第几天
    """
    # 定义变量保存每月的天数(平年)
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    # 判断是否为闰年
    if is_leap_year(year):
        # 如果是闰年，二月有 29 天
        days_in_month[1] = 29

    # 计算累计天数
    day_count = sum(days_in_month[:month-1]) + day

    # 返回总天数
    return day_count


# 接收用户输入，并将其转换为整型
year = int(input("请输入年份："))
month = int(input("请输入月份："))
day = int(input("请输入日期："))

# 调用函数并接收返回值
print(f"{year} 年 {month} 月 {day} 日是这一年的第 {day_of_year(year, month, day)} 天。")