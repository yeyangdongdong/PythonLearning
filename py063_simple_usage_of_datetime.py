"""
Python入门习题第63练：简单日期处理

需求：编写一个程序，使用 datetime 模块完成以下任务：
    1. 输出今日日期（YYYY-MM-DD 格式）。
    2. 创建并输出宫崎骏生日（1941年1月5日）的日期。
    3. 计算并输出宫崎骏生日的下一天。
    4. 计算并输出宫崎骏的一岁生日日期。
"""
import datetime    # 导入 datetime 模块，用于处理日期和时间相关的任务

# 1. 输出今日日期（YYYY-MM-DD 格式）
print(datetime.datetime.now().strftime("%Y-%m-%d"))

# 2. 创建并输出宫崎骏生日（1941年1月5日）的日期
# 使用 datetime.date() 创建日期对象
birthday = datetime.date(1941, 1, 5)
print("宫崎骏生日：", birthday)

# 3. 计算并输出宫崎骏生日的下一天
# 使用 datetime.timedelta() 进行日期加减运算
birth_next_day = birthday + datetime.timedelta(days=1)   # 日期算术运算
print("宫崎骏生日的下一天：", birth_next_day)

# 4. 计算并输出宫崎骏的一岁生日日期
# 使用 date.replace() 替换日期中的年份（或其它部分）
first_birthday = birthday.replace(year=birthday.year + 1)
print("宫崎骏一岁生日：", first_birthday)